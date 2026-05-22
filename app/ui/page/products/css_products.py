"""
CSS stylesheet module cho trang Products (Sản phẩm).
"""

def get_page_bg_stylesheet(color_bg: str) -> str:
    return f"Products {{ background-color: {color_bg}; }}"

def get_title_stylesheet(color_text: str) -> str:
    return f"font: bold 25px 'Segoe UI'; color: {color_text};"

def get_subtitle_stylesheet(color_subtext: str) -> str:
    return f"font: 19px 'Segoe UI'; color: {color_subtext};"

def get_outline_button_stylesheet(color_card: str, color_text: str, color_border: str, color_hover: str) -> str:
    return f"""
        QPushButton {{
            font: bold 19px 'Segoe UI'; background-color: {color_card};
            color: {color_text}; border: 2px solid {color_border};
            border-radius: 8px; padding: 6px 12px;
        }}
        QPushButton:hover {{ background-color: {color_hover}; }}
    """

def get_primary_button_stylesheet(color_primary: str) -> str:
    return f"""
        QPushButton {{
            font: bold 19px 'Segoe UI'; background-color: {color_primary};
            color: white; border: none; border-radius: 8px; padding: 6px 12px;
        }}
        QPushButton:hover {{ background-color: #16A085; }}
    """

def get_panel_stylesheet(color_card: str, color_border: str) -> str:
    return f"QFrame {{ background-color: {color_card}; border: 2px solid {color_border}; border-radius: 10px; }}"

def get_panel_title_stylesheet(color_text: str) -> str:
    return f"font: bold 18px 'Segoe UI'; color: {color_text}; border: none;"

def get_panel_add_btn_stylesheet(color_primary: str) -> str:
    return f"background-color: {color_primary}; color: white; font: bold 21px 'Segoe UI'; border-radius: 6px;"

def get_divider_line_stylesheet(color_border: str) -> str:
    return f"background-color: {color_border}; border: none;"

def get_category_row_stylesheet(color_primary: str, color_text: str, is_selected: bool) -> str:
    tc = color_primary if is_selected else color_text
    fw = "bold" if is_selected else "normal"
    return f"color: {tc}; font: {fw} 16px 'Segoe UI';"

def get_category_count_stylesheet(color_subtext: str) -> str:
    return f"color: {color_subtext}; font: 16px 'Segoe UI';"

def get_filter_clear_btn_stylesheet(color_primary: str) -> str:
    return f"color: {color_primary}; font: 14px 'Segoe UI'; background: transparent; border: none;"

def get_filter_combobox_stylesheet(color_card: str, color_text: str, color_border: str, color_primary: str) -> str:
    return f"""
        QComboBox {{
            background-color: {color_card}; color: {color_text};
            border: 1px solid {color_border}; border-radius: 6px; padding: 4px;
            font: 16px 'Segoe UI';
        }}
        QComboBox QAbstractItemView {{
            background-color: {color_card}; color: {color_text};
            selection-background-color: {color_primary};
            selection-color: white;
        }}
    """

def get_filter_input_stylesheet(color_card: str, color_text: str, color_border: str) -> str:
    return f"background-color: {color_card}; color: {color_text}; border: 1px solid {color_border}; border-radius: 6px; padding: 4px; font: 14px 'Segoe UI';"

def get_filter_apply_btn_stylesheet(color_primary: str) -> str:
    return f"""
        QPushButton {{
            font: bold 16px 'Segoe UI'; background-color: {color_primary};
            color: white; border: none; border-radius: 8px; padding: 6px;
        }}
        QPushButton:hover {{ background-color: #16A085; }}
    """

def get_table_header_lbl_stylesheet(color_text: str) -> str:
    return f"font: bold 19px 'Segoe UI'; color: {color_text}; border: none;"

def get_table_combobox_stylesheet(color_card: str, color_text: str, color_border: str, color_primary: str) -> str:
    return f"""
        QComboBox {{
            background-color: {color_card}; color: {color_text};
            font: 16px 'Segoe UI'; border: 1px solid {color_border}; border-radius: 6px; padding: 4px;
        }}
        QComboBox QAbstractItemView {{
            background-color: {color_card}; color: {color_text};
            selection-background-color: {color_primary};
            selection-color: white;
        }}
    """

def get_table_stylesheet(color_text: str, color_border: str, color_selected: str, color_bg: str, color_primary: str) -> str:
    return f"""
        QTableWidget#productTable {{
            background-color: transparent;
            border: none;
            gridline-color: transparent;
            outline: none;
        }}
        QTableWidget#productTable::item {{
            border-bottom: 1px solid {color_border};
            background-color: transparent;
        }}
        QTableWidget#productTable::item:hover {{
            background-color: #F9FAFB;
        }}
        QTableWidget#productTable::item:selected {{
            background-color: {color_selected};
            border: none;
        }}
        QTableWidget#productTable::item:focus {{
            outline: none;
            background-color: {color_selected};
            border: none;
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
            border-right: none;
            border-left: none;
            padding: 10px;
        }}
        QScrollBar:vertical {{
            background: #EEF5F4;
            width: 8px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical {{
            background: #A7C9C4;
            min-height: 20px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {color_primary};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
    """

def get_pager_btn_stylesheet(color_primary: str, color_card: str, color_text: str, color_border: str, is_active: bool) -> str:
    if is_active:
        return f"background-color: {color_primary}; color: white; border: none; border-radius: 6px; font: 13px 'Segoe UI';"
    else:
        return f"background-color: {color_card}; color: {color_text}; border: 1px solid {color_border}; border-radius: 6px; font: 13px 'Segoe UI';"
