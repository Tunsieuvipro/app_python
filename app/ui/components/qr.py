"""
Mô-đun hỗ trợ quét mã vạch và QR code sử dụng Camera (qr.py).
Hỗ trợ giải mã EAN-13 thủ công bằng thuật toán xử lý ảnh cơ bản
và giải mã nâng cao bằng thư viện zxing-cpp nếu có sẵn.
"""

import os
import sys
from PySide6.QtWidgets import (
    QApplication, QDialog, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QColor, QImage
from PySide6.QtMultimedia import (
    QAudioOutput, QCamera, QMediaCaptureSession,
    QMediaDevices, QMediaPlayer
)
from PySide6.QtMultimediaWidgets import QVideoWidget

try:
    import zxingcpp
except ImportError:
    zxingcpp = None

try:
    import numpy as np
except ImportError:
    np = None


# Dữ liệu bảng ánh xạ cho thuật toán giải mã EAN-13 thủ công
EAN_LEFT_ODD = {
    "0001101": "0", "0011001": "1", "0010011": "2", "0111101": "3", "0100011": "4",
    "0110001": "5", "0101111": "6", "0111011": "7", "0110111": "8", "0001011": "9",
}
EAN_LEFT_EVEN = {
    "0100111": "0", "0110011": "1", "0011011": "2", "0100001": "3", "0011101": "4",
    "0111001": "5", "0000101": "6", "0010001": "7", "0001001": "8", "0010111": "9",
}
EAN_RIGHT = {
    "1110010": "0", "1100110": "1", "1101100": "2", "1000010": "3", "1011100": "4",
    "1001110": "5", "1010000": "6", "1000100": "7", "1001000": "8", "1110100": "9",
}
EAN13_PARITY = {
    "OOOOOO": "0", "OOEOEE": "1", "OOEEOE": "2", "OOEEEO": "3", "OEOOEE": "4",
    "OEEOOE": "5", "OEEEOO": "6", "OEOEOE": "7", "OEOEEO": "8", "OEEOEO": "9",
}


def play_sound_once(parent, sound_name):
    """Phát âm thanh thông báo một lần (như âm thanh bip khi quét thành công)."""
    sound_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "sound", sound_name))
    if not os.path.exists(sound_path):
        return

    owner = QApplication.instance() or parent
    player = QMediaPlayer(owner)
    audio_output = QAudioOutput(owner)
    player.setAudioOutput(audio_output)
    audio_output.setVolume(0.8)
    player.setSource(QUrl.fromLocalFile(sound_path))

    if not hasattr(owner, "_sound_players"):
        owner._sound_players = []
    owner._sound_players.append((player, audio_output))

    def cleanup(status):
        if status != QMediaPlayer.EndOfMedia:
            return
        owner._sound_players = [
            item for item in owner._sound_players
            if item[0] is not player
        ]
        player.deleteLater()
        audio_output.deleteLater()

    player.mediaStatusChanged.connect(cleanup)
    player.play()


class BarcodeScanDialog(QDialog):
    """
    Cửa sổ quét mã vạch và mã QR từ Camera của thiết bị.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QDialog, QMessageBox {
                background-color: #FFFFFF;
                color: #111827;
            }
            QLabel {
                color: #111827;
            }
            QPushButton {
                color: #111827;
                background-color: #FFFFFF;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                padding: 8px 18px;
            }
        """)
        self.setWindowTitle("Quét mã vạch")
        self.setMinimumSize(720, 520)
        self.barcode_value = ""
        self._scan_frame_counter = 0
        self._is_finished = False

        layout = QVBoxLayout(self)
        self.video_widget = QVideoWidget()
        layout.addWidget(self.video_widget, 1)

        hint = QLabel("Đưa mã vạch vào giữa khung, hệ thống sẽ tự quét")
        hint.setAlignment(Qt.AlignCenter)
        hint.setStyleSheet("font-size: 14px; font-weight: bold; color: #374151; margin: 10px 0;")
        layout.addWidget(hint)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        cancel_btn = QPushButton("Huỷ")
        cancel_btn.setObjectName("ClearImageBtn")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                padding: 10px 24px;
                color: #374151;
                font-weight: 600;
                font-size: 14px;
                min-height: 20px;
            }
            QPushButton:hover {
                background-color: #f3f4f6;
            }
        """)
        
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)

        self.capture_session = QMediaCaptureSession(self)
        self.camera = None

        camera_device = QMediaDevices.defaultVideoInput()
        if camera_device.isNull():
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Warning)
            msg.setWindowTitle("Không có camera")
            msg.setText("Không tìm thấy camera trên máy này.")
            msg.setStyleSheet("QLabel { color: #111827; } QPushButton { color: #111827; }")
            msg.exec()
            return

        self.camera = QCamera(camera_device, self)
        self.capture_session.setCamera(self.camera)
        self.capture_session.setVideoOutput(self.video_widget)

        cancel_btn.clicked.connect(self.reject)
        self.video_widget.videoSink().videoFrameChanged.connect(self._scan_video_frame)
        self.camera.start()

    def _scan_video_frame(self, frame):
        if self._is_finished or not frame.isValid():
            return

        self._scan_frame_counter += 1
        if self._scan_frame_counter % 3 != 0:
            return

        image = frame.toImage()
        if image.isNull():
            return

        barcode = decode_barcode_from_qimage(image)
        if barcode:
            self._is_finished = True
            self.barcode_value = barcode
            self.accept()

    def closeEvent(self, event):
        if self.camera:
            self.camera.stop()
        super().closeEvent(event)

    def done(self, result):
        if self.camera:
            self.camera.stop()
        super().done(result)


def decode_barcode_from_qimage(image):
    """Giải mã barcode từ QImage."""
    if image.isNull():
        return ""

    if zxingcpp is not None and np is not None:
        formats = zxingcpp.BarcodeFormat.EANUPC | zxingcpp.BarcodeFormat.Code128 | zxingcpp.BarcodeFormat.Code39
        scan_image = qimage_to_grayscale_array(image)
        barcodes = zxingcpp.read_barcodes(
            scan_image,
            formats=formats,
            try_rotate=True,
            try_downscale=True,
            try_invert=True,
        )
        for barcode in barcodes:
            text = (barcode.text or "").strip()
            if text:
                return text

    return decode_ean_upc_from_qimage(image)


def decode_ean_upc_from_image(file_path):
    """Đọc và giải mã EAN/UPC từ đường dẫn tệp ảnh."""
    image = QImage(file_path).convertToFormat(QImage.Format.Format_Grayscale8)
    if image.isNull():
        return ""
    return decode_ean_upc_from_qimage(image)


def qimage_to_grayscale_array(image):
    """Chuyển đổi QImage thành mảng numpy grayscale."""
    gray = image.convertToFormat(QImage.Format.Format_Grayscale8)
    width = gray.width()
    height = gray.height()
    bytes_per_line = gray.bytesPerLine()
    buffer = gray.bits()
    array = np.frombuffer(buffer, dtype=np.uint8).reshape((height, bytes_per_line))
    return array[:, :width].copy()


def decode_ean_upc_from_qimage(image):
    """Thuật toán giải mã EAN-13 thủ công từ QImage."""
    image = image.convertToFormat(QImage.Format.Format_Grayscale8)
    width = image.width()
    height = image.height()
    scan_rows = [
        height // 2,
        int(height * 0.45), int(height * 0.55),
        int(height * 0.40), int(height * 0.60),
    ]

    for row in scan_rows:
        bits = _row_to_bits(image, row, width)
        for candidate in _decode_from_bits(bits):
            if _is_valid_ean13(candidate):
                return candidate
            if len(candidate) == 13 and candidate.startswith("0") and _is_valid_ean13(candidate):
                return candidate[1:]
    return ""


def _row_to_bits(image, row, width):
    values = [QColor(image.pixel(x, row)).red() for x in range(width)]
    threshold = (min(values) + max(values)) // 2
    return "".join("1" if value < threshold else "0" for value in values)


def _decode_from_bits(bits):
    first = bits.find("1")
    last = bits.rfind("1")
    if first < 0 or last <= first:
        return []

    trimmed = bits[first:last + 1]
    results = []
    for total_modules in (95,):
        module_width = len(trimmed) / total_modules
        if module_width < 1:
            continue
        normalized = ""
        for i in range(total_modules):
            start = int(i * module_width)
            end = max(start + 1, int((i + 1) * module_width))
            segment = trimmed[start:end]
            normalized += "1" if segment.count("1") >= segment.count("0") else "0"
        code = _decode_ean13_bits(normalized)
        if code:
            results.append(code)
    return results


def _decode_ean13_bits(bits):
    if len(bits) != 95 or bits[:3] != "101" or bits[45:50] != "01010" or bits[-3:] != "101":
        return ""

    left_digits = []
    parity = ""
    for i in range(6):
        pattern = bits[3 + i * 7:3 + (i + 1) * 7]
        if pattern in EAN_LEFT_ODD:
            left_digits.append(EAN_LEFT_ODD[pattern])
            parity += "O"
        elif pattern in EAN_LEFT_EVEN:
            left_digits.append(EAN_LEFT_EVEN[pattern])
            parity += "E"
        else:
            return ""

    right_digits = []
    for i in range(6):
        pattern = bits[50 + i * 7:50 + (i + 1) * 7]
        if pattern not in EAN_RIGHT:
            return ""
        right_digits.append(EAN_RIGHT[pattern])

    first_digit = EAN13_PARITY.get(parity)
    if first_digit is None:
        return ""
    return first_digit + "".join(left_digits) + "".join(right_digits)


def _is_valid_ean13(code):
    if len(code) != 13 or not code.isdigit():
        return False
    total = sum(int(d) if i % 2 == 0 else int(d) * 3 for i, d in enumerate(code[:12]))
    check_digit = (10 - (total % 10)) % 10
    return check_digit == int(code[-1])
