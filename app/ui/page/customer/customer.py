from datetime import date
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QSizePolicy,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from app.database.db import add_customer, get_all_customers
from app.ui.page.customer.css_customer import get_customer_stylesheet
from app.ui.page.customer.list_customer import CustomerList


class CustomerInfo(QFrame):
    """Panel thong tin va nhap lieu khach hang."""

    def __init__(self, parent=None, colors=None):
        super().__init__(parent)
        self.setObjectName("detailPanel")
        self.colors = colors or {}
        self.assets_dir = Path(__file__).resolve().parents[3] / "image" / "img_app"
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(18)
        layout.addLayout(self._build_detail_header())
        layout.addWidget(self._separator())
        layout.addLayout(self._build_kpis())
        layout.addWidget(self._build_order_history(), 1)
        layout.addWidget(self._build_stats())
        self.clear_form()

    def _build_detail_header(self):
        wrapper = QVBoxLayout()
        top = QHBoxLayout()
        top.addWidget(QLabel("Thông tin khách hàng", objectName="sectionTitle"))
        top.addStretch()
        edit = QPushButton("Chỉnh sửa")
        edit.setObjectName("outlineButton")
        edit.setFixedHeight(34)
        edit.setCursor(Qt.PointingHandCursor)
        top.addWidget(edit)

        profile = QHBoxLayout()
        self.avatar = QLabel()
        self.avatar.setObjectName("largeAvatar")
        self.avatar.setAlignment(Qt.AlignCenter)
        self.avatar.setFixedSize(54, 54)
        profile.addWidget(self.avatar)
        profile.addSpacing(16)

        self.name_input = self._field(profile, "Tên khách hàng", "Nhập tên khách hàng", 2)
        self.phone_input = self._field(profile, "Số điện thoại", "Nhập số điện thoại", 1)

        gender_box = QVBoxLayout()
        gender_box.addWidget(QLabel("Giới tính", objectName="mutedText"))
        self.gender_combo = QComboBox()
        self.gender_combo.setObjectName("sortCombo")
        self.gender_combo.addItems(["Nam", "Nữ"])
        self.gender_combo.currentTextChanged.connect(self._update_avatar)
        gender_box.addWidget(self.gender_combo)
        profile.addLayout(gender_box, 1)

        wrapper.addLayout(top)
        wrapper.addLayout(profile)
        return wrapper

    def _field(self, parent_layout, label, placeholder, stretch):
        box = QVBoxLayout()
        box.addWidget(QLabel(label, objectName="mutedText"))
        edit = QLineEdit()
        edit.setObjectName("formInput")
        edit.setPlaceholderText(placeholder)
        box.addWidget(edit)
        parent_layout.addLayout(box, stretch)
        return edit

    def _build_kpis(self):
        grid = QGridLayout()
        grid.setSpacing(10)
        data = [
            ("★", "Điểm tích lũy hiện tại", "0 điểm", "≈ 0đ", "#0D9488", "#E6FAF6", "#A7F3D0"),
            ("♛", "Hạng thành viên", "Thành viên", "Mặc định", "#EA580C", "#FFF7ED", "#FED7AA"),
            ("●", "Tổng chi tiêu", "0đ", "0 đơn hàng", "#2563EB", "#EFF6FF", "#BFDBFE"),
            ("▦", "Ngày tham gia", date.today().strftime("%d/%m/%Y"), "Hôm nay", "#7C3AED", "#FAF5FF", "#E9D5FF"),
        ]
        for col, item in enumerate(data):
            grid.addWidget(self._kpi_card(*item), 0, col)
        return grid

    def _kpi_card(self, icon, title, value, note, accent_color, bg_color, border_color):
        card = QFrame()
        card.setObjectName("kpiCard")
        card.setStyleSheet(f"QFrame#kpiCard {{ background-color: {bg_color}; border: 1px solid {border_color}; border-radius: 12px; }}")
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        card.setMinimumHeight(105)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(7)
        top = QLabel(f'<span style="color:{accent_color}; font-size:14px; font-weight:bold;">{icon}</span> &nbsp; <span style="color:#4B5563; font-size:13px; font-weight:600;">{title}</span>')
        top.setStyleSheet("background: transparent; border: none;")
        val = QLabel(value)
        val.setStyleSheet("color: #111827; font: 900 23px 'Segoe UI'; background: transparent; border: none;")
        sub = QLabel(note)
        sub.setStyleSheet(f"color: {accent_color}; font: 13px 'Segoe UI'; background: transparent; border: none;")
        layout.addWidget(top)
        layout.addWidget(val)
        layout.addWidget(sub)
        return card

    def _build_order_history(self):
        section = QFrame()
        section.setObjectName("plainSection")
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Lịch sử mua hàng", objectName="sectionTitle"))

        self.table = QTableWidget()
        self.table.setObjectName("historyTable")
        headers = ["Mã đơn hàng", "Ngày mua", "Số sản phẩm", "Tổng tiền", "Điểm tích lũy"]
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        for i in range(len(headers)):
            self.table.horizontalHeader().setSectionResizeMode(i, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setShowGrid(False)
        self.table.setFocusPolicy(Qt.NoFocus)
        self.table.setRowCount(0)
        border = self.colors.get("COLOR_BORDER", "#DDE8E6")
        bg = self.colors.get("COLOR_BG", "#F5F8F7")
        text = self.colors.get("COLOR_TEXT", "#172B2A")
        self.table.setStyleSheet(f"""
            QTableWidget#historyTable {{ background-color: transparent; border: 1px solid {border}; border-radius: 8px; gridline-color: transparent; font: 13px 'Segoe UI'; outline: none; }}
            QTableWidget#historyTable::item {{ padding: 8px; border-bottom: 1px solid {border}; }}
            QHeaderView::section {{ background-color: {bg}; color: {text}; font-weight: bold; border: none; border-bottom: 2px solid {border}; padding: 6px; }}
        """)
        layout.addWidget(self.table)
        return section

    def _build_stats(self):
        section = QFrame()
        section.setObjectName("plainSection")
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Thống kê mua hàng", objectName="sectionTitle"))
        grid = QGridLayout()
        grid.setSpacing(10)
        data = [
            ("▣", "0", "Tổng đơn hàng", "#0D9488", "#E6FAF6", "#A7F3D0"),
            ("▣", "0đ", "Tổng chi tiêu", "#15803D", "#F0FDF4", "#BBF7D0"),
            ("▣", "0đ", "Giá trị TB / đơn", "#1D4ED8", "#EFF6FF", "#BFDBFE"),
            ("▣", "0", "Sản phẩm đã mua", "#7C3AED", "#FAF5FF", "#E9D5FF"),
            ("▣", "Hôm nay", "Khách hàng từ", "#D97706", "#FFFDF5", "#FDE68A"),
        ]
        for col, item in enumerate(data):
            grid.addWidget(self._stat_card(*item), 0, col)
        layout.addLayout(grid)
        return section

    def _stat_card(self, icon, value, label, accent_color, bg_color, border_color):
        card = QFrame()
        card.setObjectName("statCard")
        card.setStyleSheet(f"QFrame#statCard {{ background-color: {bg_color}; border: 1px solid {border_color}; border-radius: 12px; }}")
        card.setMinimumHeight(96)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(14, 12, 14, 12)
        for text, style in (
            (icon, f"color: {accent_color}; font: 18px 'Segoe UI'; background: transparent; border: none;"),
            (value, f"color: {accent_color}; font: 800 18px 'Segoe UI'; background: transparent; border: none;"),
            (label, "color: #4B5563; font: 13px 'Segoe UI'; background: transparent; border: none;"),
        ):
            lbl = QLabel(text)
            lbl.setStyleSheet(style)
            layout.addWidget(lbl)
        return card

    def update_customer_detail(self, customer):
        self.name_input.setText(customer.get("name", ""))
        self.phone_input.setText(customer.get("phone", ""))
        self.gender_combo.setCurrentText("Nữ" if customer.get("gender") in ("Nữ", "Nu", "nu") else "Nam")
        self._update_avatar()

    def clear_form(self):
        self.name_input.clear()
        self.phone_input.clear()
        self.gender_combo.setCurrentText("Nam")
        self._update_avatar()

    def form_data(self):
        return {
            "name": self.name_input.text().strip(),
            "phone": self.phone_input.text().strip(),
            "gender": self.gender_combo.currentText(),
        }

    def _update_avatar(self):
        icon_name = "user_woman.png" if self.gender_combo.currentText() == "Nữ" else "user_man.png"
        pixmap = QPixmap(str(self.assets_dir / icon_name))
        if pixmap.isNull():
            self.avatar.setText("KH")
            return
        self.avatar.setPixmap(pixmap.scaled(54, 54, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def _separator(self):
        line = QFrame()
        line.setObjectName("separator")
        line.setFixedHeight(1)
        return line


class Customer(QFrame):
    COLOR_BG = "#F5F8F7"
    COLOR_CARD = "#FFFFFF"
    COLOR_PRIMARY = "#12B89F"
    COLOR_PRIMARY_DARK = "#0D9488"
    COLOR_PRIMARY_SOFT = "#E6FAF6"
    COLOR_TEXT = "#172B2A"
    COLOR_MUTED = "#6B7C7A"
    COLOR_BORDER = "#DDE8E6"
    COLOR_BLUE = "#2563EB"
    COLOR_WARNING = "#F59E0B"

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Customer")
        self.setStyleSheet(get_customer_stylesheet(self.get_colors()))
        self.customers = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 20, 22, 14)
        layout.setSpacing(16)
        layout.addLayout(self._build_header())
        layout.addLayout(self._build_body(), 1)
        self.refresh_customers()

    def get_colors(self):
        return {
            "COLOR_BG": self.COLOR_BG,
            "COLOR_CARD": self.COLOR_CARD,
            "COLOR_PRIMARY": self.COLOR_PRIMARY,
            "COLOR_PRIMARY_DARK": self.COLOR_PRIMARY_DARK,
            "COLOR_PRIMARY_SOFT": self.COLOR_PRIMARY_SOFT,
            "COLOR_TEXT": self.COLOR_TEXT,
            "COLOR_MUTED": self.COLOR_MUTED,
            "COLOR_BORDER": self.COLOR_BORDER,
            "COLOR_BLUE": self.COLOR_BLUE,
            "COLOR_WARNING": self.COLOR_WARNING,
        }

    def _build_header(self):
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        title_box.setSpacing(3)
        title_box.addWidget(QLabel("Khách hàng", objectName="pageTitle"))
        title_box.addWidget(QLabel("Quản lý thông tin khách hàng và điểm tích lũy", objectName="pageSubtitle"))

        self.cancel_btn = QPushButton("Hủy")
        self.cancel_btn.setObjectName("outlineButton")
        self.cancel_btn.setCursor(Qt.PointingHandCursor)
        self.cancel_btn.setFixedHeight(42)
        self.cancel_btn.setMinimumWidth(90)
        self.cancel_btn.clicked.connect(self._cancel_form)

        self.add_btn = QPushButton("+  Thêm khách hàng")
        self.add_btn.setObjectName("primaryButton")
        self.add_btn.setCursor(Qt.PointingHandCursor)
        self.add_btn.setFixedHeight(42)
        self.add_btn.setMinimumWidth(168)
        self.add_btn.clicked.connect(self._add_customer)

        header.addLayout(title_box)
        header.addStretch()
        header.addWidget(self.cancel_btn)
        header.addWidget(self.add_btn)
        return header

    def _build_body(self):
        body = QHBoxLayout()
        body.setSpacing(14)
        self.list_panel = CustomerList(self, [], self.get_colors())
        self.info_panel = CustomerInfo(self, self.get_colors())
        self.list_panel.customer_selected.connect(self.info_panel.update_customer_detail)
        self.list_panel.sort_changed.connect(self.refresh_customers)
        body.addWidget(self.list_panel, 35)
        body.addWidget(self.info_panel, 65)
        return body

    def refresh_customers(self, sort_desc=False):
        if hasattr(self, "list_panel"):
            sort_desc = bool(self.list_panel.sort_combo.currentData())
        self.customers = get_all_customers(sort_desc=sort_desc)
        self.list_panel.set_customers(self.customers)
        selected = self.list_panel.selected_customer()
        if selected:
            self.info_panel.update_customer_detail(selected)
            return
        self.info_panel.clear_form()

    def load_data(self):
        """Reload danh sach khach hang khi quay lai trang."""
        self.refresh_customers()

    def _cancel_form(self):
        self.info_panel.clear_form()

    def _add_customer(self):
        data = self.info_panel.form_data()
        if not data["name"] or not data["phone"]:
            return
        joined_at = date.today().strftime("%Y-%m-%d")
        if add_customer(data["name"], data["phone"], data["gender"], 0, "Thành viên", joined_at):
            self.info_panel.clear_form()
            self.refresh_customers()
