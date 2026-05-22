from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)


class CustomerList(QFrame):
    """Danh sach khach hang ben trai."""

    customer_selected = Signal(dict)
    sort_changed = Signal(bool)

    def __init__(self, parent=None, customers=None, colors=None):
        super().__init__(parent)
        self.setObjectName("customerListPanel")
        self.customers = customers or []
        self.colors = colors or {}
        self._row_widgets = []
        self._active_customer_id = None
        self._init_ui()
        self.set_customers(self.customers)

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(14)

        title = QLabel("Danh sách khách hàng")
        title.setObjectName("sectionTitle")
        layout.addWidget(title)

        tools = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setObjectName("searchInput")
        self.search.setPlaceholderText("Tìm kiếm tên hoặc số điện thoại...")
        self.search.textChanged.connect(self._render_rows)

        self.sort_combo = QComboBox()
        self.sort_combo.setObjectName("sortCombo")
        self.sort_combo.addItem("Tăng dần", False)
        self.sort_combo.addItem("Giảm dần", True)
        self.sort_combo.currentIndexChanged.connect(self._on_sort_changed)

        tools.addWidget(self.search, 1)
        tools.addWidget(self.sort_combo)
        layout.addLayout(tools)

        table_head = QHBoxLayout()
        table_head.setContentsMargins(8, 0, 24, 0)
        table_head.setSpacing(10)
        name = QLabel("Tên khách hàng")
        phone = QLabel("Số điện thoại")
        points = QLabel("Điểm tích lũy")
        for label in (name, phone, points):
            label.setObjectName("tableHeader")
        phone.setFixedWidth(104)
        points.setFixedWidth(86)
        table_head.addWidget(name, 1)
        table_head.addWidget(phone)
        table_head.addWidget(points)
        layout.addLayout(table_head)

        self.rows_container = QWidget()
        self.rows_layout = QVBoxLayout(self.rows_container)
        self.rows_layout.setContentsMargins(0, 0, 0, 0)
        self.rows_layout.setSpacing(0)

        self.scroll = QScrollArea()
        self.scroll.setObjectName("customerScroll")
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll.setWidget(self.rows_container)
        layout.addWidget(self.scroll, 1)

    def set_customers(self, customers):
        self.customers = customers or []
        self._render_rows()

    def selected_customer(self):
        for customer in self.customers:
            if customer["id"] == self._active_customer_id:
                return customer
        return None

    def _render_rows(self):
        while self.rows_layout.count():
            item = self.rows_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self._row_widgets = []
        keyword = self.search.text().strip().lower() if hasattr(self, "search") else ""
        visible_customers = [
            c for c in self.customers
            if not keyword or keyword in c["name"].lower() or keyword in c["phone"].lower()
        ]

        for customer in visible_customers:
            row = self._create_customer_row(customer, customer["id"] == self._active_customer_id)
            self.rows_layout.addWidget(row)
            self._row_widgets.append(row)

        self.rows_layout.addStretch()

    def _create_customer_row(self, customer, active=False):
        row = QFrame()
        row.setObjectName("customerRowActive" if active else "customerRow")
        row.setCursor(Qt.PointingHandCursor)
        row.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        layout = QHBoxLayout(row)
        layout.setContentsMargins(8, 8, 6, 8)
        layout.setSpacing(10)

        name_lbl = QLabel(customer["name"])
        name_lbl.setObjectName("rowName")
        name_lbl.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        phone_lbl = QLabel(customer["phone"])
        phone_lbl.setObjectName("rowText")
        phone_lbl.setFixedWidth(104)

        points_lbl = QLabel(f"{customer['points']} điểm")
        points_lbl.setObjectName("rowText")
        points_lbl.setFixedWidth(86)

        layout.addWidget(name_lbl, 1)
        layout.addWidget(phone_lbl)
        layout.addWidget(points_lbl)

        row.mousePressEvent = lambda event, c=customer: self._on_row_clicked(c)
        return row

    def _on_row_clicked(self, customer):
        self._active_customer_id = customer["id"]
        self._render_rows()
        self.customer_selected.emit(customer)

    def _on_sort_changed(self):
        self.sort_changed.emit(bool(self.sort_combo.currentData()))
