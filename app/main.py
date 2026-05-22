import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget, QLabel, QFrame
from PySide6.QtCore import Qt

from app.ui.components.sidebar import Sidebar
from app.ui.page.dashboard import Dashboard
from app.ui.page.products import Products
from app.ui.page.sales import Sales
from app.ui.page.order.order import Order
from app.ui.page.customer.customer import Customer
from app.ui.page.voucher import Voucher
from app.ui.page.setting import Setting


class SmartStoreApp(QMainWindow):
    """Cửa sổ ứng dụng chính."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("SmartStore – Quản lý bán hàng")
        self.resize(1350, 900)
        self.setMinimumSize(900, 600)
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        self._sidebar_visible = True
        
        self._build_layout()
        
    # ──────────────────────────────────────────────────
    # LAYOUT
    # ──────────────────────────────────────────────────

    def _build_layout(self):
        """
        Bố cục tổng thể:
        ┌──────────┬──────────────────────────┐
        │          │                          │
        │ SIDEBAR  │  CONTENT                 │
        │          │                          │
        └──────────┴──────────────────────────┘
        """
        # Sidebar
        self.sidebar = Sidebar(self, user_name="Nguyễn Văn A", user_role="Quản trị viên")
        self.sidebar.navigate.connect(self._navigate)
        self.main_layout.addWidget(self.sidebar)
        
        # Content Stack
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet("background-color: #F5F6FA;")
        self.main_layout.addWidget(self.content_stack, 1) # stretch 1
        
        # Pages caching
        self.pages = {}
        self._current_page = None
        
        self._show_page("reports")

    # ──────────────────────────────────────────────────
    # NAVIGATION
    # ──────────────────────────────────────────────────

    def _navigate(self, page: str):
        """Nhận tín hiệu từ Sidebar → đổi trang."""
        self._show_page(page)

    def _show_page(self, page: str):
        """Hiển thị trang mới trong QStackedWidget."""
        if page not in self.pages:
            if page == "dashboard":
                widget = Dashboard()
            elif page == "reports":
                widget = Dashboard()
            elif page == "products":
                widget = Products()
            elif page == "sales":
                widget = Sales()
            elif page == "orders":
                widget = Order()
            elif page == "customers":
                widget = Customer()
            elif page == "promotions":
                widget = Voucher()
            elif page == "settings":
                widget = Setting()
            else:
                titles = {
                    "categories": ("📂  Danh mục", "Trang quản lý danh mục đang được xây dựng."),
                    "import_goods": ("📥  Nhập hàng", "Trang nhập hàng đang được xây dựng."),
                    "orders": ("📋  Đơn hàng", "Trang quản lý đơn hàng đang được xây dựng."),
                    "suppliers": ("🏪  Nhà cung cấp", "Trang nhà cung cấp đang được xây dựng."),
                    "reports": ("📊  Báo cáo", "Trang báo cáo đang được xây dựng."),
                    "promotions": ("🎁  Khuyến mãi", "Trang khuyến mãi đang được xây dựng."),
                    "settings": ("⚙️  Cài đặt", "Trang cài đặt đang được xây dựng.")
                }
                title, msg = titles.get(page, ("🚧  Đang xây dựng", "Trang này đang được xây dựng."))
                widget = self._create_placeholder_page(title, msg)
                
            self.content_stack.addWidget(widget)
            self.pages[page] = widget
            
        self.content_stack.setCurrentWidget(self.pages[page])
        self._current_page = page
        widget = self.pages[page]
        if hasattr(widget, "load_data") and callable(widget.load_data):
            widget.load_data()
        elif hasattr(widget, "refresh_customers") and callable(widget.refresh_customers):
            widget.refresh_customers()
        elif hasattr(widget, "refresh_product_grid") and callable(widget.refresh_product_grid):
            widget.refresh_product_grid()

    def _create_placeholder_page(self, title: str, message: str):
        """Trang tạm thời cho các tính năng chưa xây dựng."""
        page = QFrame()
        page.setStyleSheet("background-color: #F5F6FA;")
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignCenter)
        
        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("font: bold 24px Arial; color: #2D3436;")
        lbl_title.setAlignment(Qt.AlignCenter)
        
        lbl_msg = QLabel(message)
        lbl_msg.setStyleSheet("font: 13px Arial; color: #636E72;")
        lbl_msg.setAlignment(Qt.AlignCenter)
        
        layout.addWidget(lbl_title)
        layout.addWidget(lbl_msg)
        return page



if __name__ == "__main__":
    from app.database import init_db
    init_db()  # Khởi tạo SQLite database
    
    app = QApplication(sys.argv)
    window = SmartStoreApp()
    window.showMaximized()
    sys.exit(app.exec())
