"""CSS stylesheet module cho trang Order (Đơn hàng).

Tập trung toàn bộ stylesheet vào đây để order.py chỉ chứa logic bố cục thuần tuý.
Mỗi hàm nhận các giá trị màu cần thiết và trả về chuỗi QSS tương ứng.
"""


def get_scrollbar_stylesheet(color_primary: str, color_primary_dark: str) -> str:
    """Scrollbar dùng chung cho QScrollArea và QTableWidget."""
    return f"""
        QScrollBar:vertical {{
            background: #EEF2F6;
            width: 8px;
            border-radius: 4px;
            margin: 2px;
        }}
        QScrollBar::handle:vertical {{
            background: {color_primary};
            min-height: 40px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {color_primary_dark};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background: none;
        }}
    """


def get_table_stylesheet(color_border: str, color_primary_soft: str, color_text: str) -> str:
    """Stylesheet cho QTableWidget danh sách đơn hàng."""
    return f"""
        QTableWidget#orderTable {{
            background-color: transparent;
            border: none;
            gridline-color: transparent;
            outline: none;
        }}
        QTableWidget#orderTable::item {{
            border-bottom: 1px solid {color_border};
        }}
        QTableWidget#orderTable::item:selected {{
            background-color: {color_primary_soft};
            color: {color_text};
        }}
        QHeaderView {{
            background-color: #F9FAFB;
            border: none;
        }}
        QHeaderView::section {{
            background-color: #F9FAFB;
            color: #374151;
            font: bold 13px 'Segoe UI';
            border: none;
            border-bottom: 2px solid {color_border};
            padding: 10px;
        }}
    """


def get_header_icon_stylesheet(color_primary_soft: str, color_primary_dark: str) -> str:
    """Icon hình vuông tròn góc ở góc trái tiêu đề trang."""
    return f"""
        background-color: {color_primary_soft};
        color: {color_primary_dark};
        border-radius: 12px;
        font: 26px 'Segoe UI';
    """


def get_outline_button_stylesheet(color_card: str, color_text: str,
                                  color_border: str, color_primary: str) -> str:
    """Nút viền (Xuất Excel / Xuất PDF)."""
    return f"""
        QPushButton {{
            font: bold 14px 'Segoe UI';
            background-color: {color_card};
            color: {color_text};
            border: 1px solid {color_border};
            border-radius: 8px;
            padding: 0 16px;
        }}
        QPushButton:hover {{
            background-color: #F9FAFB;
            border-color: {color_primary};
        }}
    """


def get_primary_button_stylesheet(color_primary: str, color_primary_dark: str) -> str:
    """Nút chính có gradient (Tạo đơn hàng)."""
    return f"""
        QPushButton {{
            font: bold 14px 'Segoe UI';
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {color_primary}, stop:1 {color_primary_dark});
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0 18px;
        }}
        QPushButton:hover {{
            background-color: {color_primary_dark};
        }}
    """


def get_kpi_card_stylesheet(color_card: str, color_border: str, accent_color: str) -> str:
    """Card KPI thống kê."""
    return f"""
        QFrame#kpiCard {{
            background-color: {color_card};
            border: 1px solid {color_border};
            border-radius: 12px;
        }}
        QFrame#kpiCard:hover {{
            border-color: {accent_color};
        }}
    """


def get_kpi_icon_stylesheet(bg_color: str, border_color: str) -> str:
    """Icon emoji tròn trong KPI card."""
    return f"""
        background-color: {bg_color};
        border: 1px solid {border_color};
        border-radius: 19px;
        font: 18px 'Segoe UI';
    """


def get_kpi_pct_stylesheet(is_up: bool) -> str:
    """Badge phần trăm tăng/giảm trong KPI card."""
    color  = "#10B981" if is_up else "#EF4444"
    bg     = "#E6FAF6" if is_up else "#FEE2E2"
    return f"""
        color: {color};
        font: bold 13px 'Segoe UI';
        background-color: {bg};
        border-radius: 8px;
        padding: 2px 8px;
    """


def get_filter_panel_stylesheet(color_card: str, color_border: str) -> str:
    """Panel bộ lọc."""
    return f"""
        QFrame#filterPanel {{
            background-color: {color_card};
            border: 1px solid {color_border};
            border-radius: 12px;
        }}
    """


def get_search_widget_stylesheet(color_border: str, color_primary: str) -> str:
    """Ô tìm kiếm trong filter panel."""
    return f"""
        QWidget {{
            background-color: #F9FAFB;
            border: 1px solid {color_border};
            border-radius: 8px;
        }}
        QWidget:focus-within {{
            border-color: {color_primary};
            background-color: white;
        }}
    """


def get_apply_button_stylesheet(color_primary_soft: str, color_primary_dark: str,
                                 color_primary: str) -> str:
    """Nút 'Áp dụng' trong filter panel."""
    return f"""
        QPushButton {{
            font: bold 13px 'Segoe UI';
            background-color: {color_primary_soft};
            color: {color_primary_dark};
            border: 1px solid #A7F3D0;
            border-radius: 8px;
            padding: 0 16px;
        }}
        QPushButton:hover {{
            background-color: {color_primary};
            color: white;
            border-color: {color_primary};
        }}
    """


def get_refresh_button_stylesheet(color_text: str, color_border: str) -> str:
    """Nút 'Làm mới' trong filter panel."""
    return f"""
        QPushButton {{
            font: bold 13px 'Segoe UI';
            background-color: #F3F4F6;
            color: {color_text};
            border: 1px solid {color_border};
            border-radius: 8px;
            padding: 0 16px;
        }}
        QPushButton:hover {{
            background-color: #E5E7EB;
        }}
    """


def get_table_panel_stylesheet(color_card: str, color_border: str) -> str:
    """Panel bao bọc bảng đơn hàng."""
    return f"""
        QFrame#tablePanel {{
            background-color: {color_card};
            border: 1px solid {color_border};
            border-radius: 12px;
        }}
    """
