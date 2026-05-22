def get_customer_stylesheet(colors):
    """Trả về toàn bộ chuỗi CSS cho trang Khách hàng dựa trên palette màu truyền vào."""
    return f"""
        QFrame#Customer {{
            background-color: {colors['COLOR_BG']};
            font-family: 'Segoe UI';
        }}
        QLabel {{
            background: transparent;
        }}
        QFrame#customerListPanel, QFrame#detailPanel, QFrame#tableBox {{
            background-color: {colors['COLOR_CARD']};
            border: 1px solid {colors['COLOR_BORDER']};
            border-radius: 12px;
        }}
        QFrame#plainSection {{
            background-color: transparent;
            border: none;
        }}
        QLabel#pageTitle {{
            color: {colors['COLOR_TEXT']};
            font: 800 26px 'Segoe UI';
            background: transparent;
        }}
        QLabel#pageSubtitle, QLabel#mutedText, QLabel#hintText {{
            color: {colors['COLOR_MUTED']};
            font: 13px 'Segoe UI';
            background: transparent;
        }}
        QLabel#sectionTitle {{
            color: {colors['COLOR_TEXT']};
            font: 800 17px 'Segoe UI';
            background: transparent;
        }}
        QLabel#strongText, QLabel#rowName {{
            color: {colors['COLOR_TEXT']};
            font: 800 13px 'Segoe UI';
            background: transparent;
        }}
        QLabel#rowText {{
            color: {colors['COLOR_TEXT']};
            font: 13px 'Segoe UI';
            background: transparent;
        }}
        QLabel#tableHeader {{
            color: {colors['COLOR_TEXT']};
            font: 800 12px 'Segoe UI';
            background: transparent;
        }}
        QLabel#arrowText {{
            color: #94A3B8;
            font: 22px 'Segoe UI';
            background: transparent;
        }}
        QLabel#largeAvatar {{
            background-color: {colors['COLOR_PRIMARY']};
            color: white;
            border-radius: 27px;
            font: 900 23px 'Segoe UI';
        }}
        QLabel#kpiValue {{
            color: {colors['COLOR_TEXT']};
            font: 900 23px 'Segoe UI';
            background: transparent;
        }}
        QLabel#tealText, QLabel#tealLink {{
            color: {colors['COLOR_PRIMARY_DARK']};
            font: 800 13px 'Segoe UI';
            background: transparent;
        }}

        QLineEdit#searchInput, QLineEdit#formInput {{
            background-color: white;
            color: {colors['COLOR_TEXT']};
            border: 1px solid {colors['COLOR_BORDER']};
            border-radius: 8px;
            padding: 8px 10px;
            font: 13px 'Segoe UI';
        }}
        QLineEdit#formInput {{
            min-height: 18px;
        }}
        QComboBox#sortCombo {{
            background-color: white;
            color: {colors['COLOR_TEXT']};
            border: 1px solid {colors['COLOR_BORDER']};
            border-radius: 8px;
            padding: 7px 10px;
            min-width: 132px;
            font: 800 13px 'Segoe UI';
        }}
        QComboBox#sortCombo::drop-down {{
            border: none;
            width: 22px;
        }}
        QComboBox#sortCombo QAbstractItemView {{
            background-color: white;
            color: {colors['COLOR_TEXT']};
            border: 1px solid {colors['COLOR_BORDER']};
            selection-background-color: {colors['COLOR_PRIMARY_SOFT']};
            outline: none;
        }}
        QScrollArea#customerScroll {{
            background: transparent;
            border: none;
        }}
        QScrollArea#customerScroll QWidget {{
            background: transparent;
        }}
        QScrollBar:vertical {{
            background: #EEF5F4;
            width: 8px;
            border-radius: 4px;
            margin: 0px;
        }}
        QScrollBar::handle:vertical {{
            background: #A7C9C4;
            min-height: 28px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {colors['COLOR_PRIMARY']};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QPushButton#primaryButton {{
            color: white;
            border: none;
            border-radius: 9px;
            padding: 8px 14px;
            font: 800 14px 'Segoe UI';
            background-color: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {colors['COLOR_PRIMARY']}, stop:1 {colors['COLOR_PRIMARY_DARK']});
        }}
        QPushButton#outlineButton {{
            background-color: white;
            color: {colors['COLOR_PRIMARY_DARK']};
            border: 1px solid {colors['COLOR_BORDER']};
            border-radius: 8px;
            padding: 7px 12px;
            font: 800 13px 'Segoe UI';
        }}
        QPushButton#outlineButton:hover {{
            border-color: {colors['COLOR_PRIMARY']};
            background-color: {colors['COLOR_PRIMARY_SOFT']};
        }}
        QPushButton#iconButton, QPushButton#pageButton {{
            background-color: white;
            color: {colors['COLOR_TEXT']};
            border: 1px solid {colors['COLOR_BORDER']};
            border-radius: 8px;
            font: 800 13px 'Segoe UI';
        }}
        QPushButton#pageButtonActive {{
            background-color: {colors['COLOR_PRIMARY']};
            color: white;
            border: none;
            border-radius: 8px;
            font: 800 13px 'Segoe UI';
        }}
        QFrame#customerRow, QFrame#customerRowActive {{
            border: none;
            border-radius: 8px;
            background-color: transparent;
        }}
        QFrame#customerRow:hover {{
            background-color: #F8FBFA;
        }}
        QFrame#customerRowActive {{
            background-color: {colors['COLOR_PRIMARY_SOFT']};
        }}
        QFrame#separator {{
            background-color: {colors['COLOR_BORDER']};
            border: none;
        }}
    """
