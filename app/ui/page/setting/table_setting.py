"""
Các component phụ cho trang Setting (Cài đặt).
Bao gồm MembershipCardWidget.
"""
from PySide6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QSizePolicy, QGraphicsDropShadowEffect
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

class MembershipCardWidget(QFrame):
    """
    Thẻ hiển thị thông tin hạng thành viên.
    """
    def __init__(self, icon, name, condition, bonus, color, soft, gold=False, parent=None):
        super().__init__(parent)
        self.icon = icon
        self.name = name
        self.condition = condition
        self.bonus = bonus
        self.color = color
        self.soft = soft
        self.gold = gold
        self._setup_ui()
        self._shadow()

    def _setup_ui(self):
        self.setObjectName("tierCard")
        self.setMinimumHeight(142)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        if self.gold:
            self.setStyleSheet(
                "QFrame#tierCard {"
                "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #FFF9DD, stop:1 #FFE8A3);"
                f"border: 1px solid {self.color}; border-radius: 14px;"
                "}"
            )
        else:
            self.setStyleSheet(f"QFrame#tierCard {{ background: {self.soft}; border: 1px solid {self.color}; border-radius: 14px; }}")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(7)
        
        top = QHBoxLayout()
        icon_label = QLabel(self.icon)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFixedSize(32, 32)
        icon_label.setStyleSheet(f"background: white; color: {self.color}; border-radius: 16px; font: 900 18px 'Segoe UI';")
        name_label = QLabel(self.name)
        name_label.setStyleSheet(f"color: {self.color}; font: 900 17px 'Segoe UI';")
        
        top.addWidget(icon_label)
        top.addWidget(name_label)
        top.addStretch()
        layout.addLayout(top)
        
        layout.addWidget(self._plain_label("Tổng chi tiêu yêu cầu", "tierCaption"))
        layout.addWidget(self._plain_label(self.condition, "tierValue"))
        layout.addWidget(self._plain_label(self.bonus, "tierBonus"))

    def _plain_label(self, text, object_name):
        label = QLabel(text)
        label.setObjectName(object_name)
        return label

    def _shadow(self):
        effect = QGraphicsDropShadowEffect(self)
        effect.setBlurRadius(16)
        effect.setOffset(0, 6)
        effect.setColor(QColor(20, 115, 105, 18))
        self.setGraphicsEffect(effect)
