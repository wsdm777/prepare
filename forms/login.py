from PyQt6.QtWidgets import QMessageBox, QWidget

from database.connection import get_db
from forms.main import MainWindow
from ui.login import Ui_Form as LoginForm


class LoginWindow(QWidget, LoginForm):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.loginbutton.clicked.connect(self.authorize)

    def authorize(self):
        login = self.loginlineedit.text()
        password = self.passordlineedit.text()

        if not all([login, password]):
            QMessageBox.warning(self, "Ошибка", "Введите логин и пароль")
            return

        with get_db().cursor() as cursor:
            cursor.execute(
                "SELECT * FROM users WHERE login = %s and password = %s",
                (login, password),
            )
            user = cursor.fetchone()

            if not user:
                QMessageBox.warning(self, "Ошибка", "Пользователь не найден")
                return

            cursor.execute(
                "SELECT role_name FROM roles WHERE role_id = %s", (user["role_id"])
            )

            role = cursor.fetchone()

        self.main_window = MainWindow(role["role_name"])
        self.close()
        self.main_window.show()
