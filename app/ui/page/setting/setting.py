from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from .css_setting import get_setting_stylesheet, get_gender_combo_stylesheet
from .table_setting import MembershipCardWidget


class Setting(QFrame):
    COLOR_BG = "#F6FAF9"
    COLOR_CARD = "#FFFFFF"
    COLOR_TEXT = "#102033"
    COLOR_MUTED = "#637083"
    COLOR_BORDER = "#DCEAE7"
    COLOR_LINE = "#EEF4F3"
    COLOR_PRIMARY = "#12B89F"
    COLOR_PRIMARY_DARK = "#0A8F83"
    COLOR_PRIMARY_SOFT = "#E4F8F5"
    COLOR_DANGER = "#E5484D"

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("SettingPage")
        self.setStyleSheet(get_setting_stylesheet({
            "COLOR_BG": self.COLOR_BG,
            "COLOR_CARD": self.COLOR_CARD,
            "COLOR_TEXT": self.COLOR_TEXT,
            "COLOR_MUTED": self.COLOR_MUTED,
            "COLOR_BORDER": self.COLOR_BORDER,
            "COLOR_LINE": self.COLOR_LINE,
            "COLOR_PRIMARY": self.COLOR_PRIMARY,
            "COLOR_PRIMARY_DARK": self.COLOR_PRIMARY_DARK,
            "COLOR_PRIMARY_SOFT": self.COLOR_PRIMARY_SOFT,
            "COLOR_DANGER": self.COLOR_DANGER
        }))

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        scroll = QScrollArea()
        scroll.setObjectName("pageScroll")
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        content = QWidget()
        content.setObjectName("pageContent")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(24, 22, 24, 20)
        layout.setSpacing(16)

        layout.addLayout(self._build_header())
        layout.addWidget(self._build_profile_section())
        layout.addWidget(self._build_sales_section())
        layout.addWidget(self._build_theme_section())
        layout.addStretch()

        scroll.setWidget(content)
        root.addWidget(scroll)

    def _build_header(self):
        header = QHBoxLayout()
        header.setSpacing(14)

        texts = QVBoxLayout()
        texts.setSpacing(4)
        title = QLabel("Cài đặt")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Tùy chỉnh thông tin cá nhân và cấu hình ứng dụng")
        subtitle.setObjectName("pageSubtitle")
        texts.addWidget(title)
        texts.addWidget(subtitle)

        header.addLayout(texts)
        return header

    def _build_profile_section(self):
        card, layout = self._section_card("Hồ sơ người dùng")

        body = QHBoxLayout()
        body.setSpacing(24)

        avatar_box = QVBoxLayout()
        avatar_box.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        
        self.avatar = QLabel()
        self.avatar.setObjectName("avatar")
        self.avatar.setAlignment(Qt.AlignCenter)
        self.avatar.setFixedSize(116, 116)
        self.avatar.setScaledContents(True)
        self.avatar.setPixmap(QPixmap("app/image/img_app/user_man.png"))
        
        avatar_box.addWidget(self.avatar, 0, Qt.AlignHCenter)
        avatar_box.addStretch()

        form = QGridLayout()
        form.setHorizontalSpacing(14)
        form.setVerticalSpacing(12)
        
        # Họ và tên
        form.addLayout(self._field("Họ và tên", "Nguyễn Văn A"), 0, 0)
        
        # Giới tính
        gender_field = QVBoxLayout()
        gender_field.setSpacing(6)
        gender_label = QLabel("Giới tính")
        gender_label.setObjectName("fieldLabel")
        self.gender_combo = QComboBox()
        self.gender_combo.setObjectName("genderCombo")
        self.gender_combo.setMinimumHeight(42)
        self.gender_combo.addItems(["Nam", "Nữ"])
        self.gender_combo.setCursor(Qt.PointingHandCursor)
        self.gender_combo.setStyleSheet(get_gender_combo_stylesheet({
            "COLOR_TEXT": self.COLOR_TEXT,
            "COLOR_BORDER": self.COLOR_BORDER,
            "COLOR_PRIMARY": self.COLOR_PRIMARY,
            "COLOR_PRIMARY_SOFT": self.COLOR_PRIMARY_SOFT
        }))
        self.gender_combo.currentTextChanged.connect(self._on_gender_changed)
        gender_field.addWidget(gender_label)
        gender_field.addWidget(self.gender_combo)
        form.addLayout(gender_field, 0, 1)

        # Số điện thoại
        form.addLayout(self._field("Số điện thoại", "0901 234 567"), 1, 0)
        
        # Vai trò
        form.addLayout(self._field("Vai trò", "Quản trị viên"), 1, 1)

        right = QVBoxLayout()
        right.addLayout(form)
        actions = QHBoxLayout()
        actions.setSpacing(10)
        change_password = QPushButton("Đổi mật khẩu")
        change_password.setObjectName("primaryButton")
        logout = QPushButton("Đăng xuất")
        logout.setObjectName("dangerOutlineButton")
        for button in (change_password, logout):
            button.setCursor(Qt.PointingHandCursor)
            button.setMinimumHeight(40)
        actions.addWidget(change_password)
        actions.addWidget(logout)
        actions.addStretch()
        right.addSpacing(6)
        right.addLayout(actions)

        body.addLayout(avatar_box)
        body.addLayout(right, 1)
        layout.addLayout(body)
        return card

    def _on_gender_changed(self, gender):
        if gender == "Nam":
            self.avatar.setPixmap(QPixmap("app/image/img_app/user_man.png"))
        else:
            self.avatar.setPixmap(QPixmap("app/image/img_app/user_woman.png"))

    def _build_sales_section(self):
        card, layout = self._section_card("Cài đặt bán hàng")

        points = QFrame()
        points.setObjectName("innerCard")
        points_layout = QVBoxLayout(points)
        points_layout.setContentsMargins(16, 16, 16, 16)
        points_layout.setSpacing(12)

        points_header = QHBoxLayout()
        points_header.addWidget(self._block_title("Quy đổi điểm tích lũy", "Thiết lập số điểm khách hàng nhận được sau mỗi đơn hàng"), 1)
        
        points_btn_layout = QHBoxLayout()
        points_btn_layout.setSpacing(8)
        points_edit_btn = QPushButton("Chỉnh sửa")
        points_edit_btn.setObjectName("outlineButton")
        points_edit_btn.setCursor(Qt.PointingHandCursor)
        points_edit_btn.setMinimumHeight(36)
        points_save_btn = QPushButton("Lưu")
        points_save_btn.setObjectName("primaryButton")
        points_save_btn.setCursor(Qt.PointingHandCursor)
        points_save_btn.setMinimumHeight(36)
        points_btn_layout.addWidget(points_edit_btn)
        points_btn_layout.addWidget(points_save_btn)
        points_header.addLayout(points_btn_layout)
        points_layout.addLayout(points_header)

        point_form = QGridLayout()
        point_form.setHorizontalSpacing(14)
        point_form.addLayout(self._field("Số tiền quy đổi", "10.000đ"), 0, 0)
        point_form.addLayout(self._field("Điểm nhận được", "1 điểm"), 0, 1)
        points_layout.addLayout(point_form)
        layout.addWidget(points)

        member = QFrame()
        member.setObjectName("innerCard")
        member_layout = QVBoxLayout(member)
        member_layout.setContentsMargins(16, 16, 16, 16)
        member_layout.setSpacing(13)

        member_header = QHBoxLayout()
        member_header.addWidget(self._block_title("Điều kiện nâng hạng thành viên", "Cấu hình hạng thành viên theo tổng chi tiêu và điểm thưởng"), 1)
        
        member_btn_layout = QHBoxLayout()
        member_btn_layout.setSpacing(8)
        member_edit_btn = QPushButton("Chỉnh sửa")
        member_edit_btn.setObjectName("outlineButton")
        member_edit_btn.setCursor(Qt.PointingHandCursor)
        member_edit_btn.setMinimumHeight(36)
        member_save_btn = QPushButton("Lưu")
        member_save_btn.setObjectName("primaryButton")
        member_save_btn.setCursor(Qt.PointingHandCursor)
        member_save_btn.setMinimumHeight(36)
        member_btn_layout.addWidget(member_edit_btn)
        member_btn_layout.addWidget(member_save_btn)
        member_header.addLayout(member_btn_layout)
        member_layout.addLayout(member_header)

        tiers = QHBoxLayout()
        tiers.setSpacing(12)
        # Sử dụng component MembershipCardWidget được tách ra
        tiers.addWidget(MembershipCardWidget("♕", "Bronze", "0đ - 2 triệu", "+0% điểm thưởng", "#A86D3D", "#FFF0E3"))
        tiers.addWidget(MembershipCardWidget("♕", "Silver", "2 triệu - 5 triệu", "+5% điểm thưởng", "#7B8794", "#F1F5F9"))
        tiers.addWidget(MembershipCardWidget("♕", "Gold", "Trên 5 triệu", "+12% điểm thưởng", "#C58A05", "#FFF6D9", True))
        member_layout.addLayout(tiers)
        layout.addWidget(member)

        return card

    def _build_theme_section(self):
        card, layout = self._section_card("Giao diện ứng dụng")

        theme_header = QHBoxLayout()
        theme_header.addWidget(self._block_title("Chế độ giao diện", "Chọn giao diện phù hợp với môi trường làm việc"), 1)

        theme_btn_layout = QHBoxLayout()
        theme_btn_layout.setSpacing(8)
        
        light_btn = QPushButton("Light Mode")
        light_btn.setObjectName("primaryButton")
        light_btn.setCursor(Qt.PointingHandCursor)
        light_btn.setMinimumHeight(36)
        
        dark_btn = QPushButton("Dark Mode")
        dark_btn.setObjectName("outlineButton")
        dark_btn.setCursor(Qt.PointingHandCursor)
        dark_btn.setMinimumHeight(36)
        
        theme_btn_layout.addWidget(light_btn)
        theme_btn_layout.addWidget(dark_btn)
        theme_header.addLayout(theme_btn_layout)
        layout.addLayout(theme_header)

        return card

    def _section_card(self, title):
        card = QFrame()
        card.setObjectName("sectionCard")
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self._shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(14)

        header_area = QVBoxLayout()
        header_area.setSpacing(1)
        header_area.setContentsMargins(0, 0, 0, 0)

        header = QHBoxLayout()
        header.setContentsMargins(0, 0, 0, 0)
        title_label = QLabel(title)
        title_label.setObjectName("sectionTitle")
        header.addWidget(title_label)
        header.addStretch()
        header_area.addLayout(header)

        divider = QFrame()
        divider.setObjectName("sectionDivider")
        divider.setFixedHeight(2)
        header_area.addWidget(divider)

        layout.addLayout(header_area)
        layout.addSpacing(4)

        return card, layout

    def _field(self, label, value):
        field = QVBoxLayout()
        field.setSpacing(6)
        label_widget = QLabel(label)
        label_widget.setObjectName("fieldLabel")
        input_widget = QLineEdit(value)
        input_widget.setObjectName("textInput")
        input_widget.setMinimumHeight(42)
        field.addWidget(label_widget)
        field.addWidget(input_widget)
        return field

    def _block_title(self, title, subtitle):
        wrap = QWidget()
        wrap.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(wrap)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(3)
        title_label = QLabel(title)
        title_label.setObjectName("blockTitle")
        sub_label = QLabel(subtitle)
        sub_label.setObjectName("blockSubtitle")
        layout.addWidget(title_label)
        layout.addWidget(sub_label)
        return wrap

    def _shadow(self, widget, blur=20, alpha=22):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(blur)
        effect.setOffset(0, 6)
        effect.setColor(QColor(20, 115, 105, alpha))
        widget.setGraphicsEffect(effect)


Settings = Setting
SettingPage = Setting
