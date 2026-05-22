import sys
from PySide6.QtWidgets import (
    QApplication, QDialog, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QComboBox, QDoubleSpinBox, QSpinBox,
    QPushButton, QWidget, QFrame, QGridLayout, QGraphicsDropShadowEffect,
    QFileDialog, QMessageBox, QAbstractSpinBox
)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, Signal, QUrl
from PySide6.QtGui import QColor, QFont, QPixmap, QImage
from PySide6.QtMultimedia import (
    QAudioOutput, QCamera, QImageCapture, QMediaCaptureSession,
    QMediaDevices, QMediaPlayer
)
from PySide6.QtMultimediaWidgets import QVideoWidget
from app.database.db import add_product, get_categories_with_counts
from datetime import datetime
import os

from app.ui.components.qr import BarcodeScanDialog, play_sound_once

# ----------------- STYLES -----------------
STYLESHEET = """
QDialog {
    background-color: transparent;
}

#MainFrame {
    background-color: white;
    border-radius: 12px;
}

/* Header */
#HeaderTitle {
    font-size: 20px;
    font-weight: bold;
    color: #1f2937;
}

#CloseBtn {
    background: transparent;
    border: none;
    font-size: 16px;
    font-weight: bold;
    color: #9ca3af;
    border-radius: 4px;
}
#CloseBtn:hover {
    color: #ef4444;
    background: #fee2e2;
}

/* Form Inputs */
QLabel {
    font-size: 14px;
    color: #4b5563;
    font-weight: 500;
}

QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {
    background-color: #f9fafb;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    padding: 0 12px;
    font-size: 14px;
    color: #1f2937;
    min-height: 42px;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border: 1px solid #10b981;
    background-color: white;
    outline: none;
}

QLineEdit:hover:!focus, QComboBox:hover:!focus, QSpinBox:hover:!focus, QDoubleSpinBox:hover:!focus {
    border: 1px solid #9ca3af;
}

QComboBox {
    padding-right: 30px;
}
QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 30px;
    border: none;
}
QComboBox::down-arrow {
    image: url(app/image/img_app/dropdown.png);
    width: 12px;
    height: 12px;
}
QComboBox QAbstractItemView {
    background-color: white;
    color: #1f2937;
    border: 1px solid #d1d5db;
    selection-background-color: #e6faf6;
    selection-color: #10b981;
    outline: none;
}

/* Upload Widget */
#UploadFrame {
    background-color: #f9fafb;
    border: 2px dashed #d1d5db;
    border-radius: 8px;
}
#UploadFrame:hover {
    border-color: #10b981;
    background-color: #f0fdf4;
}
#UploadText {
    color: #6b7280;
    font-size: 14px;
}
#SelectImageBtn {
    background-color: white;
    border: 1px solid #d1d5db;
    border-radius: 6px;
    padding: 8px 16px;
    color: #374151;
    font-weight: 500;
}
#SelectImageBtn:hover {
    background-color: #f3f4f6;
    border-color: #9ca3af;
}

#CameraBtn, #ScanBtn {
    background-color: #10b981;
    border: none;
    border-radius: 8px;
    padding: 10px 16px;
    color: #111827;
    font-weight: 700;
    font-size: 14px;
    min-height: 22px;
}
#CameraBtn:hover, #ScanBtn:hover {
    background-color: #16A085;
}
#ClearImageBtn {
    background-color: white;
    border: 1px solid #111827;
    border-radius: 8px;
    padding: 10px 16px;
    color: #111827;
    font-weight: 700;
    font-size: 14px;
    min-height: 22px;
}
#ClearImageBtn:hover {
    background-color: #f3f4f6;
}

/* Footer Buttons */
#CancelBtn {
    background-color: white;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    padding: 10px 24px;
    color: #374151;
    font-weight: 600;
    font-size: 14px;
    min-height: 20px;
}
#CancelBtn:hover {
    background-color: #f3f4f6;
}

#SaveBtn {
    background-color: #10b981;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
    color: white;
    font-weight: 600;
    font-size: 14px;
    min-height: 20px;
}
#SaveBtn:hover {
    background-color: #059669;
}
"""

# ----------------- WIDGETS -----------------
class UploadWidget(QFrame):
    image_selected = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("UploadFrame")
        self.setMinimumHeight(280)
        self.setAcceptDrops(True)
        
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(12)
        
        # Icon placeholder (Sử dụng Emoji hoặc đổi thành icon SVG thực tế)
        self.icon_label = QLabel("📥")
        self.icon_label.setStyleSheet("font-size: 48px; color: #9ca3af; border: none; background: transparent;")
        self.icon_label.setAlignment(Qt.AlignCenter)
        
        self.text_label = QLabel("Kéo thả ảnh vào đây hoặc")
        self.text_label.setObjectName("UploadText")
        self.text_label.setAlignment(Qt.AlignCenter)
        
        self.btn = QPushButton("Chọn ảnh")
        self.btn.setObjectName("SelectImageBtn")
        self.btn.setCursor(Qt.PointingHandCursor)

        self.camera_btn = QPushButton("Chụp ảnh")
        self.camera_btn.setObjectName("CameraBtn")
        self.camera_btn.setCursor(Qt.PointingHandCursor)

        self.clear_btn = QPushButton("Huỷ")
        self.clear_btn.setObjectName("ClearImageBtn")
        self.clear_btn.setCursor(Qt.PointingHandCursor)

        button_row = QHBoxLayout()
        button_row.setSpacing(8)
        button_row.addWidget(self.btn)
        button_row.addWidget(self.camera_btn)
        button_row.addWidget(self.clear_btn)
        
        layout.addWidget(self.icon_label)
        layout.addWidget(self.text_label)
        layout.addLayout(button_row)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            for url in event.mimeData().urls():
                if self._is_image_file(url.toLocalFile()):
                    event.acceptProposedAction()
                    return
        event.ignore()

    def dropEvent(self, event):
        for url in event.mimeData().urls():
            file_path = url.toLocalFile()
            if self._is_image_file(file_path):
                self.set_image(file_path)
                self.image_selected.emit(file_path)
                event.acceptProposedAction()
                return
        event.ignore()

    def set_image(self, file_path):
        pixmap = QPixmap(file_path)
        if pixmap.isNull():
            return

        self.icon_label.setPixmap(pixmap.scaled(
            130, 130, Qt.KeepAspectRatio, Qt.SmoothTransformation
        ))
        self.icon_label.setText("")
        self.text_label.setText(os.path.basename(file_path))

    def clear_image(self):
        self.icon_label.clear()
        self.icon_label.setText("📥")
        self.icon_label.setStyleSheet("font-size: 48px; color: #9ca3af; border: none; background: transparent;")
        self.text_label.setText("Kéo thả ảnh vào đây hoặc")

    def _is_image_file(self, file_path):
        return file_path.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp"))


class CameraCaptureDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Chụp ảnh")
        self.setMinimumSize(720, 520)
        self.captured_path = ""

        layout = QVBoxLayout(self)
        self.video_widget = QVideoWidget()
        layout.addWidget(self.video_widget, 1)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        self.capture_btn = QPushButton("Chụp ảnh")
        self.capture_btn.setObjectName("CameraBtn")
        self.capture_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn = QPushButton("Huỷ")
        cancel_btn.setObjectName("ClearImageBtn")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(self.capture_btn)
        layout.addLayout(button_layout)

        self.capture_session = QMediaCaptureSession(self)
        self.image_capture = QImageCapture(self)
        self.camera = None

        camera_device = QMediaDevices.defaultVideoInput()
        if camera_device.isNull():
            self.capture_btn.setEnabled(False)
            QMessageBox.warning(self, "Không có camera", "Không tìm thấy camera trên máy này.")
            return

        self.camera = QCamera(camera_device, self)
        self.capture_session.setCamera(self.camera)
        self.capture_session.setVideoOutput(self.video_widget)
        self.capture_session.setImageCapture(self.image_capture)

        self.capture_btn.clicked.connect(self.capture_image)
        cancel_btn.clicked.connect(self.reject)
        self.image_capture.imageSaved.connect(self._on_image_saved)
        self.image_capture.errorOccurred.connect(self._on_capture_error)
        self.camera.start()

    def capture_image(self):
        play_sound_once(self, "take_camera.mp3")
        image_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "image", "img_products"))
        os.makedirs(image_dir, exist_ok=True)
        file_name = f"captured_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        self.captured_path = os.path.join(image_dir, file_name)
        self.image_capture.captureToFile(self.captured_path)

    def _on_image_saved(self, _id, file_path):
        self.captured_path = self._crop_to_milo_ratio(file_path)
        self.accept()

    def _crop_to_milo_ratio(self, file_path):
        image = QImage(file_path)
        if image.isNull():
            return file_path

        # milo.jpg is square, so captured photos are center-cropped to 1:1.
        side = min(image.width(), image.height())
        x = (image.width() - side) // 2
        y = (image.height() - side) // 2
        cropped = image.copy(x, y, side, side)
        cropped.save(file_path, "JPG", 95)
        return file_path

    def _on_capture_error(self, _id, _error, error_string):
        QMessageBox.warning(self, "Không chụp được ảnh", error_string)

    def closeEvent(self, event):
        if self.camera:
            self.camera.stop()
        super().closeEvent(event)

    def done(self, result):
        if self.camera:
            self.camera.stop()
        super().done(result)




# ----------------- UI DIALOG -----------------
class AddProductDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Kích thước popup
        self.setFixedWidth(1000)
        self.setStyleSheet(STYLESHEET)
        self.selected_image_path = ""
        self.captured_image_paths = set()
        self.product_saved = False
        self._sound_players = []
        
        # Layout chính của Dialog (tạo padding để chứa shadow)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Frame nền trắng bo góc
        self.main_frame = QFrame(self)
        self.main_frame.setObjectName("MainFrame")
        frame_layout = QVBoxLayout(self.main_frame)
        frame_layout.setContentsMargins(32, 24, 32, 24)
        frame_layout.setSpacing(24)
        
        # Đổ bóng (Shadow)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 40))
        shadow.setOffset(0, 4)
        self.main_frame.setGraphicsEffect(shadow)
        
        main_layout.addWidget(self.main_frame)
        
        self._setup_ui(frame_layout)
        
        # Hiệu ứng Fade-in
        self.setWindowOpacity(0)
        self.anim = QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(250)
        self.anim.setStartValue(0)
        self.anim.setEndValue(1)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)
        self.anim.start()

    def exec_with_overlay(self, parent=None):
        parent = parent or self.parentWidget()
        overlay = None
        if parent:
            window = parent.window()
            overlay = QWidget(window)
            overlay.setObjectName("productOverlay")
            overlay.setStyleSheet("QWidget#productOverlay { background-color: rgba(15, 23, 42, 110); }")
            overlay.setGeometry(window.rect())
            overlay.show()
            overlay.raise_()
            self.setParent(window, self.windowFlags())
            
            # Căn ngang giữa, dọc sát viền trên (cách viền trên 40px) của cửa sổ cha
            self.move(
                window.geometry().center().x() - self.width() // 2,
                window.geometry().y() + 40
            )
        else:
            available = QApplication.primaryScreen().availableGeometry()
            self.move(
                available.center().x() - self.width() // 2,
                available.y() + 40
            )
        
        result = self.exec()
        if overlay:
            overlay.deleteLater()
        return result

    def _setup_ui(self, layout):
        # --- 1. HEADER ---
        header_layout = QHBoxLayout()
        title = QLabel("Thêm sản phẩm")
        title.setObjectName("HeaderTitle")
        
        close_btn = QPushButton("✕")
        close_btn.setObjectName("CloseBtn")
        close_btn.setFixedSize(32, 32)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(close_btn)
        layout.addLayout(header_layout)
        
        # --- 2. CONTENT (2 Columns) ---
        content_layout = QHBoxLayout()
        content_layout.setSpacing(40)
        
        # -- Cột Trái (Form) --
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setContentsMargins(0, 0, 0, 0)
        form_layout.setSpacing(16)
        
        def create_field(label_text, widget, is_required=False):
            container = QWidget()
            v_layout = QVBoxLayout(container)
            v_layout.setContentsMargins(0, 0, 0, 0)
            v_layout.setSpacing(8)
            
            lbl_text = f"<span>{label_text}</span>"
            if is_required:
                lbl_text += " <span style='color: #ef4444;'>*</span>"
            
            lbl = QLabel(lbl_text)
            v_layout.addWidget(lbl)
            v_layout.addWidget(widget)
            return container
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Nhập tên sản phẩm")
        
        self.category_combo = QComboBox()
        self.load_data()
        
        self.sku_input = QLineEdit()
        self.sku_input.setPlaceholderText("VD: SP001")
        
        self.sell_price = QDoubleSpinBox()
        self.sell_price.setMaximum(1000000000)
        self.sell_price.setGroupSeparatorShown(True)
        self.sell_price.setSuffix(" đ")
        self.sell_price.setButtonSymbols(QAbstractSpinBox.NoButtons)

        self.cost_price = QDoubleSpinBox()
        self.cost_price.setMaximum(1000000000)
        self.cost_price.setGroupSeparatorShown(True)
        self.cost_price.setSuffix(" đ")
        self.cost_price.setButtonSymbols(QAbstractSpinBox.NoButtons)

        self.scan_btn = QPushButton("Quét mã")
        self.scan_btn.setObjectName("ScanBtn")
        self.scan_btn.setCursor(Qt.PointingHandCursor)
        self.scan_btn.clicked.connect(self.scan_barcode_from_camera)
        
        self.stock_spin = QSpinBox()
        self.stock_spin.setMaximum(100000)
        
        form_layout.addWidget(create_field("Tên sản phẩm", self.name_input, True))
        
        # Grid cho các field ngắn hơn
        grid_layout = QGridLayout()
        grid_layout.setContentsMargins(0, 0, 0, 0)
        grid_layout.setSpacing(16)
        
        grid_layout.addWidget(create_field("Danh mục", self.category_combo, True), 0, 0)
        grid_layout.addWidget(create_field("Số lượng tồn kho", self.stock_spin), 0, 1)
        grid_layout.addWidget(create_field("Mã sản phẩm (SKU)", self.sku_input), 1, 0)
        grid_layout.addWidget(create_field(" ", self.scan_btn), 1, 1)
        grid_layout.addWidget(create_field("Giá vốn", self.cost_price), 2, 0)
        grid_layout.addWidget(create_field("Giá bán", self.sell_price), 2, 1)
        
        form_layout.addLayout(grid_layout)
        form_layout.addStretch()
        
        # -- Cột Phải (Upload) --
        upload_layout = QVBoxLayout()
        upload_layout.setContentsMargins(0, 0, 0, 0)
        upload_layout.setSpacing(8)
        upload_label = QLabel("Ảnh sản phẩm")
        self.upload_widget = UploadWidget()
        self.upload_widget.btn.clicked.connect(self.select_image_file)
        self.upload_widget.camera_btn.clicked.connect(self.capture_image_from_camera)
        self.upload_widget.clear_btn.clicked.connect(self.clear_selected_image)
        self.upload_widget.image_selected.connect(self._on_image_selected)
        upload_layout.addWidget(upload_label)
        upload_layout.addWidget(self.upload_widget)
        upload_layout.addStretch()
        
        content_layout.addWidget(form_widget, stretch=6)
        content_layout.addLayout(upload_layout, stretch=4)
        
        layout.addLayout(content_layout)
        
        # --- 3. FOOTER ---
        footer_layout = QHBoxLayout()
        footer_layout.setContentsMargins(0, 16, 0, 0)
        footer_layout.setSpacing(12)
        
        self.cancel_btn = QPushButton("Hủy")
        self.cancel_btn.setObjectName("CancelBtn")
        self.cancel_btn.setCursor(Qt.PointingHandCursor)
        self.cancel_btn.clicked.connect(self.close)
        
        self.save_btn = QPushButton("🖫 Lưu sản phẩm") # Icon unicode đơn giản
        self.save_btn.setObjectName("SaveBtn")
        self.save_btn.setCursor(Qt.PointingHandCursor)
        self.save_btn.clicked.connect(self.validate_and_save)
        
        footer_layout.addStretch()
        footer_layout.addWidget(self.cancel_btn)
        footer_layout.addWidget(self.save_btn)
        
        layout.addLayout(footer_layout)

    def validate_and_save(self):
        # Reset styles
        default_style = "border: 1px solid #d1d5db;"
        self.name_input.setStyleSheet("")
        self.category_combo.setStyleSheet("")
        self.sku_input.setStyleSheet("")
        
        is_valid = True
        
        # Validate Tên sản phẩm
        if not self.name_input.text().strip():
            self.name_input.setStyleSheet("border: 1px solid #ef4444;")
            is_valid = False

        if not self.sku_input.text().strip():
            self.sku_input.setStyleSheet("border: 1px solid #ef4444;")
            is_valid = False
            
        # Validate Danh mục
        if self.category_combo.currentIndex() == 0:
            self.category_combo.setStyleSheet("border: 1px solid #ef4444;")
            is_valid = False
            
        if is_valid:
            success = add_product(
                self.sku_input.text().strip(),
                self.name_input.text().strip(),
                self.category_combo.currentText(),
                self.sell_price.value(),
                self.cost_price.value(),
                self.stock_spin.value(),
                self.selected_image_path
            )
            if success:
                self.product_saved = True
                QMessageBox.information(self, "Thành công", "Thêm sản phẩm thành công.")
                self.accept()
            else:
                QMessageBox.warning(
                    self,
                    "Không lưu được sản phẩm",
                    "Mã sản phẩm đã tồn tại hoặc dữ liệu chưa hợp lệ."
                )

    def load_data(self):
        """Load lại dữ liệu danh mục cho combobox."""
        self._load_categories_to_combo()

    def _load_categories_to_combo(self):
        self.category_combo.clear()
        self.category_combo.addItem("Chọn danh mục")
        for name, _, _ in (get_categories_with_counts() or []):
            self.category_combo.addItem(name)

    def select_image_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Chọn ảnh sản phẩm",
            "",
            "Image Files (*.png *.jpg *.jpeg *.bmp *.gif *.webp)"
        )
        if file_path:
            self._delete_unsaved_captured_images()
            self.upload_widget.set_image(file_path)
            self._on_image_selected(file_path)

    def _on_image_selected(self, file_path):
        self.selected_image_path = file_path

    def clear_selected_image(self):
        self._delete_selected_captured_image()
        self.selected_image_path = ""
        self.upload_widget.clear_image()

    def capture_image_from_camera(self):
        dialog = CameraCaptureDialog(self)
        if dialog.exec() == QDialog.Accepted and dialog.captured_path:
            self._delete_unsaved_captured_images()
            self.captured_image_paths.add(dialog.captured_path)
            self.upload_widget.set_image(dialog.captured_path)
            self._on_image_selected(dialog.captured_path)

    def scan_barcode_from_camera(self):
        dialog = BarcodeScanDialog(self)
        if dialog.exec() == QDialog.Accepted and dialog.barcode_value:
            self.sku_input.setText(dialog.barcode_value)
            self.play_sound("bip_pay.mp3")

    def play_sound(self, sound_name):
        play_sound_once(self, sound_name)

    def _cleanup_sound_player(self, status, player, audio_output):
        if status != QMediaPlayer.EndOfMedia:
            return
        self._sound_players = [
            item for item in self._sound_players
            if item[0] is not player
        ]
        player.deleteLater()
        audio_output.deleteLater()

    def open_camera(self):
        try:
            os.startfile("microsoft.windows.camera:")
        except Exception as exc:
            QMessageBox.warning(
                self,
                "Không mở được camera",
                f"Không thể mở camera trên máy này.\n{exc}"
            )

    def _is_captured_product_image(self, file_path):
        if not file_path:
            return False
        product_image_dir = os.path.abspath(os.path.join(
            os.path.dirname(__file__), "..", "..", "image", "img_products"
        ))
        return os.path.abspath(file_path).startswith(product_image_dir)

    def _delete_selected_captured_image(self):
        if self.selected_image_path in self.captured_image_paths:
            self._delete_file_safely(self.selected_image_path)
            self.captured_image_paths.discard(self.selected_image_path)

    def _delete_unsaved_captured_images(self):
        for file_path in list(self.captured_image_paths):
            self._delete_file_safely(file_path)
            self.captured_image_paths.discard(file_path)

    def _delete_file_safely(self, file_path):
        if self._is_captured_product_image(file_path) and os.path.exists(file_path):
            try:
                os.remove(file_path)
            except OSError:
                pass

    def reject(self):
        self._delete_unsaved_captured_images()
        super().reject()

    def closeEvent(self, event):
        if not self.product_saved:
            self._delete_unsaved_captured_images()
        super().closeEvent(event)

# ----------------- TESTING / ENTRY POINT -----------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Thiết lập Font chữ mặc định hiện đại
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Cửa sổ chính giả lập để test
    main_win = QWidget()
    main_win.resize(1280, 720)
    main_win.setStyleSheet("background-color: #f3f4f6;")
    main_win.setWindowTitle("Phần mềm quản lý bán hàng")
    
    btn = QPushButton("Mở Popup Thêm Sản Phẩm", main_win)
    btn.move(500, 300)
    btn.setCursor(Qt.PointingHandCursor)
    btn.setStyleSheet("""
        QPushButton {
            padding: 12px 24px; 
            font-size: 16px; 
            font-weight: bold;
            border-radius: 8px; 
            background: #10b981; 
            color: white; 
            border: none;
        }
        QPushButton:hover {
            background: #059669;
        }
    """)
    
    def open_dialog():
        dialog = AddProductDialog(main_win)
        dialog.exec_with_overlay(main_win)
        
    btn.clicked.connect(open_dialog)
    main_win.show()
    sys.exit(app.exec())
