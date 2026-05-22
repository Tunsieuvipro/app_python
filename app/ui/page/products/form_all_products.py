# -*- coding: utf-8 -*-
"""
Module chứa component Giao diện người dùng (GUI) cho "Danh mục sản phẩm".
Được thiết kế lại dựa trên thiết kế của form_sales (không viền mặc định, có nút X tùy chỉnh, viền mềm mại).
"""

import sys
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QComboBox, QTableWidget, QTableWidgetItem,
    QHeaderView, QGraphicsDropShadowEffect, QFrame, QPushButton,
    QApplication, QWidget
)
from app.database.db import add_category, get_categories_with_counts, get_total_product_stock
from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtGui import QColor, QFont


class ProductCategoryWidget(QDialog):
    """
    Component hiển thị và quản lý Danh mục sản phẩm dạng Dialog không viền (Frameless).
    Tích hợp bóng đổ mượt mà, nút Đóng tự thiết kế và bộ lọc tìm kiếm thực tế.
    """
    
    category_selected = Signal(str)

    COLOR_PRIMARY = "#1ABC9C"
    COLOR_PRIMARY_HOVER = "#16A085"
    COLOR_PRIMARY_PRESS = "#117A65"
    COLOR_TEXT = "#2D3436"
    COLOR_SUBTEXT = "#64748B"
    COLOR_BORDER = "#E2E8F0"  # Viền xám mềm mại nhã nhặn, không phải màu đen
    COLOR_BG_INPUT = "#F8FAFC"
    COLOR_HIGHLIGHT_BG = "#E8F8F5"

    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Cấu hình cửa sổ không viền mặc định giống form_sales
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowTitle("Danh mục sản phẩm")
        
        self.setMinimumSize(420, 630)
        self.resize(420, 630)
        
        self._init_ui()
        self._load_data()
        self._setup_connections()

    def exec_with_overlay(self, parent=None):
        """Mở dialog dạng Modal kèm làm tối background giống form_sales."""
        parent = parent or self.parentWidget()
        overlay = None
        if parent:
            window = parent.window()
            overlay = QWidget(window)
            overlay.setObjectName("categoryOverlay")
            overlay.setStyleSheet("QWidget#categoryOverlay { background-color: rgba(15, 23, 42, 110); }")
            overlay.setGeometry(window.rect())
            overlay.show()
            overlay.raise_()
            self.setParent(window, self.windowFlags())
            self.move(
                window.geometry().center().x() - self.width() // 2,
                window.geometry().center().y() - self.height() // 2
            )
        else:
            available = QApplication.primaryScreen().availableGeometry()
            self.move(
                available.center().x() - self.width() // 2,
                available.center().y() - self.height() // 2
            )
        result = self.exec()
        if overlay:
            overlay.deleteLater()
        return result

    def reload_data(self):
        self._load_data()

    def _load_data(self):
        db_categories = get_categories_with_counts()
        self.categories_data = []
        for name, count, _ in db_categories:
            self.categories_data.append({"name": name, "count": count})
        self.total_products = self.calculate_total_products()
        self.total_label.setText(f"Tổng: {self.total_products}")
        self._handle_filter_and_sort()

    def calculate_total_products(self):
        """Tính tổng số lượng tồn kho của tất cả sản phẩm."""
        return get_total_product_stock()

    def _init_ui(self):
        # 1. Root Layout cho Dialog để chứa shadow rìa
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(0)
        
        # 2. KHUNG CHỨA CHÍNH (Card Frame)
        self.card_frame = QFrame()
        self.card_frame.setObjectName("CategoryCard")
        
        # Shadow effect mượt mà
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(6)
        shadow.setColor(QColor(15, 23, 42, 45))
        self.card_frame.setGraphicsEffect(shadow)
        
        card_layout = QVBoxLayout(self.card_frame)
        card_layout.setContentsMargins(22, 18, 22, 18)
        card_layout.setSpacing(16)
        
        add_title = QLabel("Thêm sản phẩm")
        add_title.setObjectName("AddTitleLabel")
        card_layout.addWidget(add_title)

        add_category_layout = QHBoxLayout()
        add_category_layout.setSpacing(8)

        self.category_name_input = QLineEdit()
        self.category_name_input.setObjectName("SearchInput")
        self.category_name_input.setPlaceholderText("Nhập tên danh mục...")

        self.add_category_btn = QPushButton("Thêm")
        self.add_category_btn.setObjectName("AddCategoryButton")
        self.add_category_btn.setCursor(Qt.PointingHandCursor)
        self.add_category_btn.setFixedWidth(82)

        add_category_layout.addWidget(self.category_name_input)
        add_category_layout.addWidget(self.add_category_btn)
        card_layout.addLayout(add_category_layout)

        # 3. HEADER (Tiêu đề + Nút Đóng X)
        header_layout = QHBoxLayout()
        header_layout.setSpacing(12)
        
        self.lbl_title = QLabel("Danh mục sản phẩm")
        self.lbl_title.setObjectName("TitleLabel")
        
        close_btn = QPushButton("✕")
        close_btn.setObjectName("closeButton")
        close_btn.setFixedSize(28, 28)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        
        header_layout.addWidget(self.lbl_title)
        header_layout.addStretch()
        header_layout.addWidget(close_btn)
        card_layout.addLayout(header_layout)
        
        # 4. THANH TÌM KIẾM & LỌC
        filter_layout = QVBoxLayout()
        filter_layout.setSpacing(10)
        
        self.search_input = QLineEdit()
        self.search_input.setObjectName("SearchInput")
        self.search_input.setPlaceholderText("Tìm kiếm danh mục...")
        self.search_input.setClearButtonEnabled(True)
        
        self.sort_combo = QComboBox()
        self.sort_combo.setObjectName("SortCombo")
        self.sort_combo.setCursor(Qt.PointingHandCursor)
        self.sort_combo.addItems([
            "Sắp xếp mặc định",
            "Tăng dần",
            "Giảm dần",
            "A - Z"
        ])
        
        filter_layout.addWidget(self.search_input)
        filter_layout.addWidget(self.sort_combo)
        card_layout.addLayout(filter_layout)

        total_layout = QHBoxLayout()
        total_layout.setContentsMargins(0, -4, 4, -8)
        total_layout.addStretch()

        self.total_label = QLabel("Tổng: 0")
        self.total_label.setObjectName("TotalLabel")
        self.total_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.total_label.setFixedWidth(90)
        total_layout.addWidget(self.total_label)
        card_layout.addLayout(total_layout)
        
        # 5. BẢNG DỮ LIỆU
        self.table = QTableWidget()
        self.table.setObjectName("CategoryTable")
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Tên danh mục", "Số lượng"])
        
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setShowGrid(False)
        self.table.setFocusPolicy(Qt.NoFocus)
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        h_header = self.table.horizontalHeader()
        h_header.setSectionResizeMode(0, QHeaderView.Stretch)
        h_header.setSectionResizeMode(1, QHeaderView.Fixed)
        self.table.setColumnWidth(1, 90)
        self.table.verticalHeader().setDefaultSectionSize(40)
        
        # Đặt chiều cao phù hợp để lấp đầy dialog
        self.table.setFixedHeight(330)
        
        card_layout.addWidget(self.table)
        root_layout.addWidget(self.card_frame)
        
        self._apply_stylesheets()

    def _apply_stylesheets(self):
        stylesheet = f"""
            /* Định dạng Card chứa */
            QFrame#CategoryCard {{
                background-color: #FFFFFF;
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 16px;
            }}
            
            /* Tiêu đề */
            QLabel#TitleLabel {{
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 18px;
                font-weight: 800;
                color: {self.COLOR_TEXT};
                border: none;
            }}

            QLabel#AddTitleLabel {{
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 13px;
                font-weight: 700;
                color: {self.COLOR_SUBTEXT};
                border: none;
            }}

            QLabel#TotalLabel {{
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 12px;
                font-weight: 800;
                color: {self.COLOR_PRIMARY};
                border: none;
                padding-right: 4px;
            }}
            
            /* Nút đóng X tùy chỉnh giống form_sales */
            QPushButton#closeButton {{
                background: transparent;
                color: {self.COLOR_SUBTEXT};
                border: none;
                font: 14px 'Segoe UI';
                font-weight: bold;
                border-radius: 6px;
            }}
            QPushButton#closeButton:hover {{
                color: #EF4444;
                background-color: #FEE2E2;
            }}

            QPushButton#AddCategoryButton {{
                background-color: {self.COLOR_PRIMARY};
                color: #FFFFFF;
                border: none;
                border-radius: 8px;
                padding: 8px 12px;
                font-family: 'Segoe UI';
                font-size: 13px;
                font-weight: 700;
            }}
            QPushButton#AddCategoryButton:hover {{
                background-color: {self.COLOR_PRIMARY_HOVER};
            }}
            QPushButton#AddCategoryButton:pressed {{
                background-color: {self.COLOR_PRIMARY_PRESS};
            }}
            
            /* Thanh tìm kiếm */
            QLineEdit#SearchInput {{
                background-color: {self.COLOR_BG_INPUT};
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 8px;
                padding: 8px 12px;
                font-family: 'Segoe UI';
                font-size: 13px;
                color: {self.COLOR_TEXT};
            }}
            QLineEdit#SearchInput:focus {{
                border: 1.5px solid {self.COLOR_PRIMARY};
                background-color: #FFFFFF;
            }}
            
            /* ComboBox sắp xếp */
            QComboBox#SortCombo {{
                background-color: {self.COLOR_BG_INPUT};
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 8px;
                padding: 8px 12px;
                font-family: 'Segoe UI';
                font-size: 13px;
                color: {self.COLOR_TEXT};
            }}
            QComboBox#SortCombo:focus {{
                border: 1.5px solid {self.COLOR_PRIMARY};
                background-color: #FFFFFF;
            }}
            QComboBox#SortCombo QAbstractItemView {{
                background-color: #FFFFFF;
                color: #1F2937;
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 6px;
                selection-background-color: #F1F5F9;
                selection-color: #1F2937;
                outline: 0px;
            }}
            QComboBox#SortCombo QAbstractItemView::item {{
                color: #1F2937;
                background-color: #FFFFFF;
                padding: 8px 12px;
                min-height: 24px;
            }}
            QComboBox#SortCombo QAbstractItemView::item:selected,
            QComboBox#SortCombo QAbstractItemView::item:hover {{
                background-color: #F1F5F9;
                color: #1F2937;
            }}
            
            /* Bảng dữ liệu */
            QTableWidget#CategoryTable {{
                background-color: transparent;
                border: none;
                gridline-color: transparent;
                outline: none;
            }}
            QTableWidget#CategoryTable::item {{
                border-bottom: 1px solid #F1F5F9;
                padding: 6px;
            }}
            QTableWidget#CategoryTable::item:hover {{
                background-color: #F8FAFC;
            }}
            QTableWidget#CategoryTable::item:selected {{
                background-color: #F8FAFC;
                color: {self.COLOR_TEXT};
                border-left: 4px solid #F97316;
            }}
            
            /* Tiêu đề cột của bảng */
            QHeaderView::section {{
                background-color: #F8FAFC;
                color: {self.COLOR_SUBTEXT};
                font-family: 'Segoe UI', Arial;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-bottom: 2px solid #F1F5F9;
                padding: 6px 4px;
            }}
            
            /* Tùy chỉnh thanh cuộn dọc (Scrollbar) màu cam tinh tế */
            QScrollBar:vertical {{
                background: #FFF7ED;
                width: 6px;
                border-radius: 3px;
                margin: 0px;
            }}
            QScrollBar::handle:vertical {{
                background: #FFD8A8;
                min-height: 20px;
                border-radius: 3px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: #F97316;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """
        self.setStyleSheet(stylesheet)

    def _setup_connections(self):
        self.add_category_btn.clicked.connect(self._on_add_category_clicked)
        self.category_name_input.returnPressed.connect(self._on_add_category_clicked)
        self.search_input.textChanged.connect(self._handle_filter_and_sort)
        self.sort_combo.currentIndexChanged.connect(self._handle_filter_and_sort)
        self.table.itemClicked.connect(self._on_item_clicked)

    @Slot()
    def _on_add_category_clicked(self):
        category_name = self.category_name_input.text().strip()
        if not category_name:
            return

        if add_category(category_name):
            self.category_name_input.clear()
            self.reload_data()

    @Slot()
    def _handle_filter_and_sort(self):
        search_query = self.search_input.text().strip().lower()
        sort_mode = self.sort_combo.currentIndex()

        filtered_rows = []
        for item in self.categories_data:
            if not search_query or search_query in item["name"].lower():
                filtered_rows.append(item)

        if sort_mode == 1:
            filtered_rows.sort(key=lambda x: x["count"])
        elif sort_mode == 2:
            filtered_rows.sort(key=lambda x: x["count"], reverse=True)
        elif sort_mode == 3:
            filtered_rows.sort(key=lambda x: x["name"].lower())

        self._populate_table(filtered_rows)

    def _populate_table(self, data_list):
        self.table.setRowCount(len(data_list))
        
        for r, row_data in enumerate(data_list):
            name = row_data["name"]
            count = row_data["count"]
            
            item_name = QTableWidgetItem(name)
            item_count = QTableWidgetItem(str(count))

            normal_font = QFont("Segoe UI", 10)
            item_name.setFont(normal_font)
            item_count.setFont(normal_font)

            item_name.setForeground(QColor(self.COLOR_TEXT))
            item_count.setForeground(QColor(self.COLOR_SUBTEXT))

            item_name.setBackground(QColor("#FFFFFF"))
            item_count.setBackground(QColor("#FFFFFF"))
            
            item_name.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_count.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            
            self.table.setItem(r, 0, item_name)
            self.table.setItem(r, 1, item_count)

    @Slot(QTableWidgetItem)
    def _on_item_clicked(self, item):
        row = item.row()
        name_item = self.table.item(row, 0)
        if name_item:
            category_name = name_item.text()
            print(f"[ProductCategoryWidget] Người dùng chọn danh mục: '{category_name}'")
            self.category_selected.emit(category_name)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProductCategoryWidget()
    window.show()
    sys.exit(app.exec())
