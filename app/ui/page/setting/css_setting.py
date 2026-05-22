"""
CSS stylesheet module cho trang Setting (Cài đặt).
"""

def get_setting_stylesheet(colors: dict) -> str:
    COLOR_BG = colors.get("COLOR_BG", "#F6FAF9")
    COLOR_CARD = colors.get("COLOR_CARD", "#FFFFFF")
    COLOR_TEXT = colors.get("COLOR_TEXT", "#102033")
    COLOR_MUTED = colors.get("COLOR_MUTED", "#637083")
    COLOR_BORDER = colors.get("COLOR_BORDER", "#DCEAE7")
    COLOR_PRIMARY = colors.get("COLOR_PRIMARY", "#12B89F")
    COLOR_PRIMARY_DARK = colors.get("COLOR_PRIMARY_DARK", "#0A8F83")
    COLOR_PRIMARY_SOFT = colors.get("COLOR_PRIMARY_SOFT", "#E4F8F5")
    COLOR_DANGER = colors.get("COLOR_DANGER", "#E5484D")

    return f"""
        QLabel {{
            background: transparent;
        }}
        QFrame#SettingPage, QWidget#pageContent {{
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
        QLabel#versionBadge {{
            color: {COLOR_PRIMARY_DARK};
            background: {COLOR_PRIMARY_SOFT};
            border: 1px solid #BFEDEA;
            border-radius: 16px;
            padding: 7px 14px;
            font: 800 12px 'Segoe UI';
        }}
        QFrame#sectionCard, QFrame#bottomBar {{
            background: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 16px;
        }}
        QFrame#innerCard {{
            background: #FCFEFE;
            border: 1px solid {COLOR_BORDER};
            border-radius: 14px;
        }}
        QFrame#sectionDivider {{
            background-color: {COLOR_PRIMARY};
        }}
        QLabel#sectionTitle {{
            color: {COLOR_TEXT};
            font: 900 18px 'Segoe UI';
        }}
        QLabel#blockTitle {{
            color: {COLOR_TEXT};
            font: 900 15px 'Segoe UI';
        }}
        QLabel#blockSubtitle, QLabel#fieldLabel, QLabel#tierCaption, QLabel#themeSub, QLabel#autoSaveText {{
            color: {COLOR_MUTED};
            font: 12px 'Segoe UI';
        }}
        QLabel#avatar {{
            background: transparent;
            border: none;
            border-radius: 58px;
        }}
        QLineEdit#textInput {{
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            padding: 8px 12px;
            font: 13px 'Segoe UI';
        }}
        QLineEdit#textInput:focus {{
            border: 1px solid {COLOR_PRIMARY};
            background: #FDFFFE;
        }}
        QPushButton#primaryButton {{
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0 16px;
            font: 800 13px 'Segoe UI';
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {COLOR_PRIMARY}, stop:1 {COLOR_PRIMARY_DARK});
        }}
        QPushButton#primaryButton:hover {{
            background-color: {COLOR_PRIMARY_DARK};
        }}
        QPushButton#outlineButton, QPushButton#dangerOutlineButton {{
            background: white;
            border-radius: 10px;
            padding: 0 15px;
            font: 800 13px 'Segoe UI';
        }}
        QPushButton#outlineButton {{
            color: {COLOR_PRIMARY_DARK};
            border: 1px solid {COLOR_BORDER};
        }}
        QPushButton#outlineButton:hover {{
            border-color: {COLOR_PRIMARY};
            background: {COLOR_PRIMARY_SOFT};
        }}
        QPushButton#dangerOutlineButton {{
            color: {COLOR_DANGER};
            border: 1px solid #F4C7CA;
        }}
        QPushButton#dangerOutlineButton:hover {{
            background: #FFF0F0;
        }}
        QLabel#previewBox {{
            color: {COLOR_PRIMARY_DARK};
            background: {COLOR_PRIMARY_SOFT};
            border: 1px solid #A8E4DD;
            border-radius: 12px;
            padding: 13px 14px;
            font: 900 14px 'Segoe UI';
        }}
        QLabel#tierValue {{
            color: {COLOR_TEXT};
            font: 900 18px 'Segoe UI';
        }}
        QLabel#tierBonus {{
            color: {COLOR_PRIMARY_DARK};
            font: 800 12px 'Segoe UI';
        }}
        QFrame#themeCard, QFrame#themeCardActive {{
            border-radius: 14px;
        }}
        QFrame#themeCard {{
            background: white;
            border: 1px solid {COLOR_BORDER};
        }}
        QFrame#themeCard:hover {{
            border: 1px solid {COLOR_PRIMARY};
            background: #FDFFFE;
        }}
        QFrame#themeCardActive {{
            background: {COLOR_PRIMARY_SOFT};
            border: 2px solid {COLOR_PRIMARY};
        }}
        QLabel#themeIcon {{
            color: {COLOR_PRIMARY_DARK};
            background: white;
            border-radius: 18px;
            font: 900 18px 'Segoe UI';
        }}
        QLabel#checkIcon {{
            color: white;
            background: {COLOR_PRIMARY};
            border-radius: 12px;
            font: 900 13px 'Segoe UI';
        }}
        QLabel#themeTitle {{
            color: {COLOR_TEXT};
            font: 900 15px 'Segoe UI';
        }}
        QFrame#lightPreview {{
            background: white;
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
        }}
        QFrame#darkPreview {{
            background: #1F2937;
            border: 1px solid #334155;
            border-radius: 10px;
        }}
        QFrame#previewLine {{
            background: {COLOR_PRIMARY};
            border-radius: 4px;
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

def get_gender_combo_stylesheet(colors: dict) -> str:
    COLOR_TEXT = colors.get("COLOR_TEXT", "#102033")
    COLOR_BORDER = colors.get("COLOR_BORDER", "#DCEAE7")
    COLOR_PRIMARY = colors.get("COLOR_PRIMARY", "#12B89F")
    COLOR_PRIMARY_SOFT = colors.get("COLOR_PRIMARY_SOFT", "#E4F8F5")
    
    return f"""
        QComboBox#genderCombo {{
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            padding: 8px 30px 8px 12px;
            font: 13px 'Segoe UI';
        }}
        QComboBox#genderCombo:focus {{
            border: 1px solid {COLOR_PRIMARY};
        }}
        QComboBox#genderCombo::drop-down {{
            border: none;
            width: 30px;
            subcontrol-origin: padding;
            subcontrol-position: top right;
        }}
        QComboBox#genderCombo::down-arrow {{
            image: url(app/image/img_app/dropdown.png);
            width: 12px;
            height: 12px;
        }}
        QComboBox#genderCombo QAbstractItemView {{
            background: white;
            color: {COLOR_TEXT};
            border: 1px solid {COLOR_BORDER};
            selection-background-color: {COLOR_PRIMARY_SOFT};
            selection-color: {COLOR_TEXT};
            outline: none;
        }}
    """
