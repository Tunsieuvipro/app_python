"""
CSS stylesheet module cho trang Voucher (Khuyến mãi).
"""

def get_voucher_stylesheet(colors: dict) -> str:
    COLOR_BG = colors.get("COLOR_BG", "#F6FAF9")
    COLOR_CARD = colors.get("COLOR_CARD", "#FFFFFF")
    COLOR_TEXT = colors.get("COLOR_TEXT", "#102033")
    COLOR_MUTED = colors.get("COLOR_MUTED", "#637083")
    COLOR_BORDER = colors.get("COLOR_BORDER", "#DCEAE7")
    COLOR_LINE = colors.get("COLOR_LINE", "#EEF4F3")
    COLOR_PRIMARY = colors.get("COLOR_PRIMARY", "#12B89F")
    COLOR_PRIMARY_DARK = colors.get("COLOR_PRIMARY_DARK", "#0A8F83")
    COLOR_PRIMARY_SOFT = colors.get("COLOR_PRIMARY_SOFT", "#DFF8F4")
    COLOR_DANGER = colors.get("COLOR_DANGER", "#E5484D")

    return f"""
        QFrame#VoucherPage, QWidget#pageContent {{
            background-color: {COLOR_BG};
            font-family: 'Segoe UI';
        }}
        QLabel {{
            background: transparent;
        }}
        QTableWidget#voucherTable QWidget {{
            background: transparent;
        }}
        QScrollArea#pageScroll {{
            border: none;
            background: {COLOR_BG};
        }}
        QScrollArea#pageScroll > QWidget > QWidget {{
            background: {COLOR_BG};
        }}
        QLabel#pageTitle {{
            color: {COLOR_TEXT};
            font: 900 27px 'Segoe UI';
        }}
        QLabel#pageSubtitle, QLabel#pageInfo {{
            color: {COLOR_MUTED};
            font: 13px 'Segoe UI';
        }}
        QPushButton#primaryButton {{
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0 18px;
            font: 800 14px 'Segoe UI';
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
        }}
        QPushButton#primaryButton:hover {{
            background-color: {COLOR_PRIMARY_DARK};
        }}
        QFrame#statCard, QFrame#listCard, QFrame#detailPanel, QFrame#innerPanel {{
            background-color: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 14px;
        }}
        QLabel#statTitle {{
            color: #405065;
            font: 12px 'Segoe UI';
        }}
        QLabel#statValue {{
            color: {COLOR_TEXT};
            font: 900 20px 'Segoe UI';
        }}
        QLabel#statSub {{
            color: {COLOR_MUTED};
            font: 12px 'Segoe UI';
        }}
        QLineEdit#searchInput, QComboBox#filterCombo, QComboBox#perPageCombo {{
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            border-radius: 9px;
            padding: 8px 12px;
            font: 13px 'Segoe UI';
        }}
        QLineEdit#searchInput:focus, QComboBox#filterCombo:hover, QComboBox#perPageCombo:hover {{
            border: 1px solid {COLOR_PRIMARY};
        }}
        QComboBox#filterCombo {{
            min-width: 160px;
        }}
        QComboBox#perPageCombo {{
            min-width: 96px;
            min-height: 30px;
        }}
        QComboBox::drop-down {{
            border: none;
            width: 24px;
        }}
        QComboBox QAbstractItemView {{
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            selection-background-color: {COLOR_PRIMARY_SOFT};
            selection-color: {COLOR_TEXT};
            outline: none;
        }}
        QPushButton#searchButton {{
            color: white;
            border: none;
            border-radius: 9px;
            padding: 0 18px;
            font: 800 15px 'Segoe UI';
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
        }}
        QPushButton#searchButton:hover {{
            background-color: {COLOR_PRIMARY_DARK};
        }}
        QTableWidget#voucherTable {{
            background: white;
            border: none;
            outline: none;
            color: {COLOR_TEXT};
            font: 13px 'Segoe UI';
            gridline-color: transparent;
        }}
        QTableWidget#voucherTable::item {{
            border-bottom: 1px solid {COLOR_LINE};
            padding: 8px;
        }}
        QTableWidget#voucherTable::item:selected {{
            background: #EAF9F6;
            color: {COLOR_TEXT};
        }}
        QHeaderView::section {{
            background: white;
            color: {COLOR_TEXT};
            border: none;
            border-bottom: 1px solid {COLOR_BORDER};
            padding: 12px 8px;
            font: 800 12px 'Segoe UI';
        }}
        QLabel#cellTitle {{
            color: {COLOR_TEXT};
            font: 800 13px 'Segoe UI';
        }}
        QLabel#cellSub, QLabel#smallCell {{
            color: {COLOR_MUTED};
            font: 12px 'Segoe UI';
        }}
        QLabel#valueText {{
            color: {COLOR_TEXT};
            font: 900 13px 'Segoe UI';
        }}
        QLabel#typeIcon {{
            color: {COLOR_PRIMARY_DARK};
            background: {COLOR_PRIMARY_SOFT};
            border-radius: 13px;
            font: 900 13px 'Segoe UI';
        }}
        QPushButton#pageButton, QPushButton#pageButtonActive {{
            border-radius: 8px;
            font: 800 13px 'Segoe UI';
        }}
        QPushButton#pageButton {{
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
        }}
        QPushButton#pageButton:hover {{
            border-color: {COLOR_PRIMARY};
            color: {COLOR_PRIMARY_DARK};
        }}
        QPushButton#pageButtonActive {{
            color: white;
            border: none;
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
        }}
        QFrame#detailHero {{
            border: 1px solid #BFEDEA;
            border-radius: 13px;
            background: #EFFCFA;
        }}
        QLabel#detailTicket {{
            color: white;
            border-radius: 10px;
            font: 900 13px 'Segoe UI';
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #20D9BA, stop:1 #0DAA9A);
        }}
        QLabel#detailCode {{
            color: {COLOR_TEXT};
            font: 900 18px 'Segoe UI';
        }}
        QLabel#detailStatus {{
            color: #118A45;
            background: #DFF8E9;
            border-radius: 10px;
            padding: 3px 9px;
            font: 800 11px 'Segoe UI';
        }}
        QLabel#detailDesc {{
            color: {COLOR_TEXT};
            font: 12px 'Segoe UI';
        }}
        QPushButton#neutralAction, QPushButton#dangerAction {{
            background: white;
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            font: 700 15px 'Segoe UI';
            padding: 6px;
        }}
        QPushButton#neutralAction {{
            color: {COLOR_PRIMARY_DARK};
        }}
        QPushButton#dangerAction {{
            color: {COLOR_DANGER};
        }}
        QPushButton#neutralAction:hover {{
            background: {COLOR_PRIMARY_SOFT};
            border-color: {COLOR_PRIMARY};
        }}
        QPushButton#dangerAction:hover {{
            background: #FFF0F0;
            border-color: #F4B6BA;
        }}
        QLabel#sectionTitle {{
            color: {COLOR_TEXT};
            font: 900 14px 'Segoe UI';
        }}
        QLabel#detailKey {{
            color: {COLOR_MUTED};
            font: 12px 'Segoe UI';
        }}
        QLabel#detailValue {{
            color: #25364A;
            font: 700 12px 'Segoe UI';
        }}
        QLabel#legendText {{
            color: {COLOR_MUTED};
            font: 12px 'Segoe UI';
        }}
        QLabel#legendNumber {{
            color: {COLOR_TEXT};
            font: 900 12px 'Segoe UI';
        }}
        QLabel#revenueText {{
            color: {COLOR_PRIMARY_DARK};
            font: 900 12px 'Segoe UI';
        }}
        QScrollBar:vertical {{
            background: #EEF6F5;
            width: 9px;
            border-radius: 4px;
            margin: 2px;
        }}
        QScrollBar::handle:vertical {{
            background: #9FCCC6;
            min-height: 34px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {COLOR_PRIMARY};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0;
            border: none;
        }}
        QScrollBar:horizontal {{
            height: 0;
        }}
    """
