from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)
from .css_dashboard import get_dashboard_stylesheet

class RevenueChart(QWidget):
    VALUES = [8, 12, 10, 16, 14, 22, 19, 26, 24, 31, 29, 36]
    LABELS = ["T2", "T3", "T4", "T5", "T6", "T7", "CN", "T2", "T3", "T4", "T5", "T6"]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(260)

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = self.rect().adjusted(38, 22, -26, -34)
        grid_color = QColor("#E7EFEE")
        text_color = QColor("#7A8797")
        teal = QColor("#12B89F")

        painter.setPen(QPen(grid_color, 1))
        for i in range(5):
            y = rect.top() + rect.height() * i / 4
            painter.drawLine(rect.left(), int(y), rect.right(), int(y))
            painter.setPen(text_color)
            painter.setFont(QFont("Segoe UI", 8))
            painter.drawText(4, int(y) + 4, f"{40 - i * 10}tr")
            painter.setPen(QPen(grid_color, 1))

        points = []
        min_val, max_val = 0, 40
        for index, value in enumerate(self.VALUES):
            x = rect.left() + rect.width() * index / (len(self.VALUES) - 1)
            y = rect.bottom() - rect.height() * (value - min_val) / (max_val - min_val)
            points.append(QPointF(x, y))

        fill_path = QPainterPath(points[0])
        for point in points[1:]:
            fill_path.lineTo(point)
        fill_path.lineTo(points[-1].x(), rect.bottom())
        fill_path.lineTo(points[0].x(), rect.bottom())
        fill_path.closeSubpath()
        gradient = QLinearGradient(rect.left(), rect.top(), rect.left(), rect.bottom())
        gradient.setColorAt(0, QColor(18, 184, 159, 70))
        gradient.setColorAt(1, QColor(18, 184, 159, 4))
        painter.fillPath(fill_path, gradient)

        line_path = QPainterPath(points[0])
        for point in points[1:]:
            line_path.lineTo(point)
        painter.setPen(QPen(teal, 3, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        painter.drawPath(line_path)

        for index, point in enumerate(points):
            painter.setBrush(QColor("#FFFFFF"))
            painter.setPen(QPen(teal, 3))
            painter.drawEllipse(point, 5, 5)
            painter.setPen(text_color)
            painter.setFont(QFont("Segoe UI", 8))
            painter.drawText(QRectF(point.x() - 16, rect.bottom() + 9, 32, 18), Qt.AlignCenter, self.LABELS[index])

        tooltip_point = points[-2]
        tooltip = QRectF(tooltip_point.x() - 42, tooltip_point.y() - 48, 84, 32)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#102033"))
        painter.drawRoundedRect(tooltip, 8, 8)
        painter.setPen(QColor("#FFFFFF"))
        painter.setFont(QFont("Segoe UI", 8, QFont.Bold))
        painter.drawText(tooltip, Qt.AlignCenter, "29.4 triệu")


class PaymentDonut(QWidget):
    DATA = [
        ("Tiền mặt", 42, "#12B89F"),
        ("Chuyển khoản", 28, "#3B82F6"),
        ("Ví điện tử", 18, "#8B5CF6"),
        ("Thẻ ngân hàng", 12, "#F59E0B"),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(210, 210)

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        side = min(self.width(), self.height()) - 32
        rect = QRectF((self.width() - side) / 2, (self.height() - side) / 2, side, side)
        start = 90 * 16
        for _, percent, color in self.DATA:
            span = int(-360 * 16 * percent / 100)
            painter.setPen(QPen(QColor(color), 22, Qt.SolidLine, Qt.RoundCap))
            painter.drawArc(rect, start, span)
            start += span

        inner = rect.adjusted(34, 34, -34, -34)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#FFFFFF"))
        painter.drawEllipse(inner)
        painter.setPen(QColor("#102033"))
        painter.setFont(QFont("Segoe UI", 18, QFont.Bold))
        painter.drawText(inner, Qt.AlignCenter, "186")
        painter.setPen(QColor("#637083"))
        painter.setFont(QFont("Segoe UI", 9))
        painter.drawText(inner.adjusted(0, 42, 0, 0), Qt.AlignCenter, "đơn hàng")


class Dashboard(QFrame):
    COLOR_BG = "#F5F7FB"
    COLOR_CARD = "#FFFFFF"
    COLOR_TEXT = "#102033"
    COLOR_MUTED = "#637083"
    COLOR_BORDER = "#DCEAE7"
    COLOR_LINE = "#EDF3F2"
    COLOR_PRIMARY = "#14B8A6"
    COLOR_PRIMARY_DARK = "#0A8F83"
    COLOR_PRIMARY_SOFT = "#E4F8F5"
    COLOR_BLUE = "#3B82F6"
    COLOR_PURPLE = "#8B5CF6"
    COLOR_ORANGE = "#F59E0B"

    ORDERS = [
        ("#HD10248", "Nguyễn Minh Anh", "Trần Thị B.", "845.000đ", "Hoàn thành", "09:25 19/05"),
        ("#HD10247", "Khách lẻ", "Phạm Văn C.", "320.000đ", "Đang xử lý", "09:12 19/05"),
        ("#HD10246", "Lê Hoàng Nam", "Trần Thị B.", "1.245.000đ", "Hoàn thành", "08:54 19/05"),
        ("#HD10245", "Vũ Thanh Hà", "Nguyễn Văn A", "560.000đ", "Hoàn thành", "08:36 19/05"),
        ("#HD10244", "Khách lẻ", "Phạm Văn C.", "210.000đ", "Đang xử lý", "08:05 19/05"),
    ]

    PRODUCTS = [
        ("Đắc Nhân Tâm", "Dale Carnegie", "128", "11.008.000đ", "#0F766E", 100),
        ("Atomic Habits", "James Clear", "94", "15.510.000đ", "#1F2937", 74),
        ("Nhà Giả Kim", "Paulo Coelho", "82", "6.478.000đ", "#D97706", 64),
        ("Tư Duy Nhanh Và Chậm", "Daniel Kahneman", "67", "13.735.000đ", "#4338CA", 52),
        ("Cây Cam Ngọt Của Tôi", "J. M. de Vasconcelos", "59", "5.664.000đ", "#0EA5E9", 46),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("BusinessReportPage")
        self.setStyleSheet(get_dashboard_stylesheet({
            "COLOR_BG": self.COLOR_BG,
            "COLOR_CARD": self.COLOR_CARD,
            "COLOR_TEXT": self.COLOR_TEXT,
            "COLOR_MUTED": self.COLOR_MUTED,
            "COLOR_BORDER": self.COLOR_BORDER,
            "COLOR_LINE": self.COLOR_LINE,
            "COLOR_PRIMARY": self.COLOR_PRIMARY,
            "COLOR_PRIMARY_DARK": self.COLOR_PRIMARY_DARK,
            "COLOR_PRIMARY_SOFT": self.COLOR_PRIMARY_SOFT,
            "COLOR_BLUE": self.COLOR_BLUE,
            "COLOR_PURPLE": self.COLOR_PURPLE,
            "COLOR_ORANGE": self.COLOR_ORANGE,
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
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(16)

        layout.addLayout(self._build_header())
        layout.addLayout(self._build_overview_cards())
        layout.addWidget(self._build_revenue_section())
        layout.addWidget(self._build_orders_section())
        layout.addWidget(self._build_products_section())
        layout.addWidget(self._build_payment_section())
        layout.addStretch()

        scroll.setWidget(content)
        root.addWidget(scroll)

    def _build_header(self):
        header = QHBoxLayout()
        header.setSpacing(12)

        texts = QVBoxLayout()
        texts.setSpacing(4)
        title = QLabel("Báo cáo kinh doanh")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Theo dõi doanh thu và tình hình hoạt động cửa hàng")
        subtitle.setObjectName("pageSubtitle")
        texts.addWidget(title)
        texts.addWidget(subtitle)

        header.addLayout(texts)
        header.addStretch()
        return header

    def _build_overview_cards(self):
        row = QHBoxLayout()
        row.setSpacing(14)
        cards = [
            ("₫", "Doanh thu hôm nay", "12.450.000đ", "+18.6% so với hôm qua", self.COLOR_PRIMARY, "#DFF8F4"),
            ("▣", "Đơn hàng hôm nay", "86", "+12.5% so với hôm qua", self.COLOR_BLUE, "#E0EDFF"),
            ("□", "Sản phẩm bán", "312", "+8.2% trong ngày", self.COLOR_PURPLE, "#EFE7FF"),
            ("▥", "Lợi nhuận ước tính", "4.860.000đ", "+15.1% so với hôm qua", self.COLOR_ORANGE, "#FFF2D7"),
        ]
        for card in cards:
            row.addWidget(self._overview_card(*card))
        return row

    def _overview_card(self, icon, title, value, delta, color, soft):
        card = QFrame()
        card.setObjectName("metricCard")
        card.setMinimumHeight(128)
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self._shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        top = QHBoxLayout()
        icon_label = QLabel(icon)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFixedSize(46, 46)
        icon_label.setStyleSheet(
            f"background:{soft}; color:{color}; border-radius: 14px; font: 900 24px 'Segoe UI'; border:none;"
        )
        title_label = QLabel(title)
        title_label.setObjectName("metricTitle")
        top.addWidget(title_label)
        top.addStretch()
        top.addWidget(icon_label)

        value_label = QLabel(value)
        value_label.setObjectName("metricValue")
        delta_label = QLabel(delta)
        delta_label.setObjectName("metricDelta")

        layout.addLayout(top)
        layout.addWidget(value_label)
        layout.addWidget(delta_label)
        return card

    def _build_revenue_section(self):
        card, layout = self._section_card("▧", "Biểu đồ doanh thu")

        tabs = QHBoxLayout()
        tabs.addStretch()
        for text in ["Ngày", "Tuần", "Tháng"]:
            button = QPushButton(text)
            button.setObjectName("tabButtonActive" if text == "Tuần" else "tabButton")
            button.setCursor(Qt.PointingHandCursor)
            button.setFixedHeight(32)
            tabs.addWidget(button)
        layout.itemAt(0).layout().addLayout(tabs)

        chart = RevenueChart()
        layout.addWidget(chart)
        return card

    def _build_orders_section(self):
        card, layout = self._section_card("▤", "Đơn hàng gần đây")
        table = QTableWidget()
        table.setObjectName("ordersTable")
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(["Mã đơn", "Khách hàng", "Nhân viên", "Tổng tiền", "Trạng thái", "Thời gian"])
        table.setRowCount(len(self.ORDERS))
        table.verticalHeader().setVisible(False)
        table.setShowGrid(False)
        table.setAlternatingRowColors(False)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setSelectionMode(QAbstractItemView.SingleSelection)
        table.setFocusPolicy(Qt.NoFocus)
        table.setMinimumHeight(318)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        for row, order in enumerate(self.ORDERS):
            table.setRowHeight(row, 52)
            for col, value in enumerate(order):
                if col == 4:
                    table.setCellWidget(row, col, self._status_badge(value))
                    continue
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignCenter)
                if col in (0, 3):
                    font = QFont("Segoe UI", 10)
                    font.setBold(True)
                    item.setFont(font)
                table.setItem(row, col, item)

        layout.addWidget(table)
        return card

    def _build_products_section(self):
        card, layout = self._section_card("↗", "Sản phẩm bán chạy")
        list_box = QVBoxLayout()
        list_box.setSpacing(10)
        for index, product in enumerate(self.PRODUCTS, start=1):
            list_box.addWidget(self._product_item(index, product))
        layout.addLayout(list_box)
        return card

    def _build_payment_section(self):
        card, layout = self._section_card("▦", "Phương thức thanh toán")
        body = QHBoxLayout()
        body.setSpacing(24)
        body.addWidget(PaymentDonut(), 0, Qt.AlignCenter)

        methods = QVBoxLayout()
        methods.setSpacing(12)
        payment_data = [
            ("Tiền mặt", "78 đơn", "42%", "24.600.000đ", "#12B89F"),
            ("Chuyển khoản", "52 đơn", "28%", "18.250.000đ", "#3B82F6"),
            ("Ví điện tử", "34 đơn", "18%", "9.830.000đ", "#8B5CF6"),
            ("Thẻ ngân hàng", "22 đơn", "12%", "7.410.000đ", "#F59E0B"),
        ]
        for item in payment_data:
            methods.addWidget(self._payment_row(*item))
        methods.addStretch()

        body.addLayout(methods, 1)
        layout.addLayout(body)
        return card

    def _section_card(self, icon, title):
        card = QFrame()
        card.setObjectName("sectionCard")
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self._shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(14)

        header = QHBoxLayout()
        header.setSpacing(10)
        title_label = QLabel(title)
        title_label.setObjectName("sectionTitle")
        header.addWidget(title_label)
        header.addStretch()
        layout.addLayout(header)
        return card, layout

    def _status_badge(self, status):
        wrap = QWidget()
        layout = QHBoxLayout(wrap)
        layout.setContentsMargins(0, 0, 0, 0)
        badge = QLabel(status)
        badge.setAlignment(Qt.AlignCenter)
        if status == "Hoàn thành":
            style = "background:#DFF8E9; color:#118A45;"
        else:
            style = "background:#FFF1D8; color:#D97706;"
        badge.setStyleSheet(f"QLabel {{ {style} border-radius: 12px; padding: 5px 12px; font: 800 12px 'Segoe UI'; }}")
        layout.addWidget(badge)
        return wrap

    def _product_item(self, rank, product):
        name, author, sold, revenue, color, progress = product
        item = QFrame()
        item.setObjectName("productItem")
        item.setMinimumHeight(74)
        layout = QHBoxLayout(item)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(12)

        rank_label = QLabel("♕" if rank == 1 else str(rank))
        rank_label.setObjectName("rankGold" if rank == 1 else "rankLabel")
        rank_label.setAlignment(Qt.AlignCenter)
        rank_label.setFixedSize(34, 34)

        cover = QLabel()
        cover.setFixedSize(42, 54)
        cover.setStyleSheet(f"background:{color}; border-radius: 7px; border:none;")

        info = QVBoxLayout()
        info.setSpacing(4)
        name_label = QLabel(name)
        name_label.setObjectName("productName")
        author_label = QLabel(author)
        author_label.setObjectName("productAuthor")
        progress_bg = QFrame()
        progress_bg.setObjectName("progressBg")
        progress_bg.setFixedHeight(8)
        progress_layout = QHBoxLayout(progress_bg)
        progress_layout.setContentsMargins(0, 0, 0, 0)
        progress_fill = QFrame()
        progress_fill.setObjectName("progressFill")
        progress_layout.addWidget(progress_fill, progress)
        progress_layout.addStretch(100 - progress)
        info.addWidget(name_label)
        info.addWidget(author_label)
        info.addWidget(progress_bg)

        sold_label = QLabel(f"{sold} cuốn")
        sold_label.setObjectName("soldText")
        revenue_label = QLabel(revenue)
        revenue_label.setObjectName("revenueText")
        right = QVBoxLayout()
        right.setSpacing(5)
        right.addWidget(sold_label, 0, Qt.AlignRight)
        right.addWidget(revenue_label, 0, Qt.AlignRight)

        layout.addWidget(rank_label)
        layout.addWidget(cover)
        layout.addLayout(info, 1)
        layout.addLayout(right)
        return item

    def _payment_row(self, label, orders, percent, amount, color):
        row = QFrame()
        row.setObjectName("paymentRow")
        layout = QHBoxLayout(row)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(10)

        dot = QLabel()
        dot.setFixedSize(10, 10)
        dot.setStyleSheet(f"background:{color}; border-radius:5px;")
        name = QLabel(label)
        name.setObjectName("paymentName")
        order_label = QLabel(orders)
        order_label.setObjectName("paymentMeta")
        pct = QLabel(percent)
        pct.setObjectName("paymentPercent")
        money = QLabel(amount)
        money.setObjectName("paymentAmount")

        layout.addWidget(dot)
        layout.addWidget(name)
        layout.addStretch()
        layout.addWidget(order_label)
        layout.addWidget(pct)
        layout.addWidget(money)
        return row

    def _shadow(self, widget, blur=20, alpha=22):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(blur)
        effect.setOffset(0, 6)
        effect.setColor(QColor(20, 115, 105, alpha))
        widget.setGraphicsEffect(effect)

    def _stylesheet(self):
        return f"""
            QLabel {{
                background: transparent;
            }}
            QFrame#BusinessReportPage, QWidget#pageContent {{
                background: {self.COLOR_BG};
                font-family: 'Segoe UI';
            }}
            QScrollArea#pageScroll {{
                border: none;
                background: {self.COLOR_BG};
            }}
            QScrollArea#pageScroll > QWidget > QWidget {{
                background: {self.COLOR_BG};
            }}
            QLabel#pageTitle {{
                color: {self.COLOR_TEXT};
                font: 900 27px 'Segoe UI';
            }}
            QLabel#pageSubtitle {{
                color: {self.COLOR_MUTED};
                font: 13px 'Segoe UI';
            }}
            QComboBox#periodCombo {{
                min-width: 132px;
                min-height: 38px;
                background: white;
                color: {self.COLOR_TEXT};
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 10px;
                padding: 7px 12px;
                font: 800 13px 'Segoe UI';
            }}
            QComboBox#periodCombo:hover {{
                border-color: {self.COLOR_PRIMARY};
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
                    stop:0 {self.COLOR_PRIMARY}, stop:1 {self.COLOR_PRIMARY_DARK});
            }}
            QPushButton#primaryButton:hover {{
                background: {self.COLOR_PRIMARY_DARK};
            }}
            QPushButton#outlineButton, QPushButton#tabButton {{
                color: {self.COLOR_PRIMARY_DARK};
                background: white;
                border: 1px solid {self.COLOR_BORDER};
            }}
            QPushButton#outlineButton:hover, QPushButton#tabButton:hover {{
                background: {self.COLOR_PRIMARY_SOFT};
                border-color: {self.COLOR_PRIMARY};
            }}
            QPushButton#tabButtonActive {{
                color: white;
                border: none;
                background: {self.COLOR_PRIMARY};
            }}
            QFrame#metricCard, QFrame#sectionCard {{
                background: {self.COLOR_CARD};
                border: 1px solid {self.COLOR_BORDER};
                border-radius: 16px;
            }}
            QFrame#metricCard:hover, QFrame#sectionCard:hover {{
                border-color: #BFEDEA;
                background: #FDFFFE;
            }}
            QLabel#metricTitle {{
                color: {self.COLOR_MUTED};
                font: 13px 'Segoe UI';
            }}
            QLabel#metricValue {{
                color: {self.COLOR_TEXT};
                font: 900 23px 'Segoe UI';
            }}
            QLabel#metricDelta {{
                color: #12845D;
                font: 800 12px 'Segoe UI';
            }}
            QLabel#sectionIcon {{
                color: white;
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {self.COLOR_PRIMARY}, stop:1 {self.COLOR_PRIMARY_DARK});
                border-radius: 11px;
                font: 900 18px 'Segoe UI';
            }}
            QLabel#sectionTitle {{
                color: {self.COLOR_TEXT};
                font: 900 18px 'Segoe UI';
            }}
            QTableWidget#ordersTable {{
                background-color: transparent;
                border: none;
                gridline-color: transparent;
                font-family: 'Segoe UI';
                font-size: 14px;
                color: {self.COLOR_TEXT};
                outline: none;
            }}
            QTableWidget#ordersTable::item {{
                padding: 10px 8px;
                border-bottom: 1px solid {self.COLOR_BORDER};
            }}
            QTableWidget#ordersTable::item:selected {{
                background-color: {self.COLOR_PRIMARY_SOFT};
                color: {self.COLOR_TEXT};
                border: none;
            }}
            QTableWidget#ordersTable::item:focus {{
                outline: none;
            }}
            QHeaderView {{
                background-color: {self.COLOR_BG};
                border: none;
            }}
            QHeaderView::section {{
                background-color: {self.COLOR_BG};
                color: {self.COLOR_TEXT};
                font-weight: bold;
                font-size: 13px;
                font-family: 'Segoe UI';
                border: none;
                border-bottom: 2px solid {self.COLOR_BORDER};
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
                background: {self.COLOR_PRIMARY};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            QFrame#productItem, QFrame#paymentRow {{
                background: white;
                border: 1px solid {self.COLOR_LINE};
                border-radius: 13px;
            }}
            QFrame#productItem:hover, QFrame#paymentRow:hover {{
                border-color: {self.COLOR_PRIMARY};
                background: #FDFFFE;
            }}
            QLabel#rankLabel, QLabel#rankGold {{
                border-radius: 17px;
                font: 900 13px 'Segoe UI';
            }}
            QLabel#rankLabel {{
                color: {self.COLOR_PRIMARY_DARK};
                background: {self.COLOR_PRIMARY_SOFT};
            }}
            QLabel#rankGold {{
                color: #B7791F;
                background: #FFF3C4;
            }}
            QLabel#productName, QLabel#paymentName {{
                color: {self.COLOR_TEXT};
                font: 900 13px 'Segoe UI';
            }}
            QLabel#productAuthor, QLabel#paymentMeta {{
                color: {self.COLOR_MUTED};
                font: 12px 'Segoe UI';
            }}
            QLabel#soldText, QLabel#paymentPercent {{
                color: {self.COLOR_TEXT};
                font: 900 13px 'Segoe UI';
            }}
            QLabel#revenueText, QLabel#paymentAmount {{
                color: {self.COLOR_PRIMARY_DARK};
                font: 900 13px 'Segoe UI';
            }}
            QFrame#progressBg {{
                background: #E8F1F0;
                border-radius: 4px;
                border: none;
            }}
            QFrame#progressFill {{
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {self.COLOR_PRIMARY}, stop:1 #35D0B7);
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
                background: {self.COLOR_PRIMARY};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0;
                border: none;
            }}
        """


BusinessReport = Dashboard
DashboardPage = Dashboard
