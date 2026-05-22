"""
Các component giao diện phụ cho trang Sales (Bán hàng).
Bao gồm ProductCardWidget và CartItemWidget.
"""
import os
from PySide6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QWidget, QGraphicsDropShadowEffect
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QPixmap

class ProductCardWidget(QFrame):
    """
    Component hiển thị một thẻ sản phẩm trong Grid sản phẩm.
    """
    add_to_cart = Signal(tuple)  # Emit product tuple when clicked

    def __init__(self, product: tuple, parent=None):
        super().__init__(parent)
        self.product = product
        self._setup_ui()
        self._shadow()

    def _setup_ui(self):
        # Hỗ trợ cả định dạng cũ 7 phần tử và định dạng động 8 phần tử từ DB
        if len(self.product) == 8:
            code, name, category, price, cost, stock, status, image_path = self.product
            color = "#0F766E"  # Màu mặc định nếu không có ảnh
            soft = "#CCFBF1"
        else:
            name, code, category, price, stock, color, soft = self.product
            image_path = ""

        self.setObjectName("productCard")
        self.setMinimumSize(190, 250)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(9)

        cover = QLabel()
        cover.setObjectName("bookCover")
        cover.setAlignment(Qt.AlignCenter)
        cover.setFixedSize(128, 128)
        
        # Thiết lập ảnh nền nếu có
        if image_path and os.path.exists(image_path):
            pixmap = QPixmap(image_path)
            if not pixmap.isNull():
                cover.setPixmap(pixmap.scaled(128, 128, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation))
            cover.setStyleSheet("QLabel#bookCover { background-color: #F8FAFC; border-radius: 10px; }")
        else:
            cover.setText("")
            cover.setStyleSheet(f"QLabel#bookCover {{ background-color: {color}; border-radius: 10px; }}")

        layout.addWidget(cover, alignment=Qt.AlignCenter)

        title = QLabel(name)
        title.setObjectName("productName")
        title.setWordWrap(True)
        
        # Gắn thêm tên danh mục cùng mã sản phẩm
        sku_lbl = QLabel(f"{code} | {category}")
        sku_lbl.setObjectName("smallMuted")
        
        meta = QHBoxLayout()
        price_lbl = QLabel(price)
        price_lbl.setObjectName("priceText")
        stock_lbl = QLabel(f"Tồn: {stock}")
        stock_lbl.setObjectName("stockPill")
        meta.addWidget(price_lbl)
        meta.addStretch()
        meta.addWidget(stock_lbl)
        
        add = QPushButton("+ Thêm vào giỏ")
        add.setObjectName("addCartButton")
        add.setCursor(Qt.PointingHandCursor)
        add.clicked.connect(lambda: self.add_to_cart.emit(self.product))
        
        layout.addWidget(title)
        layout.addWidget(sku_lbl)
        layout.addLayout(meta)
        layout.addWidget(add)

    def _shadow(self):
        effect = QGraphicsDropShadowEffect(self)
        effect.setBlurRadius(22)
        effect.setOffset(0, 6)
        effect.setColor(QColor(15, 118, 110, 28))
        self.setGraphicsEffect(effect)


class CartItemWidget(QFrame):
    """
    Component hiển thị một item trong giỏ hàng.
    """
    quantity_changed = Signal(str, int)  # Emit (sku, delta)
    removed = Signal(str)  # Emit (sku)

    def __init__(self, item: tuple, parent=None):
        super().__init__(parent)
        self.item = item
        self._setup_ui()

    def _setup_ui(self):
        # Hỗ trợ cả định dạng cũ 6 phần tử và định dạng động 7 phần tử
        if len(self.item) == 7:
            code, name, price_str, qty, total_str, image_path, color = self.item
        else:
            name, code, price_str, qty, total_str, color = self.item
            image_path = ""

        self.setObjectName("cartItem")
        
        row_layout = QHBoxLayout(self)
        row_layout.setContentsMargins(10, 10, 10, 10)
        row_layout.setSpacing(10)

        thumb = QLabel()
        thumb.setFixedSize(42, 54)
        
        # Đổ ảnh sản phẩm vào ảnh thu nhỏ của giỏ hàng nếu có
        if image_path and os.path.exists(image_path):
            path_for_css = image_path.replace("\\", "/")
            thumb.setStyleSheet(f"border-image: url('{path_for_css}') 0 0 0 0 stretch stretch; border-radius: 7px; border: none;")
        else:
            thumb.setStyleSheet(f"background-color: {color}; border-radius: 7px; border: none;")
        
        info = QVBoxLayout()
        info.setSpacing(2)
        title = QLabel(name)
        title.setObjectName("cartItemName")
        sku_lbl = QLabel(code)
        sku_lbl.setObjectName("smallMuted")
        price_lbl = QLabel(price_str)
        price_lbl.setObjectName("smallMuted")
        info.addWidget(title)
        info.addWidget(sku_lbl)
        info.addWidget(price_lbl)

        qty_layout = QHBoxLayout()
        qty_layout.setSpacing(4)
        
        minus_btn = QPushButton("-")
        minus_btn.setObjectName("qtyButton")
        minus_btn.setFixedSize(26, 26)
        minus_btn.setCursor(Qt.PointingHandCursor)
        minus_btn.clicked.connect(lambda: self.quantity_changed.emit(code, -1))
        
        qty_val = QPushButton(str(qty))
        qty_val.setObjectName("qtyValue")
        qty_val.setFixedSize(26, 26)
        
        plus_btn = QPushButton("+")
        plus_btn.setObjectName("qtyButton")
        plus_btn.setFixedSize(26, 26)
        plus_btn.setCursor(Qt.PointingHandCursor)
        plus_btn.clicked.connect(lambda: self.quantity_changed.emit(code, 1))
        
        qty_layout.addWidget(minus_btn)
        qty_layout.addWidget(qty_val)
        qty_layout.addWidget(plus_btn)

        right = QVBoxLayout()
        right.setSpacing(6)
        
        remove = QPushButton("×")
        remove.setObjectName("removeButton")
        remove.setFixedSize(26, 24)
        remove.setCursor(Qt.PointingHandCursor)
        remove.clicked.connect(lambda: self.removed.emit(code))
        
        total_lbl = QLabel(total_str)
        total_lbl.setObjectName("lineTotal")
        total_lbl.setAlignment(Qt.AlignRight)
        
        right.addWidget(remove, 0, Qt.AlignRight)
        right.addLayout(qty_layout)
        right.addWidget(total_lbl)

        row_layout.addWidget(thumb)
        row_layout.addLayout(info, 1)
        row_layout.addLayout(right)
