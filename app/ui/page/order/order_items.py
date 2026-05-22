import os

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QVBoxLayout,
    QWidget,
)

from app.database.db import get_order_items


class OrderItemsDialog(QDialog):
    COLOR_PRIMARY = "#12B89F"
    COLOR_PRIMARY_DARK = "#0D9488"
    COLOR_PRIMARY_SOFT = "#E6FAF6"
    COLOR_TEXT = "#172B2A"
    COLOR_MUTED = "#6B7C7A"
    COLOR_BORDER = "#DDE8E6"
    COLOR_BG = "#F7FAF9"
    COLOR_CARD = "#FFFFFF"

    def __init__(self, order_code, parent=None):
        super().__init__(parent)
        self.order_code = order_code
        self.items = get_order_items(order_code)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setModal(True)
        self.resize(760, 620)
        self.setStyleSheet(self._stylesheet())
        self._init_ui()

    def _init_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(20, 20, 20, 20)
        container = QFrame(objectName="dialogRoot")
        self._shadow(container)
        root.addWidget(container)

        layout = QVBoxLayout(container)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(16)
        layout.addLayout(self._header())
        layout.addWidget(self._items_table(), 1)

    def exec_with_overlay(self, parent=None):
        parent = parent or self.parentWidget()
        overlay = None
        if parent:
            window = parent.window()
            overlay = QWidget(window)
            overlay.setObjectName("orderItemsOverlay")
            overlay.setStyleSheet("QWidget#orderItemsOverlay { background-color: rgba(15, 23, 42, 110); }")
            overlay.setGeometry(window.rect())
            overlay.show()
            overlay.raise_()
            self.setParent(window, self.windowFlags())
            self.move(window.geometry().center().x() - self.width() // 2, window.geometry().center().y() - self.height() // 2)
        else:
            available = QApplication.primaryScreen().availableGeometry()
            self.move(available.center().x() - self.width() // 2, available.center().y() - self.height() // 2)
        result = self.exec()
        if overlay:
            overlay.deleteLater()
        return result

    def _header(self):
        header = QHBoxLayout()
        icon = QLabel("📋", objectName="headerIcon")
        icon.setAlignment(Qt.AlignCenter)
        icon.setFixedSize(48, 48)
        title_box = QVBoxLayout()
        title_box.addWidget(QLabel("Chi tiết đơn hàng", objectName="dialogTitle"))
        title_box.addWidget(QLabel(f"Mã đơn: {self.order_code}", objectName="dialogSubtitle"))
        close = QPushButton("×")
        close.setObjectName("closeButton")
        close.setFixedSize(32, 32)
        close.clicked.connect(self.close)
        header.addWidget(icon)
        header.addLayout(title_box)
        header.addStretch()
        header.addWidget(close)
        return header

    def _items_table(self):
        table = QTableWidget()
        table.setObjectName("itemsTable")
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["Sản phẩm", "SL", "Đơn giá", "Thành tiền"])
        table.setRowCount(len(self.items))
        table.verticalHeader().setVisible(False)
        table.setShowGrid(False)
        table.setEditTriggers(QTableWidget.NoEditTriggers)
        table.setSelectionMode(QTableWidget.NoSelection)
        table.setFocusPolicy(Qt.NoFocus)
        table.horizontalHeader().setStretchLastSection(False)
        table.setColumnWidth(0, 390)
        table.setColumnWidth(1, 60)
        table.setColumnWidth(2, 105)
        table.setColumnWidth(3, 115)

        for row, item in enumerate(self.items):
            table.setCellWidget(row, 0, self._product_cell(item))
            table.setCellWidget(row, 1, self._label_cell(str(item["quantity"]), Qt.AlignCenter))
            table.setCellWidget(row, 2, self._label_cell(self._money(item["unit_price"]), Qt.AlignRight | Qt.AlignVCenter, bold=True))
            table.setCellWidget(row, 3, self._label_cell(self._money(item["line_total"]), Qt.AlignRight | Qt.AlignVCenter, bold=True))
            table.setRowHeight(row, 66)
        return table

    def _product_cell(self, item):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(12, 6, 8, 6)
        layout.setSpacing(10)
        cover = QLabel()
        cover.setFixedSize(40, 52)
        image_path = item["image_path"]
        if image_path and os.path.exists(image_path):
            pixmap = QPixmap(image_path)
            cover.setPixmap(pixmap.scaled(40, 52, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation))
        else:
            cover.setStyleSheet("background-color: #0F766E; border-radius: 5px;")
        text = QVBoxLayout()
        text.setSpacing(2)
        text.addWidget(QLabel(item["product_name"], objectName="strongText"))
        text.addWidget(QLabel(item["product_code"], objectName="mutedText"))
        layout.addWidget(cover)
        layout.addLayout(text, 1)
        return widget

    def _label_cell(self, text, alignment, bold=False):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(8, 0, 12, 0)
        label = QLabel(text)
        label.setObjectName("rightText" if bold else "centerText")
        label.setAlignment(alignment)
        layout.addWidget(label)
        return widget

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
            OrderItemsDialog {{ background-color: transparent; font-family: 'Segoe UI'; }}
            QFrame#dialogRoot {{ background-color: {self.COLOR_BG}; border: 1px solid {self.COLOR_BORDER}; border-radius: 16px; }}
            QLabel#headerIcon {{ background-color: {self.COLOR_PRIMARY_SOFT}; color: {self.COLOR_PRIMARY_DARK}; border-radius: 12px; font: 22px 'Segoe UI'; }}
            QLabel#dialogTitle {{ color: {self.COLOR_TEXT}; font: 800 24px 'Segoe UI'; }}
            QLabel#dialogSubtitle, QLabel#mutedText {{ color: {self.COLOR_MUTED}; font: 13px 'Segoe UI'; }}
            QLabel#strongText {{ color: {self.COLOR_TEXT}; font: 800 13px 'Segoe UI'; }}
            QPushButton#closeButton {{ background: transparent; color: {self.COLOR_MUTED}; border: none; font: 18px 'Segoe UI'; font-weight: bold; border-radius: 6px; }}
            QPushButton#closeButton:hover {{ color: #EF4444; background-color: #FEE2E2; }}
            QTableWidget#itemsTable {{
                background-color: {self.COLOR_CARD};
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 12px;
                gridline-color: transparent;
                outline: none;
            }}
            QHeaderView::section {{
                background-color: white;
                color: {self.COLOR_TEXT};
                font: 800 13px 'Segoe UI';
                border: none;
                border-bottom: 1px solid {self.COLOR_BORDER};
                padding: 10px 12px;
            }}
            QLabel#centerText {{ color: {self.COLOR_TEXT}; font: 14px 'Segoe UI'; }}
            QLabel#rightText {{ color: {self.COLOR_TEXT}; font: 800 13px 'Segoe UI'; }}
        """
