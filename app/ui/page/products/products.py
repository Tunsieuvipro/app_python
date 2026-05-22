from PySide6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QWidget,
    QPushButton, QComboBox, QLineEdit, QDialog
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
import os

from app.ui.components.add_product import AddProductDialog
from app.database import get_all_products, get_categories_with_counts
from app.database.db import get_total_product_stock
from .table_products import ProductTable
# (Other styling imports continue...)

from .css_products import (
    get_page_bg_stylesheet,
    get_title_stylesheet,
    get_subtitle_stylesheet,
    get_outline_button_stylesheet,
    get_primary_button_stylesheet,
    get_panel_stylesheet,
    get_panel_title_stylesheet,
    get_panel_add_btn_stylesheet,
    get_divider_line_stylesheet,
    get_category_row_stylesheet,
    get_category_count_stylesheet,
    get_filter_combobox_stylesheet,
    get_filter_input_stylesheet,
    get_filter_apply_btn_stylesheet,
    get_table_header_lbl_stylesheet,
)


class Products(QFrame):
    """
    Trang Sản phẩm.
    Gồm 3 phần chính:
      - Cột trái trên : Danh mục sản phẩm
      - Cột trái dưới : Bộ lọc
      - Cột phải      : Bảng danh sách sản phẩm
    """
    COLOR_BG = "#F5F6FA"
    COLOR_CARD = "#FFFFFF"
    COLOR_PRIMARY = "#1ABC9C"
    COLOR_TEXT = "#2D3436"
    COLOR_SUBTEXT = "#636E72"
    COLOR_BORDER = "#C0C0C0"
    COLOR_HOVER = "#F0F0F0"
    COLOR_SELECTED = "#E8F8F5"


    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(get_page_bg_stylesheet(self.COLOR_BG))
        self.all_products_data = []
        self.current_table_data = []
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(16, 16, 16, 16)
        
        self._build_page_header(main_layout)
        
        body_layout = QHBoxLayout()
        main_layout.addLayout(body_layout)
        
        left_col = QVBoxLayout()
        left_col.setSpacing(12)
        body_layout.addLayout(left_col, 0) # stretch 0
        
        right_col = QVBoxLayout()
        body_layout.addLayout(right_col, 1) # stretch 1
        
        self._build_category_panel(left_col)
        self._build_filter_panel(left_col)
        left_col.addStretch()
        
        self._build_product_table(right_col)

    # ══════════════════════════════════════════════
    # PHẦN 1 – TIÊU ĐỀ TRANG
    # ══════════════════════════════════════════════

    def _build_page_header(self, layout):
        header = QHBoxLayout()
        
        title_box = QVBoxLayout()
        lbl_title = QLabel("Sản phẩm")
        lbl_title.setStyleSheet(get_title_stylesheet(self.COLOR_TEXT))
        lbl_sub = QLabel("Quản lý thông tin sản phẩm trong cửa hàng")
        lbl_sub.setStyleSheet(get_subtitle_stylesheet(self.COLOR_SUBTEXT))
        title_box.addWidget(lbl_title)
        title_box.addWidget(lbl_sub)
        
        btn_box = QHBoxLayout()
        
        for label in ["Xuất file", "Import", "Nhập hàng"]:
            btn = QPushButton(label)
            btn.setStyleSheet(get_outline_button_stylesheet(
                self.COLOR_CARD, self.COLOR_TEXT, self.COLOR_BORDER, self.COLOR_HOVER
            ))
            btn.clicked.connect(lambda checked, l=label: self._on_action(l))
            btn_box.addWidget(btn)
            
        add_btn = QPushButton("+ Thêm sản phẩm")
        add_btn.setStyleSheet(get_primary_button_stylesheet(self.COLOR_PRIMARY))
        add_btn.clicked.connect(self._on_add_product)
        btn_box.addWidget(add_btn)
        
        header.addLayout(title_box)
        header.addStretch()
        header.addLayout(btn_box)
        
        layout.addLayout(header)

    # ══════════════════════════════════════════════
    # PHẦN 2 – DANH MỤC SẢN PHẨM
    # ══════════════════════════════════════════════

    def _build_category_panel(self, layout):
        self.category_panel = QFrame()
        self.category_panel.setFixedWidth(260)
        self.category_panel.setStyleSheet(get_panel_stylesheet(self.COLOR_CARD, self.COLOR_BORDER))
        
        self.category_panel_layout = QVBoxLayout(self.category_panel)
        self.load_category_data()
        layout.addWidget(self.category_panel)

    def load_category_data(self):
        """Load lại danh mục sản phẩm ở panel trái."""
        while self.category_panel_layout.count():
            item = self.category_panel_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
            child_layout = item.layout()
            if child_layout:
                while child_layout.count():
                    child_item = child_layout.takeAt(0)
                    child_widget = child_item.widget()
                    if child_widget:
                        child_widget.deleteLater()
        
        hdr = QHBoxLayout()
        lbl = QLabel(f"Danh mục sản phẩm ({get_total_product_stock()})")
        lbl.setStyleSheet(get_panel_title_stylesheet(self.COLOR_TEXT))
        hdr.addWidget(lbl)
        hdr.addStretch()
        self.category_panel_layout.addLayout(hdr)
        
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(get_divider_line_stylesheet(self.COLOR_BORDER))
        line.setFixedHeight(2)
        self.category_panel_layout.addWidget(line)
        
        db_categories = get_categories_with_counts()
        visible_categories = (db_categories if db_categories else [])[:5]
        for name, count, is_selected in visible_categories:
            row = QWidget()
            row.setStyleSheet("QWidget { background-color: transparent; border-radius: 6px; border: none; }")
            rl = QHBoxLayout(row)
            rl.setContentsMargins(6, 6, 6, 6)
            
            name_lbl = QLabel(name)
            name_lbl.setStyleSheet(get_category_row_stylesheet(self.COLOR_PRIMARY, self.COLOR_TEXT, is_selected))
            
            cnt_lbl = QLabel(str(count))
            cnt_lbl.setStyleSheet(get_category_count_stylesheet(self.COLOR_SUBTEXT))

            rl.addWidget(name_lbl)
            rl.addStretch()
            rl.addWidget(cnt_lbl)
            self.category_panel_layout.addWidget(row)

        btn_add = QPushButton("Thêm")
        btn_add.setStyleSheet(get_filter_apply_btn_stylesheet(self.COLOR_PRIMARY))
        btn_add.clicked.connect(self._on_add_category)
        self.category_panel_layout.addWidget(btn_add)


    # ══════════════════════════════════════════════
    # PHẦN 3 – BỘ LỌC
    # ══════════════════════════════════════════════

    def _build_filter_panel(self, layout):
        panel = QFrame()
        panel.setFixedWidth(260)
        panel.setStyleSheet(get_panel_stylesheet(self.COLOR_CARD, self.COLOR_BORDER))
        pl = QVBoxLayout(panel)
        
        hdr = QHBoxLayout()
        lbl = QLabel("Ảnh sản phẩm")
        lbl.setStyleSheet(get_panel_title_stylesheet(self.COLOR_TEXT))
        hdr.addWidget(lbl)
        hdr.addStretch()
        pl.addLayout(hdr)
        
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(get_divider_line_stylesheet(self.COLOR_BORDER))
        line.setFixedHeight(2)
        pl.addWidget(line)
        
        self.product_image = QLabel()
        self.product_image.setFixedSize(228, 228)
        self.product_image.setAlignment(Qt.AlignCenter)
        self.product_image.setStyleSheet(f"""
            QLabel {{
                background-color: #F8FAFC;
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 8px;
            }}
        """)
        self._clear_product_image()
        pl.addWidget(self.product_image)

        btn_apply = QPushButton("Chụp ảnh")
        btn_apply.setStyleSheet(get_filter_apply_btn_stylesheet(self.COLOR_PRIMARY))
        btn_apply.clicked.connect(self._on_capture_image)
        pl.addWidget(btn_apply)
        
        layout.addWidget(panel)

    def _build_filter_dropdown(self, options):
        cb = QComboBox()
        cb.addItems(options)
        cb.setFixedWidth(145)
        cb.setStyleSheet(get_filter_combobox_stylesheet(
            self.COLOR_CARD, self.COLOR_TEXT, self.COLOR_BORDER, self.COLOR_PRIMARY
        ))
        return cb

    def _build_price_input(self, placeholder):
        edit = QLineEdit()
        edit.setPlaceholderText(placeholder)
        edit.setFixedWidth(105)
        edit.setStyleSheet(get_filter_input_stylesheet(
            self.COLOR_CARD, self.COLOR_TEXT, self.COLOR_BORDER
        ))
        return edit

    def _set_product_image(self, image_name):
        image_root = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), "image")
        image_path = os.path.join(image_root, "img_products", image_name)
        if not os.path.exists(image_path):
            image_path = os.path.join(image_root, "img_app", image_name)
        pixmap = QPixmap(image_path)
        if pixmap.isNull():
            self.product_image.setText("Không có ảnh")
            return

        scaled = pixmap.scaled(
            self.product_image.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.product_image.setPixmap(scaled)

    def _clear_product_image(self):
        self.product_image.clear()
        self.product_image.setText("")

    # ══════════════════════════════════════════════
    # PHẦN 4 – BẢNG SẢN PHẨM
    # ══════════════════════════════════════════════

    def _build_product_table(self, layout):
        panel = QFrame()
        panel.setStyleSheet(get_panel_stylesheet(self.COLOR_CARD, self.COLOR_BORDER))
        pl = QVBoxLayout(panel)
        pl.setContentsMargins(0, 0, 0, 0)
        pl.setSpacing(0)

        # Tiêu đề bảng
        tb = QHBoxLayout()
        tb.setContentsMargins(16, 14, 16, 14)
        tb.setSpacing(8)
        tb_lbl = QLabel("Tất cả sản phẩm")
        tb_lbl.setStyleSheet(get_table_header_lbl_stylesheet(self.COLOR_TEXT))
        tb.addWidget(tb_lbl)
        tb.addStretch()

        category_options = ["Tất cả danh mục"] + [
            name for name, _, _ in (get_categories_with_counts() or [])
        ]
        self.category_filter_combo = self._build_filter_dropdown(category_options)
        self.status_filter_combo = self._build_filter_dropdown(["Tất cả", "Còn hàng", "Hết hàng"])
        price_from_lbl = QLabel("Từ")
        price_from_lbl.setStyleSheet(f"font: 13px 'Segoe UI'; color: {self.COLOR_SUBTEXT}; border: none;")
        self.price_from_input = self._build_price_input("0")
        price_to_lbl = QLabel("Đến")
        price_to_lbl.setStyleSheet(f"font: 13px 'Segoe UI'; color: {self.COLOR_SUBTEXT}; border: none;")
        self.price_to_input = self._build_price_input("10,000,000")
        btn_filter = QPushButton("Lọc")
        btn_filter.setFixedWidth(72)
        btn_filter.setStyleSheet(get_primary_button_stylesheet(self.COLOR_PRIMARY))
        btn_filter.clicked.connect(self._on_filter_products)

        btn_cancel_filter = QPushButton("Huỷ")
        btn_cancel_filter.setFixedWidth(72)
        btn_cancel_filter.setStyleSheet(f"""
            QPushButton {{
                background-color: #FFFFFF;
                color: #111827;
                border: 1px solid #111827;
                border-radius: 8px;
                padding: 8px 12px;
                font-family: 'Segoe UI';
                font-size: 13px;
                font-weight: 700;
            }}
            QPushButton:hover {{
                background-color: #F3F4F6;
            }}
        """)
        btn_cancel_filter.clicked.connect(self._on_cancel_filter)

        tb.addWidget(self.category_filter_combo)
        tb.addWidget(self.status_filter_combo)
        tb.addWidget(price_from_lbl)
        tb.addWidget(self.price_from_input)
        tb.addSpacing(4)
        tb.addWidget(price_to_lbl)
        tb.addWidget(self.price_to_input)
        tb.addSpacing(4)
        tb.addWidget(btn_filter)
        tb.addWidget(btn_cancel_filter)
        pl.addLayout(tb)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(get_divider_line_stylesheet(self.COLOR_BORDER))
        line.setFixedHeight(1)
        pl.addWidget(line)

        # Bảng sản phẩm – cuộn dọc
        self.product_table = ProductTable(colors={
            "COLOR_BG": self.COLOR_CARD,
            "COLOR_CARD": self.COLOR_CARD,
            "COLOR_PRIMARY": self.COLOR_PRIMARY,
            "COLOR_TEXT": self.COLOR_TEXT,
            "COLOR_SUBTEXT": self.COLOR_SUBTEXT,
            "COLOR_BORDER": self.COLOR_BORDER,
            "COLOR_SELECTED": self.COLOR_SELECTED,
        })
        self.product_table.cellClicked.connect(self.click_row_table)
        self.load_data()
        pl.addWidget(self.product_table, 1)
        layout.addWidget(panel, 1)


    # ══════════════════════════════════════════════
    # CALLBACKS
    # ══════════════════════════════════════════════

    def _on_add_product(self):
        """Mở form thêm sản phẩm mới."""
        dialog = AddProductDialog(self)
        if dialog.exec_with_overlay(self) == QDialog.Accepted:
            self.load_data()

    def _on_action(self, action: str):
        """Các nút hành động phụ: Nhập hàng, Import, Xuất file."""
        print(f"[Products] → {action}")

    def _on_add_category(self):
        """Mở form quản lý tất cả danh mục sản phẩm."""
        from app.ui.page.products.form_all_products import ProductCategoryWidget
        
        self.all_categories_form = ProductCategoryWidget(self)
        self.all_categories_form.exec_with_overlay(self)
        self.load_category_data()
        self.load_data()

    def _on_clear_filter(self):
        """Xóa toàn bộ bộ lọc về mặc định."""
        print("[Products] → Xóa bộ lọc")

    def _on_capture_image(self):
        """Thay đổi ảnh sản phẩm nhanh."""
        print("[Products] → Chụp ảnh")

    def _parse_price_value(self, text):
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else None

    def _on_filter_products(self):
        """Lọc sản phẩm theo danh mục, tình trạng và khoảng giá bán."""
        self.all_products_data = get_all_products() or []
        selected_category = self.category_filter_combo.currentText()
        selected_status = self.status_filter_combo.currentText()
        min_price = self._parse_price_value(self.price_from_input.text())
        max_price = self._parse_price_value(self.price_to_input.text())

        filtered = []
        for product in self.all_products_data:
            code, name, category, price, cost, stock, status = product[:7]
            price_value = self._parse_price_value(price) or 0

            if selected_category != "Tất cả danh mục" and category != selected_category:
                continue
            if selected_status != "Tất cả" and status != selected_status:
                continue
            if min_price is not None and price_value < min_price:
                continue
            if max_price is not None and price_value > max_price:
                continue

            filtered.append(product)

        self.product_table.load_data(filtered)
        self.current_table_data = filtered
        print(f"[Products] → Lọc sản phẩm: {len(filtered)} kết quả")

    def _on_cancel_filter(self):
        """Hủy bộ lọc và nạp lại toàn bộ sản phẩm."""
        self.category_filter_combo.setCurrentIndex(0)
        self.status_filter_combo.setCurrentIndex(0)
        self.price_from_input.clear()
        self.price_to_input.clear()
        self.load_data()
        print("[Products] → Hủy bộ lọc")

    def load_data(self):
        """Load lại dữ liệu sản phẩm mới nhất vào table."""
        self.all_products_data = get_all_products() or []
        self.current_table_data = self.all_products_data
        if hasattr(self, "product_table"):
            self.product_table.load_data(self.current_table_data)
        if hasattr(self, "category_filter_combo"):
            current = self.category_filter_combo.currentText()
            self.category_filter_combo.blockSignals(True)
            self.category_filter_combo.clear()
            self.category_filter_combo.addItem("Tất cả danh mục")
            for name, _, _ in (get_categories_with_counts() or []):
                self.category_filter_combo.addItem(name)
            index = self.category_filter_combo.findText(current)
            self.category_filter_combo.setCurrentIndex(index if index >= 0 else 0)
            self.category_filter_combo.blockSignals(False)

    def click_row_table(self, row, _column):
        """Cập nhật ảnh sản phẩm khi bấm vào một dòng trong table."""
        if row < 0 or row >= len(self.current_table_data):
            return

        product = self.current_table_data[row]
        image_path = product[7] if len(product) > 7 else ""
        if image_path:
            self._show_product_image(image_path)
        else:
            self._clear_product_image()

    def _show_product_image(self, image_path):
        if not os.path.isabs(image_path):
            image_path = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
                image_path
            )
        pixmap = QPixmap(image_path)
        if pixmap.isNull():
            self.product_image.setText("Không có ảnh")
            self.product_image.setPixmap(QPixmap())
            return
        scaled = pixmap.scaled(
            self.product_image.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.product_image.setPixmap(scaled)
