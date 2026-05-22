import datetime
import os

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from app.database.db import add_customer, add_order_with_items, get_all_customers


class PaymentDialog(QDialog):
    COLOR_PRIMARY = "#12B89F"
    COLOR_PRIMARY_DARK = "#0D9488"
    COLOR_PRIMARY_SOFT = "#E6FAF6"
    COLOR_TEXT = "#172B2A"
    COLOR_MUTED = "#6B7C7A"
    COLOR_BORDER = "#DDE8E6"
    COLOR_BG = "#F7FAF9"
    COLOR_CARD = "#FFFFFF"
    COLOR_DANGER = "#EF4444"

    def __init__(self, parent=None):
        super().__init__(parent)
        self.sales_parent = parent
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowTitle("Thanh toán đơn hàng")
        self.setModal(True)
        self.setMinimumSize(1100, 820)
        self.resize(1120, 860)

        self.order_code = f"HD{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}"
        self.selected_payment_method = "Tiền mặt"
        self.selected_customer = None
        self.add_customer_mode = False
        self.new_customer_name = ""
        self.order_items = []
        self.subtotal_val = 0.0
        self.discount_val = 0.0
        self.grand_total_val = 0.0
        self._load_cart_data(parent)

        self.setStyleSheet(self._stylesheet())
        root = QVBoxLayout(self)
        root.setContentsMargins(20, 20, 20, 20)
        root.setSpacing(0)

        container = QFrame()
        container.setObjectName("dialogRoot")
        self._shadow(container)
        root.addWidget(container)

        layout = QVBoxLayout(container)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(16)
        layout.addLayout(self._build_header())

        content = QHBoxLayout()
        content.setSpacing(14)
        content.addWidget(self._build_left_column(), 1)
        content.addWidget(self._build_right_column(), 1)
        layout.addLayout(content, 1)
        layout.addWidget(self._build_actions())
        self.update_change_calculation()

    def _load_cart_data(self, parent):
        if not parent or not hasattr(parent, "cart"):
            return
        for code, data in parent.cart.items():
            product = data["product"]
            qty = int(data["qty"])
            name = product[1]
            price_str = product[3]
            image_path = product[7]
            price_val = parent.parse_price_str(price_str)
            line_total = price_val * qty
            self.subtotal_val += line_total
            self.order_items.append({
                "product_name": name,
                "product_code": code,
                "quantity": qty,
                "unit_price": price_val,
                "line_total": line_total,
                "image_path": image_path,
            })

        self.discount_val = parent.parse_price_str(parent.discount_amount_lbl.text().replace("-", "").strip())
        self.grand_total_val = parent.parse_price_str(parent.grand_total_lbl.text().strip())

    def exec_with_overlay(self, parent=None):
        parent = parent or self.parentWidget()
        overlay = None
        if parent:
            window = parent.window()
            overlay = QWidget(window)
            overlay.setObjectName("paymentOverlay")
            overlay.setStyleSheet("QWidget#paymentOverlay { background-color: rgba(15, 23, 42, 110); }")
            overlay.setGeometry(window.rect())
            overlay.show()
            overlay.raise_()
            self.setParent(window, self.windowFlags())
            available = window.screen().availableGeometry()
            self.resize(min(1120, max(1040, available.width() - 80)), min(880, max(820, available.height() - 80)))
            self.move(window.geometry().center().x() - self.width() // 2, window.geometry().y() - 15)
        else:
            available = QApplication.primaryScreen().availableGeometry()
            self.resize(min(1120, available.width() - 80), min(880, available.height() - 80))
            self.move(available.center().x() - self.width() // 2, available.y() - 15)
        result = self.exec()
        if overlay:
            overlay.deleteLater()
        return result

    def _build_header(self):
        header = QHBoxLayout()
        header.setSpacing(12)
        icon = QLabel("🛒")
        icon.setObjectName("headerIcon")
        icon.setAlignment(Qt.AlignCenter)
        icon.setFixedSize(48, 48)

        title_box = QVBoxLayout()
        title_box.setSpacing(2)
        title_box.addWidget(QLabel("Thanh toán đơn hàng", objectName="dialogTitle"))
        title_box.addWidget(QLabel("Vui lòng kiểm tra thông tin và xác nhận thanh toán", objectName="dialogSubtitle"))

        code = QLabel(f"Mã đơn: {self.order_code}", objectName="orderCode")
        close_btn = QPushButton("×")
        close_btn.setObjectName("closeButton")
        close_btn.setFixedSize(32, 32)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.clicked.connect(self.close)

        header.addWidget(icon)
        header.addLayout(title_box)
        header.addStretch()
        header.addWidget(code)
        header.addWidget(close_btn)
        return header

    def _build_left_column(self):
        column = QFrame(objectName="transparent")
        layout = QVBoxLayout(column)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(self._build_customer_section())
        layout.addWidget(self._build_payment_section())
        layout.addWidget(self._build_note_section())
        return column

    def _build_right_column(self):
        column = QFrame(objectName="transparent")
        layout = QVBoxLayout(column)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(self._build_order_summary(), 1)
        return column

    def _section(self, title):
        frame = QFrame(objectName="section")
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)
        layout.addWidget(QLabel(title, objectName="sectionTitle"))
        return frame, layout

    def _build_customer_section(self):
        frame, layout = self._section("1. Thông tin khách hàng")
        row = QHBoxLayout()
        self.customer_phone_input = QLineEdit()
        self.customer_phone_input.setObjectName("lineInput")
        self.customer_phone_input.setPlaceholderText("Số điện thoại")
        self.customer_phone_input.textChanged.connect(self._lookup_customer_by_phone)

        self.customer_gender_combo = QComboBox()
        self.customer_gender_combo.setObjectName("genderCombo")
        self.customer_gender_combo.addItems(["Nam", "Nữ"])
        self.customer_gender_combo.setVisible(False)

        add_btn = QPushButton("+")
        add_btn.setObjectName("iconAddButton")
        add_btn.setFixedSize(38, 38)
        add_btn.clicked.connect(self._toggle_or_add_customer)

        row.addWidget(self.customer_phone_input, 1)
        row.addWidget(self.customer_gender_combo)
        row.addWidget(add_btn)
        layout.addLayout(row)
        layout.addWidget(self._compact_customer_info_card())
        return frame

    def _compact_customer_info_card(self):
        card = QFrame(objectName="compactCustomerCard")
        layout = QHBoxLayout(card)
        layout.setContentsMargins(12, 9, 12, 9)
        layout.setSpacing(10)
        avatar = QLabel("👤", objectName="compactCustomerAvatar")
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setFixedSize(32, 32)
        info = QVBoxLayout()
        info.setSpacing(1)
        self.customer_card_name = QLabel("Khách lẻ", objectName="compactCustomerName")
        self.customer_card_note = QLabel("Không áp dụng tích điểm", objectName="mutedText")
        self.new_customer_name_input = QLineEdit()
        self.new_customer_name_input.setObjectName("lineInput")
        self.new_customer_name_input.setPlaceholderText("Nhập tên khách hàng mới")
        self.new_customer_name_input.setVisible(False)
        info.addWidget(self.customer_card_name)
        info.addWidget(self.new_customer_name_input)
        info.addWidget(self.customer_card_note)
        layout.addWidget(avatar)
        layout.addLayout(info, 1)
        return card

    def _lookup_customer_by_phone(self):
        if self.add_customer_mode:
            return
        phone = self.customer_phone_input.text().strip()
        self.selected_customer = None
        if not phone:
            self.customer_card_name.setText("Khách lẻ")
            self.new_customer_name_input.setVisible(False)
            self.customer_card_note.setText("Không áp dụng tích điểm")
            return
        for customer in get_all_customers():
            if customer["phone"] == phone:
                self.selected_customer = customer
                self.customer_card_name.setText(customer["name"])
                self.new_customer_name_input.setVisible(False)
                self.customer_card_note.setText(f"{customer['points']} điểm - {customer['tier']}")
                return
        self.customer_card_name.setText("Không tìm thấy")
        self.new_customer_name_input.setVisible(False)
        self.customer_card_note.setText("Bấm + để thêm khách hàng mới")

    def _toggle_or_add_customer(self):
        phone = self.customer_phone_input.text().strip()
        if not self.add_customer_mode:
            self.add_customer_mode = True
            self.customer_gender_combo.setVisible(True)
            self.new_customer_name_input.clear()
            self.new_customer_name_input.setVisible(True)
            self.customer_card_name.setText("Khách hàng mới")
            self.customer_card_note.setText("Nhập tên, SĐT và giới tính")
            return
        if not phone:
            return
        name = self.new_customer_name_input.text().strip()
        if not name:
            return
        gender = self.customer_gender_combo.currentText()
        joined_at = datetime.date.today().strftime("%Y-%m-%d")
        if add_customer(name, phone, gender, 0, "Thành viên", joined_at):
            self.add_customer_mode = False
            self.customer_gender_combo.setVisible(False)
            self.new_customer_name_input.setVisible(False)
            self.selected_customer = {"name": name, "phone": phone, "points": 0, "tier": "Thành viên", "gender": gender}
            self.customer_card_name.setText(name)
            self.customer_card_note.setText("0 điểm - Thành viên")

    def _build_payment_section(self):
        frame, layout = self._section("2. Phương thức thanh toán")
        grid = QGridLayout()
        grid.setSpacing(8)
        self.payment_method_buttons = []
        for index, (icon, title) in enumerate([
            ("💵", "Tiền mặt"),
            ("🏦", "Chuyển khoản"),
            ("💳", "Thẻ ngân hàng"),
            ("👛", "Ví điện tử"),
        ]):
            btn = self._payment_card(icon, title, index == 0)
            btn.clicked.connect(lambda checked=False, b=btn, t=title: self._select_payment_method(b, t))
            self.payment_method_buttons.append(btn)
            grid.addWidget(btn, index // 4, index % 4)
        layout.addLayout(grid)

        cash_row = QHBoxLayout()
        self.cash_paid_input = QLineEdit()
        self.cash_paid_input.setObjectName("moneyInput")
        self.cash_paid_input.setPlaceholderText("Nhập số tiền khách đưa...")
        self.cash_paid_input.setFixedHeight(32)
        self.cash_paid_input.textChanged.connect(self.update_change_calculation)
        self.change_lbl = QLabel("0 đ", objectName="changeBox")
        self.change_lbl.setAlignment(Qt.AlignCenter)
        self.change_lbl.setFixedHeight(32)
        cash_row.addWidget(self._field_box("Khách đưa", self.cash_paid_input))
        cash_row.addWidget(self._field_box("Tiền thối lại", self.change_lbl))
        layout.addLayout(cash_row)
        return frame

    def _payment_card(self, icon, title, active=False):
        btn = QPushButton(f"{icon}  {title}")
        btn.setObjectName("paymentCard")
        btn.setFixedHeight(38)
        btn.setFocusPolicy(Qt.NoFocus)
        self._apply_payment_card_style(btn, active)
        return btn

    def _select_payment_method(self, selected_button, title):
        self.selected_payment_method = title
        for button in self.payment_method_buttons:
            self._apply_payment_card_style(button, button is selected_button)

    def _apply_payment_card_style(self, button, active=False):
        border = self.COLOR_PRIMARY if active else self.COLOR_BORDER
        bg = self.COLOR_PRIMARY_SOFT if active else self.COLOR_CARD
        color = self.COLOR_PRIMARY_DARK if active else self.COLOR_TEXT
        button.setStyleSheet(f"""
            QPushButton#paymentCard {{
                background-color: {bg};
                color: {color};
                border: 1px solid {border};
                border-radius: 9px;
                padding: 2px 8px;
                font: 700 13px 'Segoe UI';
            }}
        """)

    def _build_note_section(self):
        frame, layout = self._section("3. Ghi chú đơn hàng")
        note = QTextEdit()
        note.setObjectName("noteInput")
        note.setPlaceholderText("Nhập ghi chú (nếu có)...")
        note.setFixedHeight(66)
        layout.addWidget(note)
        return frame

    def _build_order_summary(self):
        frame, layout = self._section("4. Tóm tắt đơn hàng")
        table = QFrame(objectName="summaryTable")
        table_layout = QVBoxLayout(table)
        table_layout.setContentsMargins(0, 0, 0, 0)
        table_layout.setSpacing(0)
        header = QHBoxLayout()
        header.setContentsMargins(12, 10, 12, 10)
        for text, stretch in [("Sản phẩm", 4), ("SL", 1), ("Đơn giá", 2), ("Thành tiền", 2)]:
            header.addWidget(QLabel(text, objectName="tableHeader"), stretch)
        table_layout.addLayout(header)
        table_layout.addWidget(self._separator())
        for item in self.order_items:
            table_layout.addWidget(self._order_row(item))
        table_layout.addStretch()
        layout.addWidget(table, 1)
        layout.addWidget(self._money_summary())
        return frame

    def _order_row(self, item):
        row = QFrame(objectName="tableRow")
        layout = QHBoxLayout(row)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(10)
        product = QHBoxLayout()
        cover = QLabel()
        cover.setFixedSize(40, 52)
        image_path = item["image_path"]
        if image_path and os.path.exists(image_path):
            path_for_css = image_path.replace(chr(92), "/")
            cover.setStyleSheet(f"border-image: url('{path_for_css}') 0 0 0 0 stretch stretch; border-radius: 5px; border: none;")
        else:
            cover.setStyleSheet("background-color: #0F766E; border-radius: 5px;")
        text = QVBoxLayout()
        text.addWidget(QLabel(item["product_name"], objectName="strongText"))
        text.addWidget(QLabel(item["product_code"], objectName="mutedText"))
        product.addWidget(cover)
        product.addLayout(text)
        layout.addLayout(product, 4)
        layout.addWidget(QLabel(str(item["quantity"]), objectName="centerText"), 1)
        layout.addWidget(QLabel(self._money(item["unit_price"]), objectName="rightText"), 2)
        layout.addWidget(QLabel(self._money(item["line_total"]), objectName="rightText"), 2)
        return row

    def _money_summary(self):
        box = QFrame(objectName="summaryBox")
        layout = QVBoxLayout(box)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.addLayout(self._summary_line("Tạm tính", self._money(self.subtotal_val), "normalMoney"))
        layout.addLayout(self._summary_line("Giảm giá", f"-{self._money(self.discount_val)}", "dangerMoney"))
        layout.addLayout(self._summary_line("Phí vận chuyển", "0 đ", "normalMoney"))
        layout.addWidget(self._separator())
        layout.addLayout(self._summary_line("Tổng cộng", self._money(self.grand_total_val), "grandMoney"))
        return box

    def _build_actions(self):
        bar = QFrame(objectName="actionBar")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(6, 8, 6, 0)
        layout.setSpacing(12)
        cancel = QPushButton("×  Hủy")
        cancel.setObjectName("cancelButton")
        cancel.clicked.connect(self.reject)
        hold = QPushButton("Ⅱ  Tạm giữ (F10)")
        hold.setObjectName("holdButton")
        confirm = QPushButton("Xác Nhận Thanh Toán")
        confirm.setObjectName("confirmButton")
        confirm.clicked.connect(self._confirm_payment)
        layout.addWidget(cancel)
        layout.addStretch()
        layout.addWidget(hold)
        layout.addWidget(confirm, 2)
        return bar

    def _confirm_payment(self):
        customer_phone = self.customer_phone_input.text().strip()
        customer_name = self.selected_customer["name"] if self.selected_customer else "Khách lẻ"
        created_at = datetime.datetime.now().strftime("%H:%M %d/%m/%Y")
        success = add_order_with_items(
            self.order_code,
            customer_name,
            customer_phone,
            "Nguyễn Văn A",
            self.selected_payment_method,
            "Hoàn thành",
            self.grand_total_val,
            created_at,
            self.order_items,
        )
        if success:
            if self.sales_parent and hasattr(self.sales_parent, "cart"):
                self.sales_parent.cart.clear()
                self.sales_parent.update_cart_ui()
            QMessageBox.information(self, "Thành công", "Thanh toán thành công.")
            self.accept()
        else:
            QMessageBox.warning(self, "Thanh toán thất bại", "Không thể lưu đơn hàng. Vui lòng kiểm tra dữ liệu và thử lại.")

    def update_change_calculation(self):
        text = self.cash_paid_input.text().strip().replace(".", "").replace(",", "").replace("đ", "").replace(" ", "")
        try:
            paid = float(text) if text else 0
        except ValueError:
            paid = 0
        change = paid - self.grand_total_val
        if change < 0:
            self.change_lbl.setText(f"Thiếu {self._money(abs(change))}")
            self.change_lbl.setStyleSheet("background-color:#FEE2E2;color:#EF4444;border:1px solid #FCA5A5;border-radius:9px;padding:2px 10px;font:900 14px 'Segoe UI';")
        else:
            self.change_lbl.setText(self._money(change))
            self.change_lbl.setStyleSheet("background-color:#E6FAF6;color:#0D9488;border:1px solid #DDE8E6;border-radius:9px;padding:2px 10px;font:900 14px 'Segoe UI';")

    def _field_box(self, title, widget):
        box = QFrame(objectName="fieldBox")
        box.setMinimumHeight(62)
        layout = QVBoxLayout(box)
        layout.setContentsMargins(8, 4, 8, 8)
        layout.setSpacing(3)
        layout.addWidget(QLabel(title, objectName="mutedText"))
        layout.addWidget(widget)
        return box

    def _summary_line(self, label, value, obj):
        row = QHBoxLayout()
        row.addWidget(QLabel(label, objectName=obj))
        row.addStretch()
        row.addWidget(QLabel(value, objectName=obj))
        return row

    def _separator(self):
        line = QFrame(objectName="separator")
        line.setFixedHeight(1)
        return line

    def _shadow(self, widget):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(28)
        effect.setOffset(0, 10)
        effect.setColor(QColor(15, 23, 42, 35))
        widget.setGraphicsEffect(effect)

    def _money(self, value):
        return f"{int(value):,} đ".replace(",", ".")

    def _stylesheet(self):
        return f"""
            PaymentDialog {{ background-color: transparent; font-family: 'Segoe UI'; }}
            * {{ outline: none; }}
            QFrame#dialogRoot {{ background-color: {self.COLOR_BG}; border: 1px solid {self.COLOR_BORDER}; border-radius: 16px; }}
            QFrame#transparent {{ background: transparent; border: none; }}
            QFrame#section, QFrame#compactCustomerCard, QFrame#summaryTable, QFrame#summaryBox, QFrame#fieldBox {{
                background-color: {self.COLOR_CARD}; border: 1px solid {self.COLOR_BORDER}; border-radius: 12px;
            }}
            QLabel#headerIcon {{ background-color: {self.COLOR_PRIMARY_SOFT}; color: {self.COLOR_PRIMARY_DARK}; border-radius: 12px; font: 22px 'Segoe UI'; }}
            QLabel#dialogTitle {{ color: {self.COLOR_TEXT}; font: 800 24px 'Segoe UI'; }}
            QLabel#dialogSubtitle, QLabel#mutedText {{ color: {self.COLOR_MUTED}; font: 13px 'Segoe UI'; }}
            QLabel#orderCode, QLabel#sectionTitle, QLabel#strongText {{ color: {self.COLOR_TEXT}; font: 800 15px 'Segoe UI'; }}
            QPushButton#closeButton {{ background: transparent; color: {self.COLOR_MUTED}; border: none; font: 18px 'Segoe UI'; font-weight: bold; border-radius: 6px; }}
            QPushButton#closeButton:hover {{ color: {self.COLOR_DANGER}; background-color: #fee2e2; }}
            QLineEdit#lineInput, QTextEdit#noteInput, QLineEdit#moneyInput {{
                background-color: white; color: {self.COLOR_TEXT}; border: 1px solid {self.COLOR_BORDER}; border-radius: 10px; padding: 8px 10px; font: 13px 'Segoe UI';
            }}
            QComboBox#genderCombo {{
                background-color: white; color: {self.COLOR_TEXT}; border: 1px solid {self.COLOR_BORDER}; border-radius: 10px; padding: 8px 10px; font: 13px 'Segoe UI'; min-width: 90px;
            }}
            QComboBox#genderCombo::drop-down {{ border: none; width: 22px; }}
            QPushButton#iconAddButton {{ background-color: white; color: {self.COLOR_PRIMARY_DARK}; border: 1px solid {self.COLOR_BORDER}; border-radius: 9px; font: 900 18px 'Segoe UI'; }}
            QPushButton#iconAddButton:hover {{ border-color: {self.COLOR_PRIMARY}; background-color: {self.COLOR_PRIMARY_SOFT}; }}
            QLabel#compactCustomerAvatar {{ background-color: #EDF2F1; color: {self.COLOR_MUTED}; border-radius: 16px; font: 16px 'Segoe UI'; }}
            QLabel#compactCustomerName {{ color: {self.COLOR_TEXT}; font: 800 13px 'Segoe UI'; }}
            QLabel#tableHeader {{ color: {self.COLOR_TEXT}; font: 800 13px 'Segoe UI'; }}
            QFrame#tableRow {{ background-color: white; border: none; }}
            QLabel#centerText {{ color: {self.COLOR_TEXT}; font: 14px 'Segoe UI'; qproperty-alignment: AlignCenter; }}
            QLabel#rightText {{ color: {self.COLOR_TEXT}; font: 700 13px 'Segoe UI'; qproperty-alignment: AlignRight; }}
            QFrame#separator {{ background-color: {self.COLOR_BORDER}; border: none; }}
            QLabel#normalMoney {{ color: {self.COLOR_TEXT}; font: 14px 'Segoe UI'; }}
            QLabel#dangerMoney {{ color: {self.COLOR_DANGER}; font: 800 14px 'Segoe UI'; }}
            QLabel#grandMoney {{ color: {self.COLOR_PRIMARY_DARK}; font: 900 26px 'Segoe UI'; }}
            QFrame#actionBar {{ background: transparent; border-top: 1px solid {self.COLOR_BORDER}; }}
            QPushButton#cancelButton, QPushButton#holdButton, QPushButton#confirmButton {{ min-height: 38px; border-radius: 10px; font: 900 14px 'Segoe UI'; padding: 0 20px; }}
            QPushButton#cancelButton {{ background-color: white; color: {self.COLOR_TEXT}; border: 1px solid {self.COLOR_BORDER}; }}
            QPushButton#holdButton {{ background-color: #FFF7E6; color: #A16207; border: 1px solid #FACC15; }}
            QPushButton#confirmButton {{ color: white; border: none; background-color: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {self.COLOR_PRIMARY}, stop:1 {self.COLOR_PRIMARY_DARK}); }}
        """
