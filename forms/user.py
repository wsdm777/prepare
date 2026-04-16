from PyQt6.QtWidgets import QMessageBox, QWidget

from database.connection import get_db
from ui.create_user import Ui_Form as CreateUserForm


class CreateUserWindow(QWidget, CreateUserForm):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        for role in self.get_all_roles():
            self.role_box.addItem(role["role_name"], role["role_id"])
        self.createuserbtn.clicked.connect(self.create_user)

    def get_all_roles(self):
        with get_db().cursor() as cursor:
            cursor.execute("SELECT * FROM roles")
            return cursor.fetchall()

    def create_user(self):
        login = self.loginlineedit.text()
        password = self.passwordlineedit.text()
        full_name = self.full_name_line_edit.text()
        description = self.descriptionlineedit.text()
        role_id = self.role_box.currentData()

        if not all([login, password, role_id]):
            QMessageBox.warning(
                self, "Ошибка", "Введите обязательные поля(логин пароль роль)"
            )
            return

        with get_db().cursor() as cursor:
            cursor.execute(
                """
                           INSERT INTO users(login, password, fullname, description, role_id)
                           VALUES
                           (%s, %s, %s, %s, %s)
                           """,
                (login, password, full_name, description, role_id),
            )
        self.close()
