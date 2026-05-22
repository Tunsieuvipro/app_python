"""
CSS stylesheet module cho trang Sales (Bán hàng).
"""

def get_sales_stylesheet(colors: dict) -> str:
    COLOR_BG = colors.get("COLOR_BG", "#F4F7F6")
    COLOR_CARD = colors.get("COLOR_CARD", "#FFFFFF")
    COLOR_PRIMARY = colors.get("COLOR_PRIMARY", "#12B89F")
    COLOR_PRIMARY_DARK = colors.get("COLOR_PRIMARY_DARK", "#0D9488")
    COLOR_PRIMARY_SOFT = colors.get("COLOR_PRIMARY_SOFT", "#E6FAF6")
    COLOR_TEXT = colors.get("COLOR_TEXT", "#172B2A")
    COLOR_MUTED = colors.get("COLOR_MUTED", "#6B7C7A")
    COLOR_BORDER = colors.get("COLOR_BORDER", "#DDE8E6")
    COLOR_DANGER = colors.get("COLOR_DANGER", "#E74C3C")

    return f"""
        Sales {{
            background-color: {COLOR_BG};
            font-family: 'Segoe UI';
        }}
        QFrame#cartPanel {{
            background-color: {COLOR_CARD};
            border: none;
            border-left: 1px solid {COLOR_BORDER};
        }}
        QFrame#contentArea {{
            background-color: {COLOR_BG};
        }}
        QLabel#headerIcon {{
            background-color: {COLOR_PRIMARY};
            color: white;
            border-radius: 12px;
            font: 800 18px 'Segoe UI';
        }}
        QLabel#pageTitle {{
            color: {COLOR_TEXT};
            font: 800 26px 'Segoe UI';
        }}
        QLabel#pageSubtitle, QLabel#smallMuted {{
            color: {COLOR_MUTED};
            font: 13px 'Segoe UI';
        }}
        QFrame#searchPanel,
        QFrame#plainBox, QFrame#totalBox {{
            background-color: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 14px;
        }}
        QLabel#cartItemName {{
            color: {COLOR_TEXT};
            font: 700 13px 'Segoe UI';
        }}
        QFrame#productCard {{
            background-color: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 16px;
        }}
        QFrame#productCard:hover {{
            border: 1px solid {COLOR_PRIMARY};
            background-color: #FDFFFE;
        }}
        QScrollArea#productScroll, QScrollArea#cartItemsScroll {{
            border: none;
            background-color: transparent;
        }}
        QScrollArea#productScroll QWidget, QScrollArea#cartItemsScroll QWidget {{
            background-color: transparent;
        }}
        QScrollBar:vertical {{
            background: #EEF5F4;
            width: 9px;
            border-radius: 4px;
            margin: 2px;
        }}
        QScrollBar::handle:vertical {{
            background: #A7C9C4;
            min-height: 36px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {COLOR_PRIMARY};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QLineEdit#searchInput, QTextEdit#noteInput, QLineEdit#discountInput, QComboBox#filterCombo {{
            background-color: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            padding: 8px 10px;
            font: 14px 'Segoe UI';
        }}
        QComboBox#filterCombo QAbstractItemView {{
            background-color: white;
            color: #172B2A;
            selection-background-color: {COLOR_PRIMARY};
            selection-color: white;
        }}
        QLineEdit#searchInput {{
            border: none;
            font: 15px 'Segoe UI';
        }}
        QLabel#searchIcon {{
            color: {COLOR_PRIMARY_DARK};
            font: 26px 'Segoe UI';
        }}
        QPushButton#primaryButton, QPushButton#addCartButton {{
            background-color: {COLOR_PRIMARY};
            color: white;
            border: none;
            border-radius: 10px;
            padding: 9px 14px;
            font: 700 14px 'Segoe UI';
        }}
        QScrollArea#productScroll QPushButton#addCartButton {{
            background-color: {COLOR_PRIMARY};
            color: white;
            border: none;
            border-radius: 10px;
            padding: 9px 14px;
            font: 700 14px 'Segoe UI';
        }}
        QScrollArea#productScroll QPushButton#addCartButton:hover {{
            background-color: {COLOR_PRIMARY_DARK};
        }}
        QPushButton#primaryButton:hover {{
            background-color: {COLOR_PRIMARY_DARK};
        }}
        QPushButton#outlineButton, QPushButton#secondaryButton {{
            background-color: white;
            color: {COLOR_PRIMARY_DARK};
            border: 1px solid {COLOR_PRIMARY};
            border-radius: 10px;
            padding: 8px 13px;
            font: 700 13px 'Segoe UI';
        }}
        QLabel#productName {{
            color: {COLOR_TEXT};
            font: 700 14px 'Segoe UI';
        }}
        QLabel#priceText {{
            color: {COLOR_PRIMARY_DARK};
            font: 800 15px 'Segoe UI';
        }}
        QLabel#stockPill {{
            color: {COLOR_PRIMARY_DARK};
            background-color: {COLOR_PRIMARY_SOFT};
            border-radius: 8px;
            padding: 4px 8px;
            font: 700 12px 'Segoe UI';
        }}
        QLabel#cartTitle {{
            color: {COLOR_TEXT};
            font: 800 22px 'Segoe UI';
        }}
        QPushButton#dangerLink, QPushButton#removeButton {{
            color: {COLOR_DANGER};
            background-color: transparent;
            border: none;
            font: 700 13px 'Segoe UI';
        }}
        QFrame#cartItem {{
            background-color: #FAFCFC;
            border: 1px solid {COLOR_BORDER};
            border-radius: 13px;
        }}
        QPushButton#qtyButton, QPushButton#qtyValue {{
            background-color: white;
            border: 1px solid {COLOR_BORDER};
            border-radius: 7px;
            color: {COLOR_TEXT};
            font: 700 13px 'Segoe UI';
        }}
        QPushButton#qtyButton:hover {{
            border-color: {COLOR_PRIMARY};
            color: {COLOR_PRIMARY_DARK};
        }}
        QLabel#lineTotal {{
            color: {COLOR_TEXT};
            font: 800 13px 'Segoe UI';
        }}
        QLabel#discountText, QLabel#discountLine {{
            color: {COLOR_DANGER};
            font: 700 13px 'Segoe UI';
        }}
        QLabel#sectionTitle, QLabel#totalLine {{
            color: {COLOR_TEXT};
            font: 700 14px 'Segoe UI';
        }}
        QLabel#grandTotal {{
            color: {COLOR_PRIMARY_DARK};
            font: 900 22px 'Segoe UI';
        }}
        QPushButton#paymentButton {{
            min-height: 36px;
            background-color: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            font: 700 13px 'Segoe UI';
        }}
        QPushButton#paymentButton:checked {{
            background-color: {COLOR_PRIMARY_SOFT};
            color: {COLOR_PRIMARY_DARK};
            border: 1px solid {COLOR_PRIMARY};
        }}
        QPushButton#checkoutButton {{
            color: white;
            border: none;
            border-radius: 14px;
            padding: 12px;
            font: 900 16px 'Segoe UI';
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
        }}
    """
