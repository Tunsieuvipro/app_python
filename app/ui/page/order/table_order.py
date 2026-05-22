from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QHeaderView,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QWidget,
)

from .css_order import get_scrollbar_stylesheet, get_table_stylesheet
from .order_items import OrderItemsDialog


class OrderTable(QTableWidget):
    """Bang danh sach don hang lay tu database."""

    def __init__(self, colors: dict, parent=None):
        super().__init__(parent)
        self.colors = colors
        self._setup_table()
        self._apply_styles()

    def _setup_table(self):
        self.setObjectName("orderTable")
        self.setColumnCount(8)
        headers = [
            "Mã đơn",
            "Khách hàng",
            "Số điện thoại",
            "Nhân viên",
            "Tổng tiền",
            "Phương thức TT",
            "Thời gian",
            "Xem",
        ]
        for col, title in enumerate(headers):
            item = QTableWidgetItem(title)
            item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            self.setHorizontalHeaderItem(col, item)

        header = self.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        self.setColumnWidth(0, 150)
        self.setColumnWidth(2, 135)
        self.setColumnWidth(3, 140)
        self.setColumnWidth(4, 130)
        self.setColumnWidth(5, 150)
        self.setColumnWidth(6, 160)
        self.setColumnWidth(7, 70)

        self.verticalHeader().setVisible(False)
        self.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.setSelectionMode(QAbstractItemView.SingleSelection)
        self.setShowGrid(False)
        self.setFocusPolicy(Qt.NoFocus)
        self.verticalHeader().setDefaultSectionSize(54)

    def _apply_styles(self):
        c = self.colors
        self.setStyleSheet(
            get_table_stylesheet(c["COLOR_BORDER"], c["COLOR_PRIMARY_SOFT"], c["COLOR_TEXT"])
            + get_scrollbar_stylesheet(c["COLOR_PRIMARY"], c["COLOR_PRIMARY_DARK"])
        )

    def load_data(self, orders: list):
        self.setRowCount(len(orders))
        for row_index, row in enumerate(orders):
            code, customer_name, customer_phone, staff, total, pay_method, _status, created_at = row
            values = [code, customer_name, customer_phone, staff, total, pay_method, created_at]
            for col, value in enumerate(values):
                self._set_item(
                    row_index,
                    col,
                    str(value or ""),
                    bold=col in (0, 1, 4),
                    color=self.colors["COLOR_PRIMARY_DARK"] if col == 0 else self.colors["COLOR_TEXT"],
                    size=10 if col != 6 else 9,
                )
            self.setCellWidget(row_index, 7, self._view_cell(code))

    def _set_item(self, row, col, text, bold=False, color=None, size=10):
        item = QTableWidgetItem(text)
        item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        item.setFont(QFont("Segoe UI", size, QFont.Bold if bold else QFont.Normal))
        if color:
            item.setForeground(QColor(color))
        self.setItem(row, col, item)

    def _view_cell(self, code):
        widget = QWidget()
        widget.setStyleSheet("background: transparent; border: none;")
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignCenter)

        btn = QPushButton("👁")
        btn.setToolTip("Xem chi tiết đơn hàng")
        btn.setFixedSize(32, 32)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: #F3F4F6;
                border: 1px solid {self.colors['COLOR_BORDER']};
                border-radius: 6px;
                font: 14px 'Segoe UI';
            }}
            QPushButton:hover {{
                background-color: {self.colors['COLOR_PRIMARY_SOFT']};
                border-color: {self.colors['COLOR_PRIMARY']};
            }}
        """)
        btn.clicked.connect(lambda: OrderItemsDialog(code, self).exec_with_overlay(self))
        layout.addWidget(btn)
        return widget
