"""
Bảng danh sách sản phẩm (ProductTable).
Tách riêng để dễ quản lý và tái sử dụng.
"""
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView, QWidget, QHBoxLayout, QPushButton, QLabel
from PySide6.QtGui import QColor, QFont
from PySide6.QtCore import Qt

from .css_products import get_table_stylesheet


class ProductTable(QTableWidget):
    """
    QTableWidget tùy chỉnh hiển thị danh sách sản phẩm.
    """

    def __init__(self, colors: dict, parent=None):
        super().__init__(parent)
        self.colors = colors
        self._setup_table()
        self._apply_styles()

    # ──────────────────────────────────────────
    # THIẾT LẬP CẤU TRÚC BẢNG
    # ──────────────────────────────────────────
    def _setup_table(self):
        """Cấu hình các cột và thuộc tính bảng."""
        self.setObjectName("productTable")
        headers = ["", "Mã sản phẩm", "Tên sản phẩm", "Danh mục", "Giá bán", "Giá vốn", "Tồn kho", "Trạng thái"]
        self.setColumnCount(len(headers))
        self.setHorizontalHeaderLabels(headers)
        
        h_header = self.horizontalHeader()
        h_header.setSectionResizeMode(QHeaderView.Interactive)
        
        self.setColumnWidth(0, 40)   # Cột chọn tick
        self.setColumnWidth(1, 130)  # Mã sản phẩm
        self.setColumnWidth(3, 150)  # Danh mục
        self.setColumnWidth(4, 130)  # Giá bán
        self.setColumnWidth(5, 130)  # Giá vốn
        self.setColumnWidth(6, 100)  # Tồn kho
        self.setColumnWidth(7, 130)  # Trạng thái
        
        # Cột Tên sản phẩm tự động co giãn hết diện tích
        h_header.setSectionResizeMode(2, QHeaderView.Stretch)
        
        self.verticalHeader().setVisible(False)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setSelectionMode(QTableWidget.SingleSelection)
        self.setShowGrid(False)
        self.setFocusPolicy(Qt.NoFocus)

        
        # Tăng chiều cao dòng lên 66 giống hệt trang Order
        self.verticalHeader().setDefaultSectionSize(50)
        
        # Cấu hình thanh cuộn dọc mượt mà
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        # Viewport trong suốt tránh đè nền
        self.viewport().setAutoFillBackground(False)

    def _apply_styles(self):
        """Áp dụng style cho bảng."""
        c = self.colors
        style = get_table_stylesheet(
            color_text=c["COLOR_TEXT"],
            color_border=c["COLOR_BORDER"],
            color_selected=c["COLOR_SELECTED"],
            color_bg=c["COLOR_CARD"],
            color_primary=c["COLOR_PRIMARY"]
        )
        self.setStyleSheet(style)

    # ──────────────────────────────────────────
    # NẠP DỮ LIỆU
    # ──────────────────────────────────────────
    def load_data(self, products_data: list):
        """Nạp dữ liệu sản phẩm thật vào bảng với phong cách thiết kế giống trang Order."""
        self.setRowCount(len(products_data))
        for r, row in enumerate(products_data):
            ma, ten, danh_muc, gia_ban, gia_von, ton, trang_thai = row[:7]
            
            # Cột 0 - Nút chọn tick tự chế giống trang Order
            self.setCellWidget(r, 0, self._checkbox_cell())
            
            # Xác định màu nền dòng
            bg_color = "#FDEDED" if trang_thai == "Hết hàng" else None
            
            # Cột 1 - Mã sản phẩm (In đậm, dùng màu primary bắt mắt)
            self._set_item(r, 1, ma, bold=True, color=self.colors["COLOR_PRIMARY"], 
                           align=Qt.AlignCenter, size=12, bg_color=bg_color)
            
            # Cột 2 - Tên sản phẩm (In đậm, màu text chính)
            self._set_item(r, 2, ten, bold=True, color=self.colors["COLOR_TEXT"], 
                           align=Qt.AlignLeft | Qt.AlignVCenter, size=12, bg_color=bg_color)
            
            # Cột 3 - Danh mục (Màu phụ trung tính)
            self._set_item(r, 3, danh_muc, color=self.colors["COLOR_SUBTEXT"], 
                           align=Qt.AlignCenter, size=12, bg_color=bg_color)
            
            # Cột 4 - Giá bán (In đậm nổi bật)
            self._set_item(r, 4, gia_ban, bold=True, color=self.colors["COLOR_TEXT"], 
                           align=Qt.AlignCenter, size=12, bg_color=bg_color)
            
            # Cột 5 - Giá vốn (Màu phụ trung tính)
            self._set_item(r, 5, gia_von, color=self.colors["COLOR_SUBTEXT"], 
                           align=Qt.AlignCenter, size=12, bg_color=bg_color)
            
            # Cột 6 - Tồn kho (Căn giữa trực quan)
            self._set_item(r, 6, str(ton), color=self.colors["COLOR_TEXT"], 
                           align=Qt.AlignCenter, size=12, bg_color=bg_color)
            
            # Cột 7 - Trạng thái (Tự động đổi màu chữ theo trạng thái)
            status_color = "#1ABC9C" if trang_thai == "Còn hàng" else "#E74C3C"
            self._set_item(r, 7, trang_thai, bold=True, color=status_color, 
                           align=Qt.AlignCenter, size=12, bg_color=bg_color)

    # ──────────────────────────────────────────
    # HELPER: TẠO Ô / WIDGET
    # ──────────────────────────────────────────
    def _set_item(self, row, col, text, bold=False, color=None,
                  align=Qt.AlignLeft | Qt.AlignVCenter, size=12, bg_color=None):
        """Hàm gán Widget bọc QLabel để giữ nguyên màu chữ 100% không bị đổi trắng khi được chọn."""
        widget = QWidget()
        bg_style = f"background-color: {bg_color};" if bg_color else "background: transparent;"
        widget.setStyleSheet(f"QWidget {{ {bg_style} border: none; }}")
        
        layout = QHBoxLayout(widget)
        layout.setAlignment(align)
        layout.setContentsMargins(10, 0, 10, 0)
        
        lbl = QLabel(text)
        font_weight = "bold" if bold else "normal"
        color_style = f"color: {color};" if color else ""
        lbl.setStyleSheet(f"""
            QLabel {{
                background: transparent;
                font-family: 'Segoe UI';
                font-size: {size}pt;
                font-weight: {font_weight};
                {color_style}
                border: none;
            }}
        """)
        layout.addWidget(lbl)
        self.setCellWidget(row, col, widget)
        
        # Dummy item để QTableWidget vẫn tính toán được chỉ mục ô
        dummy = QTableWidgetItem()
        self.setItem(row, col, dummy)

    def _checkbox_cell(self) -> QWidget:
        """Tạo widget toggle button tự chế có dấu tích trong suốt tuyệt đối."""
        widget = QWidget()
        widget.setStyleSheet("background: transparent; border: none;")
        layout = QHBoxLayout(widget)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(8, 0, 8, 0)
        
        btn = QPushButton()
        btn.setCheckable(True)
        btn.setFixedSize(20, 20)
        btn.setCursor(Qt.PointingHandCursor)
        
        style = f"""
            QPushButton {{
                background-color: white;
                border: 1px solid {self.colors['COLOR_BORDER']};
                border-radius: 6px;
                color: transparent;
                font: bold 12px 'Segoe UI';
                padding: 0px;
            }}
            QPushButton:hover {{
                border-color: {self.colors['COLOR_PRIMARY']};
                background-color: #E8F8F5;
            }}
            QPushButton:checked {{
                background-color: {self.colors['COLOR_PRIMARY']};
                border-color: {self.colors['COLOR_PRIMARY']};
                color: white;
            }}
        """
        btn.setStyleSheet(style)
        
        # Thay đổi hiển thị text checkmark khi toggle (bật/tắt)
        btn.toggled.connect(lambda checked: btn.setText("✓" if checked else ""))
        
        layout.addWidget(btn)
        return widget
