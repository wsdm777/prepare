from PyQt6.QtWidgets import QTableWidgetItem, QWidget

from database.connection import get_db
from ui.main import Ui_Form as MainForm


class MainWindow(QWidget, MainForm):
    def __init__(self, role):
        super().__init__()
        self.setupUi(self)
        self.rolelabel.setText(role)
        self.authorizebutton.clicked.connect(self.back_to_login)
        self.updateuserbtn.clicked.connect(self.load_users)
        self.adduserbtn.clicked.connect(self.add_user)

    def back_to_login(self):
        from forms.login import LoginWindow

        self.login_wnd = LoginWindow()
        self.login_wnd.show()
        self.close()

    def load_users(self):
        with get_db().cursor() as cursor:
            cursor.execute("""
                           SELECT * FROM users
                           """)
            users = cursor.fetchall()

        self.usertable.setColumnCount(5)
        self.usertable.setRowCount(len(users))
        for i, user in enumerate(users):
            self.usertable.setItem(i, 0, QTableWidgetItem(str(user["user_id"])))
            self.usertable.setItem(i, 1, QTableWidgetItem(str(user["login"])))
            self.usertable.setItem(i, 2, QTableWidgetItem(str(user["fullname"])))
            self.usertable.setItem(i, 3, QTableWidgetItem(str(user["description"])))
            self.usertable.setItem(
                i,
                4,
                QTableWidgetItem(str(self.get_role_name(user["role_id"])["role_name"])),
            )

    def get_role_name(self, role_id):
        with get_db().cursor() as cursor:
            cursor.execute(
                """
                           SELECT *
                           FROM roles
                           WHERE role_id = %s
                           """,
                (role_id,),
            )
            return cursor.fetchone()

    def add_user(self):
        from forms.user import CreateUserWindow

        self.wind = CreateUserWindow()
        self.wind.show()
