from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QTextEdit,
    QVBoxLayout,
    QWidget,
    QGridLayout,
    QMessageBox,
    QDialog
)

from app.ui.components.form_sales import PaymentDialog
from .table_sales import ProductCardWidget, CartItemWidget
from .css_sales import get_sales_stylesheet


class Sales(QFrame):
    COLOR_BG = "#F4F7F6"
    COLOR_CARD = "#FFFFFF"
    COLOR_PRIMARY = "#12B89F"
    COLOR_PRIMARY_DARK = "#0D9488"
    COLOR_PRIMARY_SOFT = "#E6FAF6"
    COLOR_TEXT = "#172B2A"
    COLOR_MUTED = "#6B7C7A"
    COLOR_BORDER = "#DDE8E6"
    COLOR_DANGER = "#E74C3C"
    COLOR_WARNING = "#F59E0B"

    def __init__(self, parent=None):
        super().__init__(parent)
        
        # State: Lưu giỏ hàng dạng {product_code: {"product": product_tuple, "qty": int}}
        self.cart = {}
        self.applied_voucher = None
        
        self.setStyleSheet(get_sales_stylesheet({
            "COLOR_BG": self.COLOR_BG,
            "COLOR_CARD": self.COLOR_CARD,
            "COLOR_PRIMARY": self.COLOR_PRIMARY,
            "COLOR_PRIMARY_DARK": self.COLOR_PRIMARY_DARK,
            "COLOR_PRIMARY_SOFT": self.COLOR_PRIMARY_SOFT,
            "COLOR_TEXT": self.COLOR_TEXT,
            "COLOR_MUTED": self.COLOR_MUTED,
            "COLOR_BORDER": self.COLOR_BORDER,
            "COLOR_DANGER": self.COLOR_DANGER
        }))

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self._build_content(), 65)
        root.addWidget(self._build_cart_panel(),35)
        
        # Tải danh sách sản phẩm lần đầu từ DB
        self.refresh_product_grid()
        self.update_cart_ui()

    def _build_content(self):
        content = QFrame()
        content.setObjectName("contentArea")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(24, 20, 22, 12)
        layout.setSpacing(8)

        layout.addLayout(self._build_header())
        layout.addWidget(self._build_search_bar())

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setObjectName("productScroll")
        
        body = QWidget()
        self.product_grid = QGridLayout(body)
        self.product_grid.setContentsMargins(0, 0, 8, 0)
        self.product_grid.setHorizontalSpacing(14)
        self.product_grid.setVerticalSpacing(14)
        self.product_grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        
        scroll.setWidget(body)
        layout.addWidget(scroll, 1)
        return content

    def _build_header(self):
        header = QHBoxLayout()
        title_row = QHBoxLayout()
        icon = QLabel("🛒")
        icon.setObjectName("headerIcon")
        icon.setAlignment(Qt.AlignCenter)
        icon.setFixedSize(48, 48)
        texts = QVBoxLayout()
        texts.setSpacing(2)
        title = QLabel("Bán hàng (POS)")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Thêm sản phẩm vào giỏ và thanh toán cho khách hàng")
        subtitle.setObjectName("pageSubtitle")
        texts.addWidget(title)
        texts.addWidget(subtitle)
        title_row.addWidget(icon)
        title_row.addLayout(texts)
        header.addLayout(title_row)
        header.addStretch()
        return header

    def _build_search_bar(self):
        panel = QFrame()
        panel.setObjectName("searchPanel")
        layout = QHBoxLayout(panel)
        layout.setContentsMargins(14, 12, 14, 12)
        search_icon = QLabel("⌕")
        search_icon.setObjectName("searchIcon")
        
        self.search_input = QLineEdit()
        self.search_input.setObjectName("searchInput")
        self.search_input.setPlaceholderText("Tìm kiếm sản phẩm (mã, tên, danh mục...)")
        self.search_input.textChanged.connect(self.refresh_product_grid)
        
        self.scan_btn = QPushButton("Quét mã vạch")
        self.scan_btn.setObjectName("primaryButton")
        self.scan_btn.setCursor(Qt.PointingHandCursor)
        self.scan_btn.clicked.connect(self.scan_barcode)
        
        layout.addWidget(search_icon)
        layout.addWidget(self.search_input, 1)
        layout.addWidget(self.scan_btn)
        return panel

    def _build_cart_panel(self):
        cart = QFrame()
        cart.setObjectName("cartPanel")
        layout = QVBoxLayout(cart)
        layout.setContentsMargins(18, 20, 18, 18)
        layout.setSpacing(14)

        header = QHBoxLayout()
        self.cart_title_lbl = QLabel("Giỏ hàng (0)")
        self.cart_title_lbl.setObjectName("cartTitle")
        
        clear = QPushButton("Xóa tất cả")
        clear.setObjectName("dangerLink")
        clear.setCursor(Qt.PointingHandCursor)
        clear.clicked.connect(self._clear_cart)
        
        header.addWidget(self.cart_title_lbl)
        header.addStretch()
        header.addWidget(clear)
        layout.addLayout(header)

        items_scroll = QScrollArea()
        items_scroll.setObjectName("cartItemsScroll")
        items_scroll.setWidgetResizable(True)
        items_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        items_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        items_scroll.setMinimumHeight(200)
        
        items_body = QWidget()
        self.cart_items_layout = QVBoxLayout(items_body)
        self.cart_items_layout.setContentsMargins(0, 0, 8, 0)
        self.cart_items_layout.setSpacing(10)
        
        items_scroll.setWidget(items_body)
        layout.addWidget(items_scroll, 1)

        layout.addWidget(self._build_discount_box())
        
        note = QTextEdit()
        note.setObjectName("noteInput")
        note.setPlaceholderText("Ghi chú đơn hàng")
        note.setFixedHeight(62)
        layout.addWidget(note)
        
        layout.addWidget(self._build_total_box())

        pay = QPushButton("Tạo Đơn Thanh Toán")
        pay.setObjectName("checkoutButton")
        pay.setCursor(Qt.PointingHandCursor)
        pay.setFixedHeight(54)
        pay.clicked.connect(self._open_payment_dialog)
        layout.addWidget(pay)
        return cart

    def _open_payment_dialog(self):
        if not self.cart:
            QMessageBox.warning(self, "Giỏ hàng trống", "Vui lòng thêm sản phẩm vào giỏ trước khi thanh toán!")
            return
        dialog = PaymentDialog(self)
        dialog.exec_with_overlay(self)

    def _build_discount_box(self):
        box = QFrame()
        box.setObjectName("plainBox")
        layout = QVBoxLayout(box)
        layout.setContentsMargins(12, 12, 12, 12)
        top = QHBoxLayout()
        
        self.voucher_input = QLineEdit()
        self.voucher_input.setObjectName("discountInput")
        self.voucher_input.setPlaceholderText("Nhập mã giảm giá (Voucher)...")
        self.voucher_input.textChanged.connect(self.recalculate_totals)
        
        self.voucher_btn = QPushButton("Tìm kiếm")
        self.voucher_btn.setObjectName("primaryButton")
        self.voucher_btn.setCursor(Qt.PointingHandCursor)
        self.voucher_btn.setFixedWidth(90)
        self.voucher_btn.clicked.connect(self.apply_voucher)
        
        top.addWidget(self.voucher_input, 1)
        top.addWidget(self.voucher_btn)
        layout.addLayout(top)
        
        self.discount_saved_lbl = QLabel("Số tiền giảm: 0đ")
        self.discount_saved_lbl.setObjectName("discountText")
        layout.addWidget(self.discount_saved_lbl)
        return box

    def _build_total_box(self):
        box = QFrame()
        box.setObjectName("totalBox")
        layout = QVBoxLayout(box)
        layout.setContentsMargins(14, 14, 14, 14)
        
        # Row 1: Tạm tính
        row1 = QHBoxLayout()
        l1 = QLabel("Tạm tính")
        l1.setObjectName("totalLine")
        self.temp_total_lbl = QLabel("0đ")
        self.temp_total_lbl.setObjectName("totalLine")
        row1.addWidget(l1)
        row1.addStretch()
        row1.addWidget(self.temp_total_lbl)
        layout.addLayout(row1)
        
        # Row 2: Chiết khấu
        row2 = QHBoxLayout()
        l2 = QLabel("Chiết khấu")
        l2.setObjectName("discountLine")
        self.discount_amount_lbl = QLabel("-0đ")
        self.discount_amount_lbl.setObjectName("discountLine")
        row2.addWidget(l2)
        row2.addStretch()
        row2.addWidget(self.discount_amount_lbl)
        layout.addLayout(row2)
        
        # Row 3: Tổng cộng
        row3 = QHBoxLayout()
        l3 = QLabel("Tổng cộng")
        l3.setObjectName("grandTotal")
        self.grand_total_lbl = QLabel("0đ")
        self.grand_total_lbl.setObjectName("grandTotal")
        row3.addWidget(l3)
        row3.addStretch()
        row3.addWidget(self.grand_total_lbl)
        layout.addLayout(row3)
        
        return box

    # --- DATABASE INTEGRATION & PRODUCT FILTER ---
    def refresh_product_grid(self, search_text=""):
        """Tải sản phẩm từ Database và hiển thị lên Grid."""
        # Xóa toàn bộ thẻ sản phẩm cũ trong grid
        while self.product_grid.count():
            item = self.product_grid.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        from app.database.db import get_all_products
        try:
            all_products = get_all_products()
        except Exception as e:
            print(f"Lỗi khi đọc dữ liệu sản phẩm từ DB: {e}")
            all_products = []

        filtered_products = []
        search_lower = search_text.lower().strip()
        for p in all_products:
            # p format: (code, name, category_name, price_str, cost_str, stock, status, image_path)
            code, name, category, price_str, cost_str, stock, status, image_path = p
            if (not search_lower or 
                search_lower in code.lower() or 
                search_lower in name.lower() or 
                search_lower in category.lower()):
                filtered_products.append(p)

        for index, product in enumerate(filtered_products):
            card = ProductCardWidget(product)
            card.add_to_cart.connect(self._add_product_to_cart)
            self.product_grid.addWidget(card, index // 3, index % 3)

        for column in range(3):
            self.product_grid.setColumnStretch(column, 1)

    def load_data(self):
        """Reload du lieu san pham khi quay lai trang ban hang."""
        self.refresh_product_grid(self.search_input.text() if hasattr(self, "search_input") else "")

    # --- QR/BARCODE SCANNING ---
    def scan_barcode(self):
        """Mở dialog quét mã vạch bằng camera, tìm kiếm sản phẩm và hiển thị kết quả."""
        from app.ui.components.qr import BarcodeScanDialog, play_sound_once
        dialog = BarcodeScanDialog(self)
        if dialog.exec() == QDialog.Accepted and dialog.barcode_value:
            play_sound_once(self, "bip_pay.mp3")
            scanned_code = dialog.barcode_value
            # Điền vào thanh tìm kiếm để lọc sản phẩm ngay lập tức
            self.search_input.setText(scanned_code)

    # --- CART ACTIONS ---
    def _add_product_to_cart(self, product):
        """Thêm sản phẩm vào giỏ hàng."""
        code, name, category, price_str, cost_str, stock, status, image_path = product
        
        # Kiểm tra tồn kho trước khi thêm
        if stock <= 0:
            QMessageBox.warning(self, "Hết hàng", f"Sản phẩm '{name}' hiện đã hết hàng trong kho!")
            return

        if code in self.cart:
            current_qty = self.cart[code]["qty"]
            if current_qty >= stock:
                QMessageBox.warning(self, "Vượt quá tồn kho", f"Số lượng trong giỏ ({current_qty}) đã đạt giới hạn tồn kho ({stock})!")
                return
            self.cart[code]["qty"] += 1
        else:
            self.cart[code] = {
                "product": product,
                "qty": 1
            }

        self.update_cart_ui()

    def _change_cart_item_qty(self, code, delta):
        """Thay đổi số lượng của sản phẩm trong giỏ (+ hoặc -)."""
        if code not in self.cart:
            return

        product = self.cart[code]["product"]
        stock = product[5]  # Index 5 là stock
        new_qty = self.cart[code]["qty"] + delta

        if new_qty <= 0:
            self._remove_cart_item(code)
            return

        if new_qty > stock:
            QMessageBox.warning(self, "Vượt quá tồn kho", f"Số lượng yêu cầu ({new_qty}) vượt quá giới hạn tồn kho ({stock})!")
            return

        self.cart[code]["qty"] = new_qty
        self.update_cart_ui()

    def _remove_cart_item(self, code):
        """Xóa một sản phẩm khỏi giỏ hàng."""
        if code in self.cart:
            del self.cart[code]
            self.update_cart_ui()

    def _clear_cart(self):
        """Xóa sạch giỏ hàng."""
        if not self.cart:
            return
        self.cart.clear()
        self.update_cart_ui()

    def update_cart_ui(self):
        """Cập nhật giao diện danh sách giỏ hàng và tổng tiền."""
        # 1. Cập nhật nhãn tổng số mặt hàng trong giỏ
        total_items = sum(item["qty"] for item in self.cart.values())
        self.cart_title_lbl.setText(f"Giỏ hàng ({total_items})")

        # 2. Xóa các widget giỏ hàng cũ
        while self.cart_items_layout.count() > 0:
            child = self.cart_items_layout.takeAt(0)
            if child.widget() is not None:
                child.widget().deleteLater()

        # 3. Thêm các sản phẩm hiện có trong giỏ hàng vào layout
        for code, item_data in self.cart.items():
            product = item_data["product"]
            qty = item_data["qty"]

            # product format: (code, name, category, price_str, cost_str, stock, status, image_path)
            name = product[1]
            price_str = product[3]
            image_path = product[7]

            # Tính toán tổng giá cho mặt hàng này
            price_val = self.parse_price_str(price_str)
            item_total = price_val * qty
            item_total_str = f"{int(item_total):,} đ".replace(",", ".")

            color = "#0F766E"  # Màu thu nhỏ mặc định
            cart_item_tuple = (code, name, price_str, qty, item_total_str, image_path, color)

            item_widget = CartItemWidget(cart_item_tuple)
            item_widget.quantity_changed.connect(self._change_cart_item_qty)
            item_widget.removed.connect(self._remove_cart_item)
            self.cart_items_layout.addWidget(item_widget)

        # Thêm khoảng trống co dãn ở dưới cùng để căn lề trên
        self.cart_items_layout.addStretch()

        # 4. Tính toán lại tổng tiền
        self.recalculate_totals()

    def parse_price_str(self, price_str):
        """Chuyển đổi chuỗi định dạng tiền như '150.000 đ' thành float."""
        cleaned = price_str.replace("đ", "").replace("đ", "").replace(" ", "").replace(".", "").replace(",", "")
        try:
            return float(cleaned)
        except ValueError:
            return 0.0

    def apply_voucher(self):
        """Áp dụng mã giảm giá (Voucher) từ Database."""
        code = self.voucher_input.text().strip()
        if not code:
            self.applied_voucher = None
            self.recalculate_totals()
            return

        import sqlite3
        from app.database.db import get_connection
        try:
            conn = get_connection()
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM vouchers WHERE code = ?", (code,))
            row = cursor.fetchone()
            conn.close()

            if row:
                self.applied_voucher = dict(row)
                self.recalculate_totals()
                
                from app.ui.components.qr import play_sound_once
                play_sound_once(self, "bip_pay.mp3")
                QMessageBox.information(self, "Áp dụng thành công", f"Đã áp dụng voucher: {self.applied_voucher['name']}")
            else:
                self.applied_voucher = None
                self.recalculate_totals()
                QMessageBox.warning(self, "Không tìm thấy", "Mã giảm giá không tồn tại hoặc đã hết hạn!")
        except Exception as e:
            print(f"Lỗi khi truy vấn voucher: {e}")
            self.applied_voucher = None
            self.recalculate_totals()

    def recalculate_totals(self):
        """Tính toán tổng cộng tiền và chiết khấu rồi cập nhật lên UI."""
        subtotal = 0.0
        for code, item in self.cart.items():
            price_val = self.parse_price_str(item["product"][3])
            subtotal += price_val * item["qty"]

        discount_amount = 0.0
        if self.applied_voucher:
            v_type = self.applied_voucher.get("type", "")
            v_value_str = self.applied_voucher.get("value", "0")
            
            if "%" in v_value_str or "Giảm %" in v_type:
                try:
                    pct = float(v_value_str.replace("%", "").strip())
                    discount_amount = subtotal * (pct / 100.0)
                except ValueError:
                    pass
                
                limit_str = self.applied_voucher.get("limit_val") or ""
                if "Tối đa" in limit_str:
                    try:
                        limit_digits = "".join(c for c in limit_str if c.isdigit())
                        if limit_digits:
                            limit_val = float(limit_digits)
                            if discount_amount > limit_val:
                                discount_amount = limit_val
                    except ValueError:
                        pass
            else:
                try:
                    val_digits = "".join(c for c in v_value_str if c.isdigit())
                    if val_digits:
                        discount_amount = float(val_digits)
                except ValueError:
                    pass
        else:
            discount_text = self.voucher_input.text().strip()
            if discount_text.isdigit():
                try:
                    discount_amount = float(discount_text)
                except ValueError:
                    pass

        if discount_amount > subtotal:
            discount_amount = subtotal

        grand_total = subtotal - discount_amount

        self.temp_total_lbl.setText(f"{int(subtotal):,} đ".replace(",", "."))
        self.discount_amount_lbl.setText(f"-{int(discount_amount):,} đ".replace(",", "."))
        self.discount_saved_lbl.setText(f"Số tiền giảm: {int(discount_amount):,}đ".replace(",", "."))
        self.grand_total_lbl.setText(f"{int(grand_total):,} đ".replace(",", "."))
