"""
Trang Đơn hàng (Order Management Page).
File này chỉ chứa bố cục và logic điều hướng.
CSS → css_order.py | Bảng → table_order.py
"""
from PySide6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QWidget, QScrollArea,
    QPushButton, QLineEdit, QGraphicsDropShadowEffect,
)
from PySide6.QtGui import QColor
from PySide6.QtCore import Qt, QDate

from app.ui.components.select_date import create_date_edit
from app.database import get_all_orders
from .table_order import OrderTable
from .css_order import (
    get_scrollbar_stylesheet,
    get_header_icon_stylesheet,
    get_outline_button_stylesheet,
    get_primary_button_stylesheet,
    get_kpi_card_stylesheet,
    get_kpi_icon_stylesheet,
    get_kpi_pct_stylesheet,
    get_filter_panel_stylesheet,
    get_search_widget_stylesheet,
    get_apply_button_stylesheet,
    get_refresh_button_stylesheet,
    get_table_panel_stylesheet,
)


class Order(QFrame):
    """Trang quản lý đơn hàng."""

    # ── Bảng màu ──────────────────────────────
    COLOR_BG           = "#F5F7FB"
    COLOR_CARD         = "#FFFFFF"
    COLOR_PRIMARY      = "#14B8A6"
    COLOR_PRIMARY_DARK = "#0D9488"
    COLOR_PRIMARY_SOFT = "#E6FAF6"
    COLOR_TEXT         = "#1F2937"
    COLOR_MUTED        = "#6B7280"
    COLOR_BORDER       = "#E5E7EB"
    COLOR_BLUE         = "#3B82F6"
    COLOR_GREEN        = "#22C55E"
    COLOR_ORANGE       = "#F59E0B"
    COLOR_RED          = "#EF4444"
    COLOR_PURPLE       = "#8B5CF6"

    # ── Dữ liệu KPI mẫu ───────────────────────
    KPIS_DATA = [
        ("Tổng đơn hàng",  "1,248",         "+12.5%", True,  "📋", COLOR_BLUE,   "#EFF6FF", "#BFDBFE"),
        ("Đơn hoàn thành", "1,120",         "+14.2%", True,  "✅", COLOR_GREEN,  "#F0FDF4", "#BBF7D0"),
        ("Đơn đang xử lý", "86",            "-5.3%",  False, "⏳", COLOR_ORANGE, "#FFFBEB", "#FDE68A"),
        ("Đơn hủy",        "42",            "-8.1%",  False, "❌", COLOR_RED,    "#FEF2F2", "#FEE2E2"),
        ("Tổng doanh thu", "365.750.000 đ", "+18.7%", True,  "💰", COLOR_PURPLE, "#FAF5FF", "#E9D5FF"),
    ]


    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("OrderPage")
        self.setStyleSheet(f"QFrame#OrderPage {{ background-color: {self.COLOR_BG}; border: none; }}")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        scroll_area = QScrollArea(self)
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setFrameShape(QFrame.NoFrame)
        scroll_area.setObjectName("pageScrollArea")
        scroll_area.setStyleSheet(get_scrollbar_stylesheet(self.COLOR_PRIMARY, self.COLOR_PRIMARY_DARK))

        scroll_content = QWidget()
        scroll_content.setObjectName("scrollContent")
        scroll_content.setStyleSheet(f"QWidget#scrollContent {{ background-color: {self.COLOR_BG}; }}")

        content_layout = QVBoxLayout(scroll_content)
        content_layout.setContentsMargins(24, 24, 24, 24)
        content_layout.setSpacing(20)

        self._build_header(content_layout)
        self._build_filter_panel(content_layout)
        self._build_order_table(content_layout)

        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)

    # ══════════════════════════════════════════════
    # SECTION 1 – HEADER
    # ══════════════════════════════════════════════
    def _build_header(self, layout):
        header = QHBoxLayout()
        header.setSpacing(16)

        # Icon + tiêu đề
        title_box = QHBoxLayout()
        title_box.setSpacing(12)

        icon = QLabel("📋")
        icon.setFixedSize(52, 52)
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet(get_header_icon_stylesheet(self.COLOR_PRIMARY_SOFT, self.COLOR_PRIMARY_DARK))

        texts = QVBoxLayout()
        texts.setSpacing(2)
        lbl_title = QLabel("Đơn hàng")
        lbl_title.setStyleSheet(f"font: bold 26px 'Segoe UI'; color: {self.COLOR_TEXT};")
        lbl_sub = QLabel("Quản lý và theo dõi tất cả đơn hàng trong cửa hàng")
        lbl_sub.setStyleSheet(f"font: 14px 'Segoe UI'; color: {self.COLOR_MUTED};")
        texts.addWidget(lbl_title)
        texts.addWidget(lbl_sub)

        title_box.addWidget(icon)
        title_box.addLayout(texts)

        # Các nút hành động
        btn_box = QHBoxLayout()
        btn_box.setSpacing(10)

        for label in ["💾 Xuất Excel", "📄 Xuất PDF"]:
            btn = QPushButton(label)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setFixedHeight(40)
            btn.setStyleSheet(get_outline_button_stylesheet(
                self.COLOR_CARD, self.COLOR_TEXT, self.COLOR_BORDER, self.COLOR_PRIMARY
            ))
            btn_box.addWidget(btn)

        add_btn = QPushButton("+ Tạo đơn hàng")
        add_btn.setCursor(Qt.PointingHandCursor)
        add_btn.setFixedHeight(40)
        add_btn.setStyleSheet(get_primary_button_stylesheet(self.COLOR_PRIMARY, self.COLOR_PRIMARY_DARK))
        add_btn.clicked.connect(self._on_create_order)
        btn_box.addWidget(add_btn)

        header.addLayout(title_box)
        header.addStretch()
        header.addLayout(btn_box)
        layout.addLayout(header)

    # ══════════════════════════════════════════════
    # SECTION 2 – KPI CARDS
    # ══════════════════════════════════════════════
    def _build_kpis(self, layout):
        kpi_layout = QHBoxLayout()
        kpi_layout.setSpacing(14)

        for title, value, pct, is_up, emoji, color, bg_color, border_color in self.KPIS_DATA:
            card = QFrame()
            card.setObjectName("kpiCard")
            card.setMinimumHeight(115)
            card.setStyleSheet(get_kpi_card_stylesheet(self.COLOR_CARD, self.COLOR_BORDER, color))
            self._apply_shadow(card)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(16, 16, 16, 16)
            card_layout.setSpacing(6)

            top_row = QHBoxLayout()

            icon_lbl = QLabel(emoji)
            icon_lbl.setFixedSize(38, 38)
            icon_lbl.setAlignment(Qt.AlignCenter)
            icon_lbl.setStyleSheet(get_kpi_icon_stylesheet(bg_color, border_color))

            pct_lbl = QLabel(pct)
            pct_lbl.setStyleSheet(get_kpi_pct_stylesheet(is_up))

            top_row.addWidget(icon_lbl)
            top_row.addStretch()
            top_row.addWidget(pct_lbl)

            val_lbl = QLabel(value)
            val_lbl.setStyleSheet(f"color: {self.COLOR_TEXT}; font: 900 22px 'Segoe UI'; background: transparent;")

            title_lbl = QLabel(title)
            title_lbl.setStyleSheet(f"color: {self.COLOR_MUTED}; font: bold 13px 'Segoe UI'; background: transparent;")

            card_layout.addLayout(top_row)
            card_layout.addWidget(val_lbl)
            card_layout.addWidget(title_lbl)

            kpi_layout.addWidget(card, 1)

        layout.addLayout(kpi_layout)

    # ══════════════════════════════════════════════
    # SECTION 3 – BỘ LỌC
    # ══════════════════════════════════════════════
    def _build_filter_panel(self, layout):
        panel = QFrame()
        panel.setObjectName("filterPanel")
        panel.setStyleSheet(get_filter_panel_stylesheet(self.COLOR_CARD, self.COLOR_BORDER))
        self._apply_shadow(panel)

        panel_layout = QHBoxLayout(panel)
        panel_layout.setContentsMargins(18, 14, 18, 14)
        panel_layout.setSpacing(16)

        # Ô tìm kiếm
        search_widget = QWidget()
        search_widget.setFixedHeight(40)
        search_widget.setStyleSheet(get_search_widget_stylesheet(self.COLOR_BORDER, self.COLOR_PRIMARY))

        sw_layout = QHBoxLayout(search_widget)
        sw_layout.setContentsMargins(10, 0, 10, 0)
        sw_layout.setSpacing(6)

        lbl_s_icon = QLabel("🔍")
        lbl_s_icon.setStyleSheet("border: none; background: transparent; font-size: 14px;")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Tìm kiếm mã đơn, khách hàng, SĐT...")
        self.search_input.setStyleSheet(
            "border: none; background: transparent; font: 14px 'Segoe UI'; color: #1F2937;"
        )

        sw_layout.addWidget(lbl_s_icon)
        sw_layout.addWidget(self.search_input, 1)
        panel_layout.addWidget(search_widget, 2)

        # Bộ lọc khoảng ngày
        date_box = QHBoxLayout()
        date_box.setSpacing(8)

        lbl_style = f"font: bold 13px 'Segoe UI'; color: {self.COLOR_TEXT}; border: none; background: transparent;"

        lbl_from = QLabel("Từ ngày:")
        lbl_from.setStyleSheet(lbl_style)
        self.date_from = create_date_edit(self)

        lbl_to = QLabel("Đến ngày:")
        lbl_to.setStyleSheet(lbl_style)
        self.date_to = create_date_edit(self)

        date_box.addWidget(lbl_from)
        date_box.addWidget(self.date_from)
        date_box.addWidget(lbl_to)
        date_box.addWidget(self.date_to)
        panel_layout.addLayout(date_box, 2)

        # Nút bộ lọc
        btn_box = QHBoxLayout()
        btn_box.setSpacing(8)

        btn_apply = QPushButton("⚡ Áp dụng")
        btn_apply.setCursor(Qt.PointingHandCursor)
        btn_apply.setFixedHeight(40)
        btn_apply.setStyleSheet(get_apply_button_stylesheet(
            self.COLOR_PRIMARY_SOFT, self.COLOR_PRIMARY_DARK, self.COLOR_PRIMARY
        ))
        btn_apply.clicked.connect(self._on_apply_filters)

        btn_refresh = QPushButton("🔄 Làm mới")
        btn_refresh.setCursor(Qt.PointingHandCursor)
        btn_refresh.setFixedHeight(40)
        btn_refresh.setStyleSheet(get_refresh_button_stylesheet(self.COLOR_TEXT, self.COLOR_BORDER))
        btn_refresh.clicked.connect(self._on_reset_filters)

        btn_box.addWidget(btn_refresh)
        btn_box.addWidget(btn_apply)
        panel_layout.addLayout(btn_box, 1)

        layout.addWidget(panel)

    # ══════════════════════════════════════════════
    # SECTION 4 – BẢNG ĐƠN HÀNG
    # ══════════════════════════════════════════════
    def _build_order_table(self, layout):
        panel = QFrame()
        panel.setObjectName("tablePanel")
        panel.setStyleSheet(get_table_panel_stylesheet(self.COLOR_CARD, self.COLOR_BORDER))
        self._apply_shadow(panel)

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(18, 18, 18, 18)
        panel_layout.setSpacing(14)

        # Tiêu đề bảng
        tbl_hdr = QHBoxLayout()
        db_orders = get_all_orders()

        lbl_tbl_title = QLabel("Danh sách đơn hàng")
        lbl_tbl_title.setStyleSheet(
            f"font: bold 17px 'Segoe UI'; color: {self.COLOR_TEXT}; border: none; background: transparent;"
        )
        self.lbl_count = QLabel(f"(Hiển thị {len(db_orders) if db_orders else 0} đơn hàng)")
        self.lbl_count.setStyleSheet(
            f"font: 13px 'Segoe UI'; color: {self.COLOR_MUTED}; border: none; background: transparent;"
        )
        tbl_hdr.addWidget(lbl_tbl_title)
        tbl_hdr.addWidget(self.lbl_count)
        tbl_hdr.addStretch()
        panel_layout.addLayout(tbl_hdr)

        # OrderTable component
        self.table = OrderTable(colors={
            "COLOR_BG":           self.COLOR_BG,
            "COLOR_CARD":         self.COLOR_CARD,
            "COLOR_PRIMARY":      self.COLOR_PRIMARY,
            "COLOR_PRIMARY_DARK": self.COLOR_PRIMARY_DARK,
            "COLOR_PRIMARY_SOFT": self.COLOR_PRIMARY_SOFT,
            "COLOR_TEXT":         self.COLOR_TEXT,
            "COLOR_MUTED":        self.COLOR_MUTED,
            "COLOR_BORDER":       self.COLOR_BORDER,
        })
        self.table.load_data(db_orders if db_orders else [])

        panel_layout.addWidget(self.table, 1)
        layout.addWidget(panel, 1)

    def load_data(self):
        """Reload danh sach don hang moi nhat tu database."""
        orders = get_all_orders() or []
        if hasattr(self, "table"):
            self.table.load_data(orders)
        if hasattr(self, "lbl_count"):
            self.lbl_count.setText(f"(Hiển thị {len(orders)} đơn hàng)")


    # ══════════════════════════════════════════════
    # HELPER
    # ══════════════════════════════════════════════
    def _apply_shadow(self, widget):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(16)
        effect.setOffset(0, 4)
        effect.setColor(QColor(15, 23, 42, 20))
        widget.setGraphicsEffect(effect)

    # ══════════════════════════════════════════════
    # SLOTS
    # ══════════════════════════════════════════════
    def _on_create_order(self):
        print("[OrderPage] -> Tạo đơn hàng mới")

    def _on_apply_filters(self):
        search_text   = self.search_input.text().strip()
        date_from_val = self.date_from.date().toString("dd/MM/yyyy")
        date_to_val   = self.date_to.date().toString("dd/MM/yyyy")
        print(f"[OrderPage] -> Lọc: '{search_text}', Từ {date_from_val} đến {date_to_val}")

    def _on_reset_filters(self):
        self.search_input.clear()
        self.date_from.setDate(QDate.currentDate())
        self.date_to.setDate(QDate.currentDate())
        print("[OrderPage] -> Khôi phục bộ lọc mặc định")
