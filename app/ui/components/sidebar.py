from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton, QWidget, QHBoxLayout, QMenu
from PySide6.QtGui import QAction, QIcon
from PySide6.QtCore import Qt, Signal


class Sidebar(QFrame):
    """
    Thanh điều hướng bên trái (Sidebar).
    Chứa logo, danh sách menu và thông tin tài khoản người dùng ở dưới cùng.
    """
    navigate = Signal(str)

    MENU_ITEMS = [
        ("📦", "Sản phẩm",      "products"),
        # ("📂", "Danh mục",      "categories"),
        # ("📥", "Nhập hàng",     "import_goods"),
        ("🛒", "Bán hàng",      "sales"),
        ("📋", "Đơn hàng",      "orders"),
        ("👥", "Khách hàng",    "customers"),
        # ("🏪", "Nhà cung cấp",  "suppliers"),
        ("📊", "Báo cáo",       "reports"),
        ("🎁", "Khuyến mãi",    "promotions"),
        ("⚙️", "Cài đặt",       "settings"),
    ]
    
    COLOR_BG = "#FFFFFF"
    COLOR_PRIMARY = "#1ABC9C"
    COLOR_TEXT = "#636E72"
    COLOR_ACTIVE_BG = "#E8F8F5"

    def __init__(self, parent=None, user_name="Nguyễn Văn A", user_role="Quản trị viên"):
        super().__init__(parent)
        self.user_name = user_name
        self.user_role = user_role
        
        self.setFixedWidth(210)
        self.setStyleSheet(f"""
            Sidebar {{
                background-color: {self.COLOR_BG};
                border-right: 3px solid {self.COLOR_PRIMARY};
            }}
        """)
        
        self.active_page = None
        self.buttons = {}
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)
        
        self._build_logo()
        self._build_separator()
        
        self.menu_container = QWidget()
        self.menu_layout = QVBoxLayout(self.menu_container)
        self.menu_layout.setContentsMargins(10, 10, 10, 10)
        self.menu_layout.setSpacing(6)
        self.layout.addWidget(self.menu_container)
        
        self._build_menu()
        self.set_active("reports")
        
        self.layout.addStretch()
        self._build_user_section()

    # ──────────────────────────────────────────────
    # BUILD UI
    # ──────────────────────────────────────────────

    def _build_logo(self):
        logo_frame = QWidget()
        logo_layout = QHBoxLayout(logo_frame)
        logo_layout.setContentsMargins(14, 18, 14, 8)
        
        icon_lbl = QLabel("S")
        icon_lbl.setFixedSize(42, 42)
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_lbl.setStyleSheet(f"background-color: {self.COLOR_PRIMARY}; color: white; border-radius: 12px; font: bold 14px 'Segoe UI';")
        
        text_layout = QVBoxLayout()
        text_layout.setSpacing(0)
        title = QLabel("SmartStore")
        title.setStyleSheet("font: bold 20px 'Segoe UI'; color: #2D3436;")
        sub = QLabel("Quản lý bán hàng")
        sub.setStyleSheet("font: bold 15px 'Segoe UI'; color: #8E8E8E;")
        text_layout.addWidget(title)
        text_layout.addWidget(sub)
        
        logo_layout.addWidget(icon_lbl)
        logo_layout.addLayout(text_layout)
        self.layout.addWidget(logo_frame)

    def _build_separator(self):
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("background-color: black;")
        line.setFixedHeight(3)
        wrapper = QWidget()
        l = QVBoxLayout(wrapper)
        l.setContentsMargins(14, 5, 14, 15)
        l.addWidget(line)
        self.layout.addWidget(wrapper)

    def _build_menu(self):
        for icon, label, page in self.MENU_ITEMS:
            btn = QPushButton(f"  {icon}   {label}")
            btn.setCursor(Qt.PointingHandCursor)
            btn.setFixedHeight(56)
            btn.setStyleSheet(self._get_btn_style(False))
            btn.clicked.connect(lambda checked, p=page: self._on_click(p))
            
            self.menu_layout.addWidget(btn)
            self.buttons[page] = btn

    def _get_btn_style(self, active: bool):
        if active:
            return f"""
                QPushButton {{
                    text-align: left;
                    padding-left: 15px;
                    background-color: {self.COLOR_PRIMARY};
                    color: white;
                    border: 2px solid {self.COLOR_PRIMARY};
                    border-radius: 8px;
                    font: 18px 'Segoe UI';
                }}
            """
        return f"""
            QPushButton {{
                text-align: left;
                padding-left: 15px;
                background-color: transparent;
                color: {self.COLOR_TEXT};
                border: 2px solid {self.COLOR_PRIMARY};
                border-radius: 8px;
                font: 18px 'Segoe UI';
            }}
            QPushButton:hover {{
                background-color: {self.COLOR_ACTIVE_BG};
            }}
        """

    # ──────────────────────────────────────────────
    # LOGIC
    # ──────────────────────────────────────────────
    def _on_click(self, page: str):
        self.set_active(page)
        self.navigate.emit(page)

    def set_active(self, page: str):
        """Đặt trạng thái active cho menu item."""
        if self.active_page and self.active_page in self.buttons:
            self.buttons[self.active_page].setStyleSheet(self._get_btn_style(False))
            
        if page in self.buttons:
            self.buttons[page].setStyleSheet(self._get_btn_style(True))
            self.active_page = page

    def _build_user_section(self):
        user_container = QWidget()
        user_layout = QVBoxLayout(user_container)
        user_layout.setContentsMargins(10, 10, 10, 20)
        
        self.user_panel = QFrame()
        self.user_panel.setFixedHeight(75)
        self.user_panel.setStyleSheet(f"""
            QFrame {{
                background-color: #CFE3FF;
                border: 2px solid {self.COLOR_PRIMARY};
                border-radius: 12px;
            }}
        """)
        
        btn_layout = QHBoxLayout(self.user_panel)
        btn_layout.setContentsMargins(8, 8, 8, 8)
        
        avatar = QLabel("NV")
        avatar.setFixedSize(46, 46)
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setStyleSheet(f"background-color: {self.COLOR_PRIMARY}; color: white; border-radius: 23px; font: bold 16px 'Segoe UI'; border: none;")
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(1)
        name_lbl = QLabel(self.user_name)
        name_lbl.setStyleSheet(f"font: bold 16px 'Segoe UI'; color: #2D3436; border: none; background: transparent;")
        role_lbl = QLabel(self.user_role)
        role_lbl.setStyleSheet(f"font: bold 13px 'Segoe UI'; color: #8E8E8E; border: none; background: transparent;")
        info_layout.addWidget(name_lbl)
        info_layout.addWidget(role_lbl)
        
        btn_layout.addWidget(avatar)
        btn_layout.addSpacing(8)
        btn_layout.addLayout(info_layout)
        btn_layout.addStretch()
        
        user_layout.addWidget(self.user_panel)
        self.layout.addWidget(user_container)
