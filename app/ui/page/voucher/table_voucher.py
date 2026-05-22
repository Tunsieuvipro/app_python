"""
Bảng danh sách mã khuyến mãi (VoucherTable) và các cell widgets.
"""
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QAbstractItemView
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont


class VoucherTable(QTableWidget):
    """
    QTableWidget tùy chỉnh hiển thị danh sách khuyến mãi/voucher.
    """

    def __init__(self, color_text: str, parent=None):
        super().__init__(parent)
        self.color_text = color_text
        self._setup_table()

    def _setup_table(self):
        self.setObjectName("voucherTable")
        self.setColumnCount(7)
        self.setHorizontalHeaderLabels(
            ["Mã khuyến mãi", "Tên chương trình", "Loại giảm", "Giá trị", "Thời gian", "Trạng thái", "Đã dùng"]
        )
        self.verticalHeader().setVisible(False)
        self.setShowGrid(False)
        self.setAlternatingRowColors(False)
        self.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.setSelectionMode(QAbstractItemView.SingleSelection)
        self.setFocusPolicy(Qt.NoFocus)
        self.setMinimumHeight(520)

        header = self.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Fixed)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.Fixed)
        header.setSectionResizeMode(3, QHeaderView.Fixed)
        header.setSectionResizeMode(4, QHeaderView.Fixed)
        header.setSectionResizeMode(5, QHeaderView.Fixed)
        header.setSectionResizeMode(6, QHeaderView.Fixed)
        self.setColumnWidth(0, 140)
        self.setColumnWidth(2, 120)
        self.setColumnWidth(3, 130)
        self.setColumnWidth(4, 100)
        self.setColumnWidth(5, 135)
        self.setColumnWidth(6, 76)

    def load_data(self, vouchers_data: list):
        """Nạp dữ liệu vào bảng."""
        self.setRowCount(len(vouchers_data))
        for row, voucher in enumerate(vouchers_data):
            self.setRowHeight(row, 73)
            self.setCellWidget(row, 0, self._coupon_tag(voucher))
            self.setCellWidget(row, 1, self._name_cell(voucher["name"], voucher["note"]))
            self.setCellWidget(row, 2, self._type_cell(voucher["icon"], voucher["type"]))
            self.setCellWidget(row, 3, self._value_cell(voucher["value"], voucher["limit"]))
            self.setItem(row, 4, self._table_item(voucher["period"]))
            self.setCellWidget(row, 5, self._status_badge(voucher["status"]))
            used_item = self._table_item(voucher["used"])
            used_item.setTextAlignment(Qt.AlignCenter)
            self.setItem(row, 6, used_item)

        self.selectRow(0)

    def _coupon_tag(self, voucher):
        wrap = QWidget()
        layout = QHBoxLayout(wrap)
        layout.setContentsMargins(10, 8, 10, 8)
        tag = QLabel(voucher["code"])
        tag.setAlignment(Qt.AlignCenter)
        tag.setMinimumSize(112, 38)
        start, end = voucher["gradient"]
        tag.setStyleSheet(
            "QLabel {"
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {start}, stop:1 {end});"
            "color: white; border-radius: 8px; font: 900 13px 'Segoe UI'; padding: 0 10px;"
            "}"
        )
        layout.addWidget(tag)
        layout.addStretch()
        return wrap

    def _name_cell(self, name, note):
        cell = QWidget()
        layout = QVBoxLayout(cell)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(3)
        title = QLabel(name)
        title.setObjectName("cellTitle")
        sub = QLabel(note)
        sub.setObjectName("cellSub")
        layout.addWidget(title)
        layout.addWidget(sub)
        return cell

    def _type_cell(self, icon, text):
        cell = QWidget()
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(8, 8, 8, 8)
        label = QLabel(text)
        label.setObjectName("smallCell")
        layout.addWidget(label)
        layout.addStretch()
        return cell

    def _value_cell(self, value, limit):
        cell = QWidget()
        layout = QVBoxLayout(cell)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(2)
        val = QLabel(value)
        val.setObjectName("valueText")
        lim = QLabel(limit)
        lim.setObjectName("cellSub")
        layout.addWidget(val)
        layout.addWidget(lim)
        return cell

    def _status_badge(self, status):
        cell = QWidget()
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(8, 8, 8, 8)
        
        badge = QLabel(status)
        badge.setAlignment(Qt.AlignCenter)
        badge.setFixedSize(112, 26)
        
        if status == "Đang hoạt động":
            style = "background:#DFF8E9; color:#118A45;"
        elif status == "Sắp hết hạn":
            style = "background:#FFF1D8; color:#D97706;"
        else:
            style = "background:#EEF1F5; color:#687385;"
            
        badge.setStyleSheet(f"QLabel {{ {style} border-radius: 13px; font: 700 12px 'Segoe UI'; }}")
        
        layout.addWidget(badge)
        layout.addStretch()
        return cell

    def _table_item(self, text):
        item = QTableWidgetItem(text)
        item.setForeground(QColor(self.color_text))
        item.setFont(QFont("Segoe UI", 10))
        item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        return item
