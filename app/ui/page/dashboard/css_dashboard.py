# css_dashboard.py
"""Dashboard stylesheet module.

This module provides a single function `get_dashboard_stylesheet` that returns the QSS string
used by the Dashboard page. The function receives a dictionary of color values so the
style can be generated dynamically, mirroring the previous `_stylesheet` method.
"""

from typing import Dict


def get_dashboard_stylesheet(colors: Dict[str, str]) -> str:
    """Return the QSS stylesheet for the Dashboard.

    Args:
        colors: Mapping of color variable names to their hex values. Expected keys:
            COLOR_BG, COLOR_CARD, COLOR_TEXT, COLOR_MUTED, COLOR_BORDER,
            COLOR_LINE, COLOR_PRIMARY, COLOR_PRIMARY_DARK, COLOR_PRIMARY_SOFT,
            COLOR_BLUE, COLOR_PURPLE, COLOR_ORANGE.
    """
    # Provide defaults in case a key is missing
    COLOR_BG = colors.get("COLOR_BG", "#F5F7FB")
    COLOR_CARD = colors.get("COLOR_CARD", "#FFFFFF")
    COLOR_TEXT = colors.get("COLOR_TEXT", "#102033")
    COLOR_MUTED = colors.get("COLOR_MUTED", "#637083")
    COLOR_BORDER = colors.get("COLOR_BORDER", "#DCEAE7")
    COLOR_LINE = colors.get("COLOR_LINE", "#EDF3F2")
    COLOR_PRIMARY = colors.get("COLOR_PRIMARY", "#14B8A6")
    COLOR_PRIMARY_DARK = colors.get("COLOR_PRIMARY_DARK", "#0A8F83")
    COLOR_PRIMARY_SOFT = colors.get("COLOR_PRIMARY_SOFT", "#E4F8F5")
    COLOR_BLUE = colors.get("COLOR_BLUE", "#3B82F6")
    COLOR_PURPLE = colors.get("COLOR_PURPLE", "#8B5CF6")
    COLOR_ORANGE = colors.get("COLOR_ORANGE", "#F59E0B")

    return f"""
        QLabel {{
            background: transparent;
        }}
        QFrame#BusinessReportPage, QWidget#pageContent {{
            background: {COLOR_BG};
            font-family: 'Segoe UI';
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
        QLabel#pageSubtitle {{
            color: {COLOR_MUTED};
            font: 13px 'Segoe UI';
        }}
        QComboBox#periodCombo {{
            min-width: 132px;
            min-height: 38px;
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            padding: 7px 12px;
            font: 800 13px 'Segoe UI';
        }}
        QComboBox#periodCombo:hover {{
            border-color: {COLOR_PRIMARY};
        }}
        QComboBox::drop-down {{
            border: none;
            width: 24px;
        }}
        QPushButton#primaryButton, QPushButton#outlineButton, QPushButton#tabButton, QPushButton#tabButtonActive {{
            border-radius: 10px;
            padding: 0 15px;
            font: 800 13px 'Segoe UI';
        }}
        QPushButton#primaryButton {{
            color: white;
            border: none;
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
        }}
        QPushButton#primaryButton:hover {{
            background: {COLOR_PRIMARY_DARK};
        }}
        QPushButton#outlineButton, QPushButton#tabButton {{
            color: {COLOR_PRIMARY_DARK};
            background: white;
            border: 1px solid {COLOR_BORDER};
        }}
        QPushButton#outlineButton:hover, QPushButton#tabButton:hover {{
            background: {COLOR_PRIMARY_SOFT};
            border-color: {COLOR_PRIMARY};
        }}
        QPushButton#tabButtonActive {{
            color: white;
            border: none;
            background: {COLOR_PRIMARY};
        }}
        QFrame#metricCard, QFrame#sectionCard {{
            background: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 16px;
        }}
        QFrame#metricCard:hover, QFrame#sectionCard:hover {{
            border-color: #BFEDEA;
            background: #FDFFFE;
        }}
        QLabel#metricTitle {{
            color: {COLOR_MUTED};
            font: 13px 'Segoe UI';
        }}
        QLabel#metricValue {{
            color: {COLOR_TEXT};
            font: 900 23px 'Segoe UI';
        }}
        QLabel#metricDelta {{
            color: #12845D;
            font: 800 12px 'Segoe UI';
        }}
        QLabel#sectionIcon {{
            color: white;
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
            border-radius: 11px;
            font: 900 18px 'Segoe UI';
        }}
        QLabel#sectionTitle {{
            color: {COLOR_TEXT};
            font: 900 18px 'Segoe UI';
        }}
        QTableWidget#ordersTable {{
            background-color: transparent;
            border: none;
            gridline-color: transparent;
            font-family: 'Segoe UI';
            font-size: 14px;
            color: {COLOR_TEXT};
            outline: none;
        }}
        QTableWidget#ordersTable::item {{
            padding: 10px 8px;
            border-bottom: 1px solid {COLOR_BORDER};
        }}
        QTableWidget#ordersTable::item:selected {{
            background-color: {COLOR_PRIMARY_SOFT};
            color: {COLOR_TEXT};
            border: none;
        }}
        QTableWidget#ordersTable::item:focus {{
            outline: none;
        }}
        QHeaderView {{
            background-color: {COLOR_BG};
            border: none;
        }}
        QHeaderView::section {{
            background-color: {COLOR_BG};
            color: {COLOR_TEXT};
            font-weight: bold;
            font-size: 13px;
            font-family: 'Segoe UI';
            border: none;
            border-bottom: 2px solid {COLOR_BORDER};
            border-right: none;
            padding: 6px;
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
            background: {COLOR_PRIMARY};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QFrame#productItem, QFrame#paymentRow {{
            background: white;
            border: 1px solid {COLOR_LINE};
            border-radius: 13px;
        }}
        QFrame#productItem:hover, QFrame#paymentRow:hover {{
            border-color: {COLOR_PRIMARY};
            background: #FDFFFE;
        }}
        QLabel#rankLabel, QLabel#rankGold {{
            border-radius: 17px;
            font: 900 13px 'Segoe UI';
        }}
        QLabel#rankLabel {{
            color: {COLOR_PRIMARY_DARK};
            background: {COLOR_PRIMARY_SOFT};
        }}
        QLabel#rankGold {{
            color: #B7791F;
            background: #FFF3C4;
        }}
        QLabel#productName, QLabel#paymentName {{
            color: {COLOR_TEXT};
            font: 900 13px 'Segoe UI';
        }}
        QLabel#productAuthor, QLabel#paymentMeta {{
            color: {COLOR_MUTED};
            font: 12px 'Segoe UI';
        }}
        QLabel#soldText, QLabel#paymentPercent {{
            color: {COLOR_TEXT};
            font: 900 13px 'Segoe UI';
        }}
        QLabel#revenueText, QLabel#paymentAmount {{
            color: {COLOR_PRIMARY_DARK};
            font: 900 13px 'Segoe UI';
        }}
        QFrame#progressBg {{
            background: #E8F1F0;
            border-radius: 4px;
            border: none;
        }}
        QFrame#progressFill {{
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 #35D0B7);
            border-radius: 4px;
            border: none;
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
    """
