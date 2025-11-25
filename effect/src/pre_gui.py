import re
import sys
import yaml

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QVBoxLayout, QPushButton, QMainWindow, QApplication, QToolBar, QMessageBox, QLineEdit
from PyQt5.QtWidgets import QInputDialog, QStatusBar, QLabel, QGridLayout, QFrame, QWidget, QGroupBox, QHBoxLayout
from PyQt5.QtCore import Qt, QTimer, QTime

from logging_file import ColoredFormatter
import logging
import logging.config
from logging import Logger

from instrument.telnet_conn_interface import TelnetConn


log = logging.getLogger(__name__)
LOG_FORM = '%(asctime)s %(name)s[%(process)d] %(filename)s %(funcName)s line: %(lineno)d -> %(levelname)s %(message)s'


class MainWindow(QMainWindow):
    def __init__(self, logging_yml, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = "..."
        self.passw = ""
        self.serial_number = None
        self.part_number = None
        self.revision = None
        self.flag = False
        self.count = 0

        # main window set
        self.setWindowTitle('Burn In')
        self.setWindowIcon(QtGui.QIcon('./icon/letter-b.png'))
        self.setGeometry(100, 100, 800, 600)

        # menu bar set
        menu_bar = self.menuBar()
        login_menu = menu_bar.addMenu("&Login")
        abort_menu = menu_bar.addMenu('&Abort')
        help_menu = menu_bar.addMenu("&Help")

        login_menu.addAction("User", lambda: self.login_pop())
        abort_menu.addAction('Exit', self.destroy)

        # toolbar
        toolbar = QToolBar("Tool")
        self.addToolBar(toolbar)

        # status bar
        self.status_bar = self.statusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Wait Lunch", 5000)

        self.user_login = QLabel(f'User Login: {self.name}')
        self.status_bar.addPermanentWidget(self.user_login)

        # button start time
        self.button_start_time = QPushButton("Start")
        self.button_start_time.setIcon(QtGui.QIcon('./icon/start.png'))
        self.button_start_time.setIconSize(QtCore.QSize(40, 40))
        self.button_start_time.setFixedSize(100, 60)
        self.button_start_time.setGeometry(QtCore.QRect(100, 500, 93, 28))
        self.button_stop_time = QPushButton("Abort")
        self.button_stop_time.setIcon(QtGui.QIcon('./icon/stop.png'))
        self.button_stop_time.setIconSize(QtCore.QSize(40, 40))
        self.button_stop_time.setFixedSize(100, 60)
        self.button_stop_time.setGeometry(QtCore.QRect(200, 500, 93, 28))
        self.button_stop_time.setEnabled(False)
        self.button_reset_time = QPushButton("Reset")
        self.button_reset_time.setFixedSize(100, 60)
        self.button_reset_time.setGeometry(QtCore.QRect(400, 500, 93, 28))
        self.button_reset_time.setEnabled(False)

        self.button_start_time.pressed.connect(self.start_seq)
        self.button_stop_time.pressed.connect(self.abort_seq)
        self.button_reset_time.pressed.connect(self.reset_time)

        # timer
        self.time_label = QLabel()
        self.time_label.setFixedHeight(50)
        self.time_label.setStyleSheet(
            "border : 1px solid black;"
            "background-color: white;"
            "border-style: outset;"
            "border-width: 1px;"
            "border-radius: 5px;"
        )
        timer = QTimer(self)
        timer.timeout.connect(self.show_time)
        timer.start(1000)

        # temp label
        self.temp_label = QLabel()
        self.temp_label.setFixedHeight(50)
        self.temp_label.setStyleSheet(
            "border : 1px solid black;"
            "background-color: white;"
            "border-style: outset;"
            "border-width: 1px;"
            "border-radius: 5px;"
        )
        timer.timeout.connect(self.show_temp)
        timer.start(1000)

        # layout --------------------------------------------------------
        _layout = QHBoxLayout()

        # layout usr
        _layout_usr = QVBoxLayout()
        _layout_usr.addWidget(self.button_start_time)
        _layout_usr.addWidget(self.button_stop_time)
        _layout_usr.addWidget(self.button_reset_time)
        _layout_usr.setAlignment(Qt.AlignLeft)
        _layout_usr.addWidget(self.time_label)
        _layout_usr.setAlignment(Qt.AlignBottom)

        # group usr
        groupbox_usr = QGroupBox("User Dialog")
        groupbox_usr.setStyleSheet(
            "border-width: 1px;"
        )
        groupbox_usr.setLayout(_layout_usr)
        groupbox_usr.setFixedWidth(200)

        groupbox_out = QGroupBox("Output Dialog")
        groupbox_out.setStyleSheet(
            "border-width: 1px;"
        )
        # logging control

        text_logger = TextLogger(logging_yml)
        text_logger.setFormatter(logging.Formatter(LOG_FORM))
        log.addHandler(text_logger)
        groupbox_out.setLayout(text_logger.layout_box)

        _layout.addWidget(groupbox_usr)
        _layout.addWidget(groupbox_out)

        _widget = QWidget()
        _widget.setLayout(_layout)
        self.setCentralWidget(_widget)

        self._seq = SequenceDefinition()
        # self.button_start_time.pressed.connect(self._seq.scan_initial)

        self.show()

    def login_pop(self):
        self.name, done1 = QInputDialog.getText(self, "Login", 'Enter your name:')
        self.passw, done2 = QInputDialog.getText(self, f"User: {self.name}", 'Enter your Password:', QLineEdit.Password)

        # alert User login
        alert = QMessageBox()
        alert.setText(f'User Login: {self.name}')
        self.user_login.setText(f'User Login: {self.name}')
        alert.exec()

    def show_time(self):
        current_time = QTime.currentTime()
        label_time = current_time.toString('hh:mm:ss')
        # showing text
        self.time_label.setText(label_time)

    def show_temp(self):
        current_temp = TelnetConn()
        current_temp.write_read_no_prompt(command='? C1\r')
        self.current_temp.setText(self.temp_label)

    def start_seq(self):
        log.error("HELLO")
        log.info("HELLO there")
        self.time_label.setStyleSheet(
            "border : 1px solid black;"
            "background-color: yellow;"
            "border-style: outset;"
            "border-width: 1px;"
            "border-radius: 5px;")
        self.button_start_time.setEnabled(False)
        self.button_stop_time.setEnabled(True)

    def abort_seq(self):
        log.debug("abort_seq")
        abort, abort_status = QInputDialog.getText(self, "Running", 'Request Abort \n'
                                                                    'Enter your name:')
        self.time_label.setStyleSheet(
            "border : 1px solid black;"
            "background-color: red;"
            "border-style: outset;"
            "border-width: 1px;"
            "border-radius: 5px;")
        self.button_start_time.setEnabled(True)
        self.button_stop_time.setEnabled(False)
        self.button_reset_time.setEnabled(True)

    def reset_time(self):
        self.time_label.setStyleSheet(
            "border : 1px solid black;"
            "background-color: white;"
            "border-style: outset;"
            "border-width: 1px;"
            "border-radius: 5px;")
        self.button_start_time.setEnabled(True)


class SequenceDefinition(QWidget):

    def showmsg(self):
        # slot
        self.label.setText("You clicked me")

    def popup_msg(self, main: str = "Question", question: str = "Ask Question", regex="SAL"):
        n = 1
        while True:
            alert, alert_status = QInputDialog.getText(self, main, question)
            if re.search(regex, alert):
                break
            n += 1
            if n == 3:
                return False
        return alert

    def scan_initial(self):
        serial_number = self.popup_msg("Serial Number", 'Please Scan Serial Number?:')
        part_number = self.popup_msg("Part Number", 'Please Scan Part Number?:')
        revision = self.popup_msg("Revision", 'Please Scan Revision Number?:')


class TextLogger(logging.Handler):
    def __init__(self, logging_yml):
        super().__init__()
        # self.group_cell = QGroupBox("Cell Contain")

        self.layout_box = QVBoxLayout()
        self.log_text = QtWidgets.QPlainTextEdit()
        self.log_text.setReadOnly(True)
        self.layout_box.addWidget(self.log_text)

        with open(logging_yml, "rt") as f:
            config = yaml.safe_load(f.read())
            logging.config.dictConfig(config)
        # self.group_cell.setLayout(_layout_cell)

    def emit(self, record):
        msg = self.format(record)
        self.log_text.appendPlainText(msg)


class TextTempQuery(QtWidgets):
    def __init__(self):
        self.time_label = QLabel()
        self.time_label.setFixedHeight(50)
        self.time_label.setStyleSheet(
            "border : 1px solid black;"
            "background-color: white;"
            "border-style: outset;"
            "border-width: 1px;"
            "border-radius: 5px;"
        )



def main(logging_set):
    app = QApplication(sys.argv)
    window = MainWindow(logging_yml=logging_set)
    sys.exit(app.exec())


if __name__ == "__main__":
    main('../logging.yml')

