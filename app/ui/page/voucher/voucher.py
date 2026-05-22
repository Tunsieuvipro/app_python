from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from app.database import get_all_vouchers
from .css_voucher import get_voucher_stylesheet
from .table_voucher import VoucherTable


class Voucher(QFrame):
    COLOR_BG = "#F6FAF9"
    COLOR_CARD = "#FFFFFF"
    COLOR_TEXT = "#102033"
    COLOR_MUTED = "#637083"
    COLOR_BORDER = "#DCEAE7"
    COLOR_LINE = "#EEF4F3"
    COLOR_PRIMARY = "#12B89F"
    COLOR_PRIMARY_DARK = "#0A8F83"
    COLOR_PRIMARY_SOFT = "#DFF8F4"
    COLOR_DANGER = "#E5484D"
    COLOR_WARNING = "#F59E0B"

    VOUCHERS = [
        {
            "code": "WELCOME20",
            "name": "Giảm 20% cho khách hàng mới",
            "note": "Áp dụng cho đơn hàng đầu tiên",
            "type": "Giảm %",
            "value": "20%",
            "limit": "Tối đa 50.000đ",
            "period": "01/05/2026\n31/05/2026",
            "status": "Đang hoạt động",
            "used": "328",
            "gradient": ("#12D6B5", "#0FAF9F"),
            "icon": "%",
        },
        {
            "code": "FREESHIP",
            "name": "Miễn phí vận chuyển",
            "note": "Áp dụng cho đơn từ 200k",
            "type": "Miễn phí ship",
            "value": "-",
            "limit": "Tối đa 30.000đ",
            "period": "01/05/2026\n31/05/2026",
            "status": "Đang hoạt động",
            "used": "456",
            "gradient": ("#F653A6", "#B968FF"),
            "icon": "↗",
        },
        {
            "code": "GIAM50K",
            "name": "Giảm 50k cho đơn từ 500k",
            "note": "Áp dụng cho tất cả sản phẩm",
            "type": "Giảm số tiền",
            "value": "50.000đ",
            "limit": "Đơn từ 500.000đ",
            "period": "10/04/2026\n20/05/2026",
            "status": "Đang hoạt động",
            "used": "254",
            "gradient": ("#FF9800", "#FFB020"),
            "icon": "₫",
        },
        {
            "code": "SUMMER10",
            "name": "Giảm 10% mùa hè",
            "note": "Sách kỹ năng, kinh doanh",
            "type": "Giảm %",
            "value": "10%",
            "limit": "Tối đa 30.000đ",
            "period": "01/04/2026\n30/04/2026",
            "status": "Sắp hết hạn",
            "used": "178",
            "gradient": ("#A855F7", "#7C3AED"),
            "icon": "%",
        },
        {
            "code": "BOOK100K",
            "name": "Giảm 100k cho đơn từ 1 triệu",
            "note": "Sách ngoại văn",
            "type": "Giảm số tiền",
            "value": "100.000đ",
            "limit": "Đơn từ 1.000.000đ",
            "period": "01/03/2026\n31/03/2026",
            "status": "Đã hết hạn",
            "used": "87",
            "gradient": ("#22C7D9", "#1D9BF0"),
            "icon": "₫",
        },
        {
            "code": "TEACHER15",
            "name": "Giảm 15% cho giáo viên",
            "note": "Xuất trình thẻ giáo viên",
            "type": "Giảm %",
            "value": "15%",
            "limit": "Tối đa 40.000đ",
            "period": "01/05/2026\n30/06/2026",
            "status": "Đang hoạt động",
            "used": "112",
            "gradient": ("#60A5FA", "#3B82F6"),
            "icon": "%",
        },
        {
            "code": "HAPPYDAY",
            "name": "Sinh nhật khách hàng",
            "note": "Áp dụng trong ngày sinh nhật",
            "type": "Giảm %",
            "value": "20%",
            "limit": "Tối đa 100.000đ",
            "period": "01/01/2026\n31/12/2026",
            "status": "Đang hoạt động",
            "used": "63",
            "gradient": ("#FF5F6D", "#FF7A85"),
            "icon": "%",
        },
        {
            "code": "COMBO30",
            "name": "Giảm 30k khi mua combo",
            "note": "Combo sách bất kỳ",
            "type": "Giảm số tiền",
            "value": "30.000đ",
            "limit": "Đơn từ 300.000đ",
            "period": "15/05/2026\n15/06/2026",
            "status": "Đang hoạt động",
            "used": "45",
            "gradient": ("#60A5FA", "#448AF7"),
            "icon": "₫",
        },
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("VoucherPage")
        self.setStyleSheet(get_voucher_stylesheet({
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

        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 20, 22, 18)
        layout.setSpacing(16)

        layout.addLayout(self._build_header())
        layout.addLayout(self._build_stats())
        layout.addLayout(self._build_body(), 1)

    def _build_header(self):
        header = QHBoxLayout()
        header.setSpacing(16)

        title_box = QVBoxLayout()
        title_box.setSpacing(4)
        title = QLabel("Mã khuyến mãi")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Tạo và quản lý các mã giảm giá, khuyến mãi cho cửa hàng")
        subtitle.setObjectName("pageSubtitle")
        title_box.addWidget(title)
        title_box.addWidget(subtitle)

        add_button = QPushButton("+  Tạo mã khuyến mãi")
        add_button.setObjectName("primaryButton")
        add_button.setCursor(Qt.PointingHandCursor)
        add_button.setFixedHeight(44)

        header.addLayout(title_box)
        header.addStretch()
        header.addWidget(add_button)
        return header

    def _build_stats(self):
        row = QHBoxLayout()
        row.setSpacing(14)
        stats = [
            ("◇", "Tổng mã khuyến mãi", "24", "Đang hoạt động 12", "#12B89F", "#DDF8F3"),
            ("▢", "Đã sử dụng", "1.248", "Lượt", "#F59E0B", "#FFF1D8"),
            ("◎", "Doanh thu từ KM", "28.650.000đ", "Tháng này", "#1D9BF0", "#E0F2FE"),
            ("▥", "Mã sắp hết hạn", "5", "Trong 7 ngày tới", "#A855F7", "#F3E8FF"),
        ]
        for item in stats:
            row.addWidget(self._stat_card(*item))
        return row

    def _stat_card(self, icon, title, value, subtitle, color, soft):
        card = QFrame()
        card.setObjectName("statCard")
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        card.setMinimumHeight(104)
        self._shadow(card, 18, 20)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(14)

        icon_label = QLabel(icon)
        icon_label.setObjectName("statIcon")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFixedSize(54, 54)
        icon_label.setStyleSheet(
            f"QLabel#statIcon {{ background: {soft}; color: {color}; border-radius: 27px; "
            f"font: 900 25px 'Segoe UI'; border: none; }}"
        )

        texts = QVBoxLayout()
        texts.setSpacing(2)
        title_label = QLabel(title)
        title_label.setObjectName("statTitle")
        value_label = QLabel(value)
        value_label.setObjectName("statValue")
        sub_label = QLabel(subtitle)
        sub_label.setObjectName("statSub")
        texts.addWidget(title_label)
        texts.addWidget(value_label)
        texts.addWidget(sub_label)

        layout.addWidget(icon_label)
        layout.addLayout(texts)
        layout.addStretch()
        return card

    def _build_body(self):
        body = QHBoxLayout()
        body.setSpacing(16)

        left = QVBoxLayout()
        left.setSpacing(0)
        list_card = QFrame()
        list_card.setObjectName("listCard")
        self._shadow(list_card, 22, 18)
        list_layout = QVBoxLayout(list_card)
        list_layout.setContentsMargins(14, 14, 14, 12)
        list_layout.setSpacing(12)
        list_layout.addLayout(self._build_filters())
        
        # Sử dụng component VoucherTable đã tách biệt
        self.table = VoucherTable(self.COLOR_TEXT)
        db_vouchers = get_all_vouchers()
        self.table.load_data(db_vouchers if db_vouchers else self.VOUCHERS)
        
        list_layout.addWidget(self.table, 1)
        list_layout.addLayout(self._build_pagination())
        left.addWidget(list_card, 1)

        body.addLayout(left, 1)
        body.addWidget(self._build_detail_panel())
        return body

    def _build_filters(self):
        filters = QHBoxLayout()
        filters.setSpacing(10)

        search = QLineEdit()
        search.setObjectName("searchInput")
        search.setPlaceholderText("Tìm kiếm mã, tên chương trình...")
        search.setMinimumHeight(42)

        status = QComboBox()
        status.setObjectName("filterCombo")
        status.addItems(["Trạng thái: Tất cả", "Đang hoạt động", "Sắp hết hạn", "Đã hết hạn"])

        discount = QComboBox()
        discount.setObjectName("filterCombo")
        discount.addItems(["Loại giảm: Tất cả", "Giảm %", "Giảm số tiền", "Miễn phí ship"])

        search_button = QPushButton("Tìm Kiếm")
        search_button.setObjectName("searchButton")
        search_button.setCursor(Qt.PointingHandCursor)
        search_button.setMinimumHeight(42)

        filters.addWidget(search, 1)
        filters.addWidget(status)
        filters.addWidget(discount)
        filters.addWidget(search_button)
        return filters

    def _build_pagination(self):
        footer = QHBoxLayout()
        footer.setContentsMargins(0, 8, 0, 0)
        footer.addStretch()
        return footer

    def _build_detail_panel(self):
        panel = QFrame()
        panel.setObjectName("detailPanel")
        panel.setFixedWidth(340)
        self._shadow(panel, 22, 18)

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(14)

        hero = QFrame()
        hero.setObjectName("detailHero")
        hero_layout = QHBoxLayout(hero)
        hero_layout.setContentsMargins(16, 16, 16, 16)

        ticket = QLabel("WELCOME20")
        ticket.setObjectName("detailTicket")
        ticket.setAlignment(Qt.AlignCenter)
        ticket.setFixedSize(106, 54)

        title_box = QVBoxLayout()
        title_box.setSpacing(6)
        title = QLabel("WELCOME20")
        title.setObjectName("detailCode")
        status = QLabel("Đang hoạt động")
        status.setObjectName("detailStatus")
        desc = QLabel("Giảm 20% cho khách hàng mới")
        desc.setObjectName("detailDesc")
        title_box.addWidget(title)
        title_box.addWidget(status)
        title_box.addWidget(desc)

        hero_layout.addWidget(ticket)
        hero_layout.addLayout(title_box, 1)
        layout.addWidget(hero)

        # Actions Row
        actions = QHBoxLayout()
        actions.setSpacing(8)

        edit_btn = QPushButton("✎ Chỉnh sửa")
        edit_btn.setObjectName("neutralAction")
        edit_btn.setCursor(Qt.PointingHandCursor)
        edit_btn.setMinimumHeight(40)

        delete_btn = QPushButton("⌫ Xóa")
        delete_btn.setObjectName("dangerAction")
        delete_btn.setCursor(Qt.PointingHandCursor)
        delete_btn.setMinimumHeight(40)

        actions.addWidget(edit_btn, 1)
        actions.addWidget(delete_btn, 1)
        layout.addLayout(actions)

        detail_card = QFrame()
        detail_card.setObjectName("innerPanel")
        detail_layout = QVBoxLayout(detail_card)
        detail_layout.setContentsMargins(14, 14, 14, 14)
        detail_layout.setSpacing(11)

        section_title = QLabel("Thông tin chi tiết")
        section_title.setObjectName("sectionTitle")
        detail_layout.addWidget(section_title)

        details = [
            ("Loại giảm", "Giảm theo phần trăm"),
            ("Giá trị giảm", "20% (Tối đa 50.000đ)"),
            ("Điều kiện áp dụng", "Áp dụng cho đơn hàng đầu tiên"),
            ("Đơn tối thiểu", "200.000đ"),
            ("Danh mục áp dụng", "Tất cả danh mục"),
            ("Đối tượng áp dụng", "Tất cả khách hàng"),
            ("Số lượng mã", "Không giới hạn"),
            ("Thời gian áp dụng", "01/05/2026 - 31/05/2026"),
            ("Thời gian tạo", "25/04/2026 10:30"),
            ("Ghi chú", "-"),
        ]
        for label, value in details:
            detail_layout.addLayout(self._detail_row(label, value))
        layout.addWidget(detail_card)
        layout.addStretch()

        return panel

    def _detail_row(self, label, value):
        row = QHBoxLayout()
        key = QLabel(label)
        key.setObjectName("detailKey")
        val = QLabel(value)
        val.setObjectName("detailValue")
        val.setWordWrap(True)
        val.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        row.addWidget(key, 1)
        row.addWidget(val, 1)
        return row

    def _shadow(self, widget, blur=20, alpha=24):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(blur)
        effect.setOffset(0, 6)
        effect.setColor(QColor(20, 115, 105, alpha))
        widget.setGraphicsEffect(effect)


VoucherPage = Voucher
