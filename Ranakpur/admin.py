from PyQt5.QtWidgets import (QApplication,
                             QWidget,
                             QLabel,
                             QLineEdit,
                             QCheckBox,
                             QPushButton,
                             QVBoxLayout,
                             QHBoxLayout,
                             QComboBox,
                             QFrame,
                             QMainWindow,
                             QTableWidget,
                             QTableView,
                             QMessageBox,
                             QRadioButton,
                             QHeaderView,
                             QAction,
                             QMenu,
                             QHeaderView,
                             QStackedWidget,
                             QStyledItemDelegate,
                             QDateEdit
                             )

from PyQt5.QtCore import Qt ,QDate , pyqtSignal , QItemSelectionModel
from PyQt5.QtGui import (QFont,
                         QStandardItemModel, 
                         QStandardItem,
                         QBrush,
                         QColor,
                         )

from PyQt5.QtSql import QSqlTableModel , QSqlDatabase , QSqlQuery
from datetime import date,datetime
import json ,sys ,os
from pathlib import Path
from Stock.stock import Bill , Detail
from Stock.db import Db_Manager

class Admin(QMainWindow):

    home = pyqtSignal()
    def __init__(self):
        super().__init__()
        if self.init_db() is False:
            sys.exit(1)
        self.create_menu_bar()
        self.set_layout()
        self.setStyleSheet("""QHeaderView::section {
                            background-color: #2C3E50;
                            color: #FFFFFF;
                            font-weight: bold;
                            padding: 6px;
                            border: 1px solid #1A252F;
                        }""")
        self.showMaximized()

    def create_menu_bar(self):
        """Generates a native menu bar at the top of the QMainWindow."""
        # 1. Create the main menu bar manager object hook
        menu_bar = self.menuBar()
        menu_bar.setStyleSheet("""
            QMenuBar {
                background-color:#c2c9cc
            }
            QMenuBar::item {
                padding-left: 15px;
                padding-right: 15px;
                padding-top: 5px;
                padding-bottom: 5px;
            }
            QMenuBar::item:selected {
                background-color: #e0e0e0; 
            }
        """)
        # 2. Add top-level menu categories
        home_menu = menu_bar.addMenu('&Home')
        file_menu = menu_bar.addMenu('&File')
        detail_menu =menu_bar.addMenu('&Details')
        search_menu = menu_bar.addMenu('&Search')
        update_menu = menu_bar.addMenu('&Update')
        add_menu = menu_bar.addMenu('&Add')
        remove_menu = menu_bar.addMenu('&Remove')
        vyapari_menu = menu_bar.addMenu('&Vyapari')
        karagir_menu = menu_bar.addMenu('&Karagir')
        exit_menu = menu_bar.addMenu('&Exit')

        # 3. Create clickable Actions for the 'File' menu
        # Using & before a letter creates a quick keyboard Alt shortcut (e.g., Alt+F)

        h_action = QAction('&Home',self)
        h_action.triggered.connect(self.home_function)
        home_menu.addAction(h_action)

        c_r_menu = QMenu('&Customer Record',self)
        c_r_action = QAction('&Gold Purchase',self)
        c_r_action.setShortcut('Ctrl+R')                           
        c_r_action.triggered.connect(self.customer_record_function)  

        c_r_s_action  = QAction('& Gold Sell',self)
        c_r_s_action.setShortcut('Ctrl+Y')
        c_r_s_action.triggered.connect(self.customer_record_function)

        c_r_si_action = QAction('&Silver Purchase',self)
        c_r_si_action.triggered.connect(self.customer_record_function)

        c_r_si_s_action = QAction('&Silver Sell',self)
        c_r_si_s_action.triggered.connect(self.customer_record_function)

        gst_g_action = QAction('&Gold GST',self)
        gst_g_action.triggered.connect(self.customer_record_function)

        gst_s_action = QAction('&Silver GST',self)
        gst_s_action.triggered.connect(self.customer_record_function)

        c_r_menu.addAction(c_r_action)
        c_r_menu.addSeparator()
        c_r_menu.addAction(c_r_s_action)
        c_r_menu.addSeparator()    
        c_r_menu.addAction(c_r_si_action)
        c_r_menu.addSeparator()
        c_r_menu.addAction(c_r_si_s_action)
        c_r_menu.addSeparator()
        c_r_menu.addAction(gst_g_action)
        c_r_menu.addSeparator()
        c_r_menu.addAction(gst_s_action)

        g_b_d_action = QAction('&Gold purchase detail',self)
        g_b_d_action.triggered.connect(self.customer_record_function)

        g_s_d_action = QAction('&Gold sell detail',self)
        g_s_d_action.triggered.connect(self.customer_record_function)

        s_b_d_action = QAction('&Silver purchase detail',self)
        s_b_d_action.triggered.connect(self.customer_record_function)

        s_s_d_action = QAction('&Silver sell detail',self)
        s_s_d_action.triggered.connect(self.customer_record_function)

        detail_menu.addAction(g_b_d_action)
        detail_menu.addSeparator()
        detail_menu.addAction(g_s_d_action)
        detail_menu.addSeparator()
        detail_menu.addAction(s_b_d_action)
        detail_menu.addSeparator()
        detail_menu.addAction(s_s_d_action)

        s_r_action = QAction('&Stock Record', self)
        s_r_action.setShortcut('Ctrl+E')
        s_r_action.triggered.connect(self.stock_record_function)                    

        # Append choices to the File dropdown column list
        file_menu.addMenu(c_r_menu)
        file_menu.addSeparator() # Visual dividing line decoration spacer
        file_menu.addAction(s_r_action)


        # 4. Create actions for the 'Search' menu

        gst_action = QAction('&GST', self)
        gst_action.triggered.connect(self.search_function)

        bill_action = QAction('&Customer',self)
        bill_action.triggered.connect(self.search_function)

        search_menu.addAction(gst_action)
        search_menu.addSeparator()
        search_menu.addAction(bill_action)

        gold_rate = QAction('&Gold Rate',self)
        gold_rate.setShortcut('Ctrl+G')
        gold_rate.triggered.connect(self.gold_rate_function)
        silver_rate = QAction('&Silver Rate',self)
        silver_rate.setShortcut('Ctrl+F')
        silver_rate.triggered.connect(self.silver_rate_function)
        shop_details = QAction('&Shop details',self)
        shop_details.triggered.connect(self.shop_details_function)

        update_menu.addAction(gold_rate)
        update_menu.addSeparator()
        update_menu.addAction(silver_rate)
        update_menu.addSeparator()
        update_menu.addAction(shop_details)

        add_p_d = QAction('&New Product',self)
        add_p_d.triggered.connect(self.add_product_function)

        add_menu.addAction(add_p_d)

        remove_p_d = QAction('&Remove Product',self) 
        remove_p_d.triggered.connect(self.remove_product_function)

        remove_menu.addAction(remove_p_d)

        enter_b_action = QAction('&Beneficiary',self)
        enter_b_action.triggered.connect(self.vyapari_list_function)
        add_b_action = QAction('&Add Beneficiary',self)
        add_b_action.triggered.connect(self.add_vyapari_function)
        lot_menu = QMenu("&Lot",self)
        lot_action = QAction("&Add Lot",self)
        lot_action.triggered.connect(self.add_lot_function)
        search_lot = QAction('&Search Lot',self)
        search_lot.triggered.connect(self.search_lot_function)
        update_lot = QAction('&Update Lot',self)
        update_lot.triggered.connect(self.add_lot_function)
        remove_lot = QAction('&Remove Lot',self)
        remove_lot.triggered.connect(self.delete_lot_function)

        lot_menu.addAction(lot_action)
        lot_menu.addSeparator()
        lot_menu.addAction(search_lot)
        lot_menu.addSeparator()
        lot_menu.addAction(update_lot)
        lot_menu.addSeparator()
        lot_menu.addAction(remove_lot)

        vyapari_menu.addAction(enter_b_action)
        vyapari_menu.addSeparator()
        vyapari_menu.addAction(add_b_action)
        vyapari_menu.addSeparator()
        vyapari_menu.addMenu(lot_menu)

        enter_k_action = QAction('&Beneficiary',self)
        enter_k_action.triggered.connect(self.karagir_list_function)
        add_k_action = QAction('&Add Beneficiary',self)
        add_k_action.triggered.connect(self.add_karagir_function)
        dhadi_action = QAction('&Dhadi',self)
        dhadi_action.triggered.connect(self.add_dhadi_function)
        dhadi_status_action = QAction('&Dhadi Status',self)
        dhadi_status_action.triggered.connect(self.status_function)
        update_status_action = QAction('&Update Status',self)
        update_status_action.triggered.connect(self.update_status_function)

        karagir_menu.addAction(enter_k_action)
        karagir_menu.addSeparator()
        karagir_menu.addAction(add_k_action)
        karagir_menu.addSeparator()
        karagir_menu.addAction(dhadi_action)
        karagir_menu.addSeparator()
        karagir_menu.addAction(dhadi_status_action)
        karagir_menu.addSeparator()
        karagir_menu.addAction(update_status_action)

        exit_action = QAction('&Exit',self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close_win)

        exit_menu.addAction(exit_action)


    # ---------------- EVENT LISTENERS FOR THE MENU OPTIONS --------------------------------

    #--------------------------------Search for gst & customer bill-------------------------------------------

    def search_table_function(self):
        frame = self.stack_.currentWidget()
        c = self.category.currentText()
        c1 = self.cat.currentText()
        m = QSqlTableModel()
        m.clear()
        self.item = self.search_.currentText()
        center_item = AlignedItem(Qt.AlignmentFlag.AlignCenter)
        if frame is self.frame5:
            a = self.name.text().strip().lower().replace("'","''")
            b = self.billno.text().strip()
            if b != '' :
                b = int(b)
            d = self.datee.date().toString('dd-MM-yyyy')
            if c == 'Gold':
                m.setTable('buy')
                field = m.fieldIndex('bill_no')
                m.setSort(field,Qt.DescendingOrder)
            else:
                m.setTable('buy_silver')
                field = m.fieldIndex('bill_no')
                m.setSort(field,Qt.DescendingOrder)
            m.select()
            self.result_table.setModel(m)
            self.result_table.setItemDelegate(center_item)
            if self.item == 'Name' or self.item == 'name':
                m.setFilter(f"LOWER(name) LIKE '%{a}%'")
            elif self.item == 'Bill number' or self.item == 'Bill number' or self.item == 'billno':
                m.setFilter(f"bill_no LIKE '%{b}%'")
            elif self.item == 'Date' or self.item == 'date':
                m.setFilter(f"date LIKE '%{d}%'")
            else:
                return
            m.select()
        elif frame is self.frame6:
            a = self.start_date.date().toString('yyyy-MM-dd')
            b = self.end_date.date().toString('yyyy-MM-dd')
            if c1 == 'Gold':
                m.setTable('gst_gold')
            else:
                m.setTable('gst_silver')
            field = m.fieldIndex('bill_no')
            m.setSort(field,Qt.DescendingOrder)
            m.select()
            self.result_t.setModel(m)
            self.result_t.setItemDelegate(center_item)
            expression = "substr(date,7,4)|| '-' ||substr(date,4,2)|| '-' ||substr(date,1,2)"
            m.setFilter(f"{expression} BETWEEN '{a}' AND '{b}'")
            m.select()          
        else:
            return
        
    def refresh_function(self):
        self.search_reset_function()
        self.result_table.setModel(None)
        self.result_t.setModel(None)

    def search_reset_function(self):
        current_widget = self.stack_.currentWidget()
        if current_widget == self.frame5:
            self.category.setCurrentIndex(0)
            self.search_.setCurrentIndex(-1)
            self.name_label.hide()
            self.name.clear()
            self.name.hide()
            self.billno_label.hide()
            self.billno.clear()
            self.billno.hide()
            self.datee.setDate(self.temp_date)
            self.date_label.hide()
            self.datee.hide()
        else:
            self.cat.setCurrentIndex(0)
            self.start_date.setDate(self.temp_date)
            self.end_date.setDate(self.temp_date)

    def home_function(self):
        self.home.emit()
    
    def customer_record_function(self):
        category = None
        category = self.sender()
        t = QTableView()
        t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        m = QSqlTableModel()
        m.clear()
        center_item = AlignedItem(Qt.AlignmentFlag.AlignCenter)
        if category is not None:
            name = category.text()
            req = name[1:]
        else:
            return
        d = Detail()
        if req == 'Gold Purchase':
            m = d.show_table('buy')  
        elif req == 'Gold Sell':
            m = d.show_table('sell')
        elif req == 'Silver Purchase':
            m = d.show_table('buy_silver')
        elif req == 'Silver Sell':
            m = d.show_table('sell_silver')
        elif req == 'Gold purchase detail':
            m = d.show_table('buy_detail')
        elif req == 'Gold sell detail':
            m = d.show_table('sell_detail')
        elif req == 'Silver purchase detail':
            m = d.show_table('buy_silver_detail')
        elif req == 'Silver sell detail':
            m =d.show_table('sell_silver_detail')
        elif req == 'Gold GST':
            m = d.show_table('gst_gold')
        elif req == 'Silver GST':
            m = d.show_table('gst_silver')
        field = m.fieldIndex('bill_no')
        m.setSort(field,Qt.DescendingOrder) 
        t.setModel(m)
        t.setItemDelegate(center_item)
        self.stack_.addWidget(t)
        self.stack_.setCurrentWidget(t)

    def stock_record_function(self):
        self.stack_.setCurrentWidget(self.frame4)

    def search_function(self):
        temp = None
        temp = self.sender()
        text = temp.text()
        req = text[1:]
        m = QSqlTableModel()
        m.select()
        m.clear()
        self.result_table.setModel(m)
        if req == 'Customer':
            self.stack_.setCurrentWidget(self.frame5)
        else:
            self.stack_.setCurrentWidget(self.frame6)

    #------------------------Combobox event slot---------------------------------------------------

    def show_search_list(self):
        self.item = ''
        select_item = self.search_.currentText()
        self.item = select_item
        if select_item == 'Name' or select_item == 'name':
            self.name.show()
            self.name_label.show()
            self.billno.hide()
            self.billno_label.hide()
            self.date_label.hide()
            self.datee.hide()
        elif select_item == 'Bill number' or select_item == 'bill number' or select_item == 'billno':
            self.billno_label.show()
            self.billno.show()
            self.name_label.hide()
            self.name.hide()
            self.date_label.hide()
            self.datee.hide()
        elif select_item == 'Date' or select_item == 'date':
            self.date_label.show()
            self.datee.show()
            self.name.hide()
            self.name_label.hide()
            self.billno.hide()
            self.billno_label.hide()
        else:
            self.name_label.hide()
            self.name.hide()
            self.date_label.hide()
            self.datee.hide()
            self.billno_label.hide()
            self.billno.hide()

    def validate_text(self,value):

        if not value:
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Warning)
            msg.setWindowTitle('Null Value')
            msg.setText("Enter Gold Rate")
            msg.setStandardButtons(QMessageBox.Ok)
            msg.exec_()
            return False
        else:
            try:
                int_try = int(value)
                return True
            except ValueError:
                self.show_warning("Invalid number entered")
                return False

    def success_msg(self,t):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle('Success')
        msg.setText(f"Successfully updated {t}")
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()

    def show_warning(self,t):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle('Invalid')
        msg.setText(t)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()

    def gold_rate_function(self):
        self.stack_.setCurrentWidget(self.frame1)
        data = self.load_config()
        self.curr_g_r.setText(data.get('Gold_Rate'))

    def update_g_r_function(self):
        if self.validate_text(self.g_r_.text()):
            data = self.load_config()
            data['Gold_Rate'] = self.g_r_.text()
            self.write_config(data)
            self.success_msg('Gold Rate')
            return True

    def silver_rate_function(self):
        self.stack_.setCurrentWidget(self.frame2)
        data = self.load_config()
        self.curr_s_r.setText(data.get('Silver_Rate'))

    def update_s_r_function(self):
        if self.validate_text(self.s_r_.text()):
            data = self.load_config()
            data['Silver_Rate'] = self.s_r_.text()
            self.write_config(data)
            self.success_msg('Silver Rate')
            return True

    def clear_fields(self):
        self.g_r_.clear()
        self.s_r_.clear()
        self.curr_g_r.setText('')
        self.curr_s_r.setText('')

    def shop_details_function(self):
        pass

    def add_product_function(self):
        a_widget = Bill()
        a_widget.d_btn.hide()
        self.stack_.addWidget(a_widget)
        self.stack_.setCurrentWidget(a_widget)

    def remove_product_function(self):
        r_widget = Bill()
        r_widget.a_btn.hide()
        self.stack_.addWidget(r_widget)
        self.stack_.setCurrentWidget(r_widget)

    #--------------------------------------Vyapari functions----------------------------------------------

    def vyapari_list_function(self):
        d = Detail()
        self.m7 = QSqlTableModel()
        self.temp_t = QTableView()
        self.s7 = QComboBox()
        self.s7.addItems(['','Name','Firm'])
        self.s7.setEditable(True)
        self.s7.currentTextChanged.connect(self.label_change)
        self.s7_label = QLabel('Search by :')
        s7_l = QHBoxLayout()
        s7_l.addWidget(self.s7_label,stretch=30)
        s7_l.addWidget(self.s7,stretch=70),
        box_l = QHBoxLayout()
        self.ss_label = QLabel('')
        self.ss_label.hide()
        self.ss = QLineEdit()
        self.ss.hide()
        box_l.addWidget(self.ss_label,stretch=30)
        box_l.addWidget(self.ss,stretch=70)
        btn_l =QHBoxLayout()
        self.search7 = QPushButton('Search')
        self.search7.clicked.connect(self.search_vyapari_function)
        self.reset7 = QPushButton('Reset')
        self.reset7.clicked.connect(self.reset7_function)
        btn_l.addWidget(self.search7)
        btn_l.addWidget(self.reset7)
        final = QVBoxLayout()
        final.addLayout(s7_l)
        final.addLayout(box_l)
        final.addLayout(btn_l)
        self.temp_t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        center = AlignedItem(Qt.AlignmentFlag.AlignCenter)
        self.temp_t.setItemDelegate(center)
        self.m7 = d.show_table('vyapari')
        self.m7.select()
        self.temp_t.setModel(self.m7)
        final.addWidget(self.temp_t)
        self.frame7.setLayout(final)
        self.stack_.addWidget(self.frame7)
        self.stack_.setCurrentWidget(self.frame7)

    def add_vyapari_function(self):
        self.reset_vyapari_detail()
        self.stack_.setCurrentWidget(self.frame8)

    def add_vyapari_detail(self):
        a = self.f8.text().strip()
        b = self.n8.text().strip()
        c = self.a8.text().strip()
        d = self.c8.text().strip()
        e = self.g8.text().strip()
        f = self.b8.text().strip()
        g = self.b8_b.text().strip()
        h = self.ifsc8.text().strip()
        i = self.ac8.text().strip()
        j = self.cat8.currentText()

        if a == '' and b == '' and c == '' and d == '' and e == '' and f == '' and g == '' and h == '' and i == '':
            self.show_warning("Nothing to add")
            return
        else:
            self.d.insert_into_vyapari(a,b,c,d,e,f,g,h,i,j)
            self.success_msg("Vyapari")
            self.reset_vyapari_detail()

    def reset_vyapari_detail(self):
        self.f8.clear()
        self.n8.clear()
        self.a8.clear()
        self.c8.clear()
        self.g8.clear()
        self.b8.clear()
        self.b8_b.clear()
        self.ifsc8.clear()
        self.ac8.clear()
        self.cat8.setCurrentIndex(0)

    def add_lot_function(self):
        btn = self.sender()
        btn_text = btn.text()
        btn_text = btn_text.replace('&','').strip()              #for QAction object text 
        m = QSqlTableModel()
        m.setTable('lot')
        m.select()
        self.table9.setModel(m)
        success = False
        if btn_text == 'Add Lot':
            self.searchby9_label.hide()
            self.searchby9.hide()
            self.t9_label.show()
            self.t9.show()
            self.n9_label.show()
            self.n9.show()
            self.i9_label.show()
            self.i9.show()
            self.cat9_label.show()
            self.cat9.show()
            self.w9_label.show()
            self.w9.show()
            self.l9_label.show()
            self.l9.show()
            self.net9_label.show()
            self.net9.show()
            self.m9_label.show()
            self.m9.show()
            self.wastage9_label.show()
            self.wastage9.show()
            self.h9_label.show()
            self.h9.show()
            self.clas9_label.show()
            self.clas9.show()
            self.d9_label.show()
            self.d9.show()
            self.r9_label.show()
            self.r9.show()
            self.s9_label.show()
            self.s9.show()
            self.add9.show()
            self.update9.show()
            self.reset9.show()
            self.delete9.hide()
            self.search9.hide()
        elif btn_text == 'Update Lot':
            self.searchby9_label.hide()
            self.searchby9.hide()
            self.t9_label.show()
            self.t9.show()
            self.n9_label.hide()
            self.n9.hide()
            self.i9_label.hide()
            self.i9.hide()
            self.cat9_label.hide()
            self.cat9.hide()
            self.w9_label.hide()
            self.w9.hide()
            self.l9_label.hide()
            self.l9.hide()
            self.net9_label.hide()
            self.net9.hide()
            self.m9_label.hide()
            self.m9.hide()
            self.wastage9_label.hide()
            self.wastage9.hide()
            self.h9_label.hide()
            self.h9.hide()
            self.clas9_label.show()
            self.clas9.show()
            self.d9_label.hide()
            self.d9.hide()
            self.r9_label.show()
            self.r9.show()
            self.s9_label.show()
            self.s9.show()
            self.add9.hide()
            self.update9.show()
            self.reset9.show()
            self.delete9.hide()
            self.search9.hide()
            self.t9.setReadOnly(False)
            self.t9.setPlaceholderText(' First Search For Token number from "Search Lot" in menu')
        else:
            pass
        self.stack_.setCurrentWidget(self.frame9)
        if btn_text == 'UPDATE':
            token = self.t9.text()
            if token == '' or not token.isdigit():
                self.show_warning('Empty Token/Incorrect Pattern')
                return
            else:
                token = int (token)
                m1=self.table9.model()
                if m1 is not None:
                    m1.select()
                    count = m1.rowCount()
                    for r in range(count):
                        check_value = m1.index(r,0).data()
                        if token == check_value:
                            success = True
                            i = m1.index(r,0)
                            """ a = self.n9.text().strip()
                            b = self.i9.text().strip()
                            c = self.cat9.currentText()
                            d = self.w9.text().strip()
                            e = self.l9.text().strip()
                            f = self.net9.text().strip()
                            g = self.m9.text().strip()
                            h = self.wastage9.text().strip()
                            i = self.h9.text().strip()"""
                            j = self.clas9.currentText()
                            """k = self.d9.text()"""
                            l = self.r9.text().strip() 
                            n = self.s9.currentText()
                            if self.d.update_lot_table(token,j,l,n) :
                                self.success_msg('Lot Table')
                                new_model  = QSqlTableModel()
                                new_model.setTable('lot')
                                new_model.select()
                                self.table9.setModel(new_model)
                                s_m = self.table9.selectionModel()
                                s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                                self.table9.scrollTo(i)
                            else:
                                self.show_warning('Not able to update')  
                    if not success :
                        self.show_warning('Token is not in database')
                else:
                    self.show_warning('Model not Selected')

    def search_vyapari_function(self):
        found=False
        self.temp_t.clearSelection()
        a = self.s7.currentText()
        if a == 'Name':
            b = self.ss.text().strip().lower()
            if b == '':
                self.validate_text("Enter value to search")
                return
            else:
                for r in range(self.m7.rowCount()):
                    c = str(self.m7.index(r,1).data())
                    c = c.lower()
                    if b in c:
                        i = self.m7.index(r,0)
                        s_m = self.temp_t.selectionModel()
                        s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                        self.temp_t.scrollTo(i)
                        found=True
        else:
            b = self.ss.text().strip().lower()
            if b == '':
                self.validate_text("Enter value to search")
                return
            else:
                for r in range(self.m7.rowCount()):
                    c = str(self.m7.index(r,0).data())
                    c = c.lower()
                    if b in c:
                        i = self.m7.index(r,0)
                        s_m = self.temp_t.selectionModel()
                        s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                        self.temp_t.scrollTo(i)
                        found=True
        if found is False:
            self.show_warning("Searched item is not in the list")


    def reset7_function(self):
        self.temp_t.clearSelection()
        self.ss.clear()
        self.ss.hide()
        self.ss_label.hide()
        self.s7.setCurrentIndex(0)

    def label_change(self):
        a = self.s7.currentText()
        a = a if a else self.s7.setCurrentIndex(1)
        a = self.s7.currentText()
        self.ss_label.setText(a)
        self.ss_label.show()
        self.ss.show()

    def update_hisab(self):
        a = self.m9.text().strip()
        b = self.wastage9.text().strip()
        if a == '':
            self.show_warning('Enter Melting section')
            return
        if b == '':
            self.show_warning('Enter Wastage section')
            return
        a = float(a)
        b = float(b)
        self.h9.setText(str(a+b))

    def update_netweight(self):
        a = self.w9.text().strip()
        b = self.l9.text().strip()
        if a == '':
            self.show_warning('Enter the Weight')
            return
        a = float(a)
        b = float(b) if b else 0
        self.net9.setText(str(a-b))

    def a_lot_function(self):
        data = self.load_config()
        token_data = data.get('Lot_Token')
        a = self.n9.text().strip()
        b = self.i9.text().strip()
        c = self.cat9.currentText()
        d = self.w9.text().strip()
        e = self.l9.text().strip()
        f = self.net9.text().strip()
        g = self.m9.text().strip()
        h = self.wastage9.text().strip()
        i = self.h9.text().strip()
        j = self.clas9.currentText()
        k = self.d9.text()
        l = self.r9.text().strip()
        m = self.s9.currentText()
        check = ( a == '' and 
                 b == '' and
                 d == '' and
                 e == '' and
                 f == '' and
                 g == '' and
                 h == '' and
                 i == '' and
                 l == '')
        if check:
            self.show_warning('Enter all fields')
        else:
            if self.d.insert_into_lot(token_data,a,b,c,d,e,f,g,h,i,j,k,l,m):
                token_data+=1
                data['Lot_Token'] = token_data
                self.write_config(data)
                self.success_msg('Lot')
                detail = Detail()
                model = detail.show_table('lot')
                model.select()
                self.table9.setModel(model)
                self.t9.setText(token_data)
            else:
                self.show_warning('Issue during database operation')

    def update_lot_function(self):
        self.stack_.setCurrentWidget(self.frame9)

    def delete_lot_function(self):
        btn = self.sender()
        btn_text = btn.text()
        btn_text = btn_text.replace('&','').strip()
        success = False
        m = QSqlTableModel()
        m.setTable('lot')
        m.select()
        self.table9.setModel(m)
        if btn_text == 'Remove Lot':
            self.hide_widget()
            self.t9.show()
            self.t9_label.show()
            self.t9.setReadOnly(False)
            self.delete9.show()
            self.add9.hide()
            self.search9.hide()
            self.update9.hide()
            self.stack_.setCurrentWidget(self.frame9)
        elif btn_text == 'DELETE':
            token = self.t9.text().strip()
            if token == '' or not token.isdigit():
                self.show_warning('Empty Token')
            else:
                token = int(token)
                for r in range(m.rowCount()):
                    check_value = m.index(r,0).data()
                    if token == check_value:
                        if self.d.delete_lot_from_table(token):
                            update_model = QSqlTableModel()
                            update_model.setTable('lot')
                            update_model.select()
                            self.table9.setModel(update_model)
                            s_m = self.table9.selectionModel()
                            i = m.index(0,0)
                            s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                            self.table9.scrollTo(i)
                            success = True
                        else:
                            self.show_warning('Not able to delete')
                            return
                if not success :
                    self.show_warning('Token not in Database')
                else:
                    self.success_msg('Entry deleted')



    def search_lot_function(self):
        self.stack_.setCurrentWidget(self.frame9)
        identify = None
        identify = self.sender()
        i_text = identify.text()
        self.t9.setReadOnly(False)
        m = QSqlTableModel()
        m.setTable('lot')
        m.select()
        self.table9.setModel(m)
        s_m = self.table9.selectionModel()
        self.searchby9_label.show()
        self.searchby9.show()
        self.add9.hide()
        self.update9.hide()
        self.delete9.hide()
        self.search9.show()
        self.hide_widget()
        if i_text == 'SEARCH':
            count = 0 
            a = self.t9.text().strip()
            b = self.n9.text().strip().lower()
            c = self.d9.date().toString('dd-MM-yyyy')
            d = self.searchby9.currentText()
            if d == 'Token':
                if a == '':
                    self.show_warning('Empty Token')
                else:
                    a = int(a)
                    for r in range(m.rowCount()):
                        t = m.index(r,0).data()
                        if a == t:
                            i = m.index(r,0)
                            s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                            self.table9.scrollTo(i)
                            count = 1
                            return
                    if count == 0:
                        self.show_warning('Token not in the Database')
            elif d == 'Name':
                if b == '':
                    self.show_warning('Empty Name')
                else:
                    b = b.lower()
                    for r in range(m.rowCount()):
                        t = str(m.index(r,1).data())
                        t = t.lower()
                        if b in t:
                            i = m.index(r,0)
                            s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                            self.table9.scrollTo(i)
                            count = 1
                            return
                    if count == 0:
                        self.show_warning('Name not in Database')
            elif d == 'Date':
                #expression = "substr(date,7,4)|| '-' ||substr(date,4,2)|| '-' ||substr(date,1,2)"
                for r in range(m.rowCount()):
                    t = m.index(r,11).data()
                    if c == t:
                        i = m.index(r,0)
                        s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                        self.table9.scrollTo(i)
                        count = 1
                if count == 0:
                    self.show_warning('Date not in Database')


    def reset_lot_function(self):
        btn_ = self.sender()
        btn_text = btn_.text()
        self.n9.clear()
        self.i9.clear()
        self.cat9.setCurrentIndex(0)
        self.w9.clear()
        self.l9.clear()
        self.net9.clear()
        self.m9.clear()
        self.wastage9.clear()
        self.h9.clear()
        self.clas9.setCurrentIndex(0)
        self.d9.setDate(self.temp_date)
        self.r9.clear()
        self.s9.setCurrentIndex(0)
        self.searchby9.setCurrentIndex(0)
        self.table9.clearSelection()

    def show_searchby_function(self):
        a = self.searchby9.currentText()
        if a == 'Token':
            self.t9_label.show()
            self.t9.show()
            self.d9_label.hide()
            self.d9.hide()
            self.n9_label.hide()
            self.n9.hide()
        elif a == 'Name':
            self.n9_label.show()
            self.n9.show()
            self.t9_label.hide()
            self.t9.hide()
            self.d9_label.hide()
            self.d9.hide()
        elif a == 'Date':
            self.d9_label.show()
            self.d9.show()
            self.t9_label.hide()
            self.t9.hide()
            self.n9_label.hide()
            self.n9.hide()

    def hide_widget(self):
        self.t9_label.hide()
        self.t9.hide()
        self.n9_label.hide()
        self.n9.hide()
        self.i9_label.hide()
        self.i9.hide()
        self.cat9_label.hide()
        self.cat9.hide()
        self.w9_label.hide()
        self.w9.hide()
        self.l9_label.hide()
        self.l9.hide()
        self.net9_label.hide()
        self.net9.hide()
        self.m9_label.hide()
        self.m9.hide()
        self.wastage9_label.hide()
        self.wastage9.hide()
        self.h9_label.hide()
        self.h9.hide()
        self.clas9_label.hide()
        self.clas9.hide()
        self.d9_label.hide()
        self.d9.hide()
        self.r9_label.hide()
        self.r9.hide()
        self.s9_label.hide()
        self.s9.hide()

    #------------------------------------------Karagir functions---------------------------------------------

    def karagir_list_function(self):
        self.stack_.setCurrentWidget(self.frame12)

    def search_karagir_function(self):
        model = self.table12.model()
        success = False
        if model is None:
            self.show_warning('Table is empty')
        else:
            a = self.n12.text().strip()
            if a == '' :
                self.show_warning('Enter Name')
                return
            else:
                a = a.lower()
                for r in range(model.rowCount()):
                    check = str(model.index(r,1).data()).lower()
                    if a in check or a == check:
                        i = model.index(r,1)
                        s_m = self.table12.selectionModel()
                        s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                        self.table12.scrollTo(i)
                        success = True
                if not success:
                    self.show_warning('No such name in list')


    def reset_karagir_table_function(self):
        self.n12.clear()
        self.table9.clearSelection()
        self.table12.scrollToTop()


    def add_karagir_function(self):
        w = self.sender()
        text = w.text()
        m = QSqlTableModel()
        m.setTable('karagir')
        m.setSort(0,Qt.DescendingOrder)
        if text == 'ADD':
            a = self.f10.text().strip()
            b = self.n10.text().strip()
            c = self.a10.text().strip()
            d = self.c10.text().strip()
            e = self.g10.text().strip()
            f = self.bank10.text().strip()
            g = self.branch10.text().strip()
            h = self.ifsc10.text().strip()
            i = self.ac10.text().strip()
            if i =='':
                i = '0'
            if d == '':
                d = '0'
            j = self.cat10.currentText()
            if self.d.insert_into_karagir(a,b,c,d,e,f,g,h,i,j):
                self.success_msg('Karagir')
            else:
                self.show_warning('Not added Karagir')
        m.select()
        self.table10.setModel(m)
        self.stack_.setCurrentWidget(self.frame10)

    def reset_karagir_function(self):
        self.f10.clear()
        self.n10.clear()
        self.c10.clear()
        self.cat10.setCurrentIndex(0)
        self.bank10.clear()
        self.branch10.clear()
        self.ifsc10.clear()
        self.g10.clear()
        self.a10.clear()
        self.ac10.clear()
        self.table10.clearSelection()

    def add_dhadi_function(self):
        data = self.load_config()
        token = data.get('Dhadi_Token')
        self.t11.setText(str(token))
        m = QSqlTableModel()
        m.setTable('dhadi')
        m.setSort(0,Qt.DescendingOrder)
        m.select()
        self.table11.setModel(m)
        self.stack_.setCurrentWidget(self.frame11)

    def dhadi_weight_function(self):
        a = self.dh11.text().strip()
        b = self.l12.text().strip()
        if a == '':
            self.show_warning('First Enter Weight')
        else :
            a = float(a)
            b = float(b)
            c = a-b
            self.net12.setText(str(c))

    def a_dhadi_function(self):
        btn = self.sender()
        btn_txt = btn.text()
        a = self.t11.text().strip()
        b = self.n11.text().strip()
        c = self.i11.text().strip()
        d = self.w11.text().strip()
        e = self.l11.text().strip()                #disable while giving dhadi to karagir
        f = self.net11.text().strip()
        g = self.cat11.currentText()
        h = self.m11.text().strip()
        i = self.cla11.currentText()
        #j = self.dh11.text().strip()
        k = self.i_d11.text()
        #l = self.e_d11.text()
        m = self.s11.currentText()
        n = self.r11.text()
        if btn_txt == 'ADD':
            condition = (
                         b == '' and
                         c == '' and
                         d == '' and
                         f == '' and
                         h == '' and
                         n == '')
            if condition :
                self.show_warning('Empty Fields')
            else:
                a = int(a) if a else 0
                d = float(d) if d else 0.0
                e = float(e) if e else 0.0
                f = float(f) if f else 0.0
                h = float(h) if h else 0.0
                if self.d.insert_into_dhadi(a,b,c,d,e,f,g,h,i,k,m,n):
                    a+=1
                    data = self.load_config()
                    data['Dhadi_Token'] = a
                    self.write_config(data)
                    self.success_msg('Dhadi')
                    self.add_dhadi_function()
                else:
                    self.show_warning("Problem in adding Dhadi")

    def s_dhadi_function(self):
        btn = self.sender()
        btn_txt = btn.text()
        a = self.t11.text().strip()
        b = self.n11.text().strip()
        success = False
        m  = self.table11.model()
        s_m = self.table11.selectionModel()
        if m is not None:
            if b == '':
                for r in range(m.rowCount()):
                    check = m.index(r,0).data()
                    a = int(a)
                    if check == a:
                        if btn_txt == 'SEARCH':
                            i = m.index(r,0)
                            s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                            self.table11.scrollTo(i)
                            success =True
                        elif btn_txt == 'DELETE':
                            if self.d.delete_dhadi(a,0):
                                self.success_msg('Deleted Successfully')
                                success = True
                            else:
                                self.show_warning('Not able to delete')
                        else:
                            pass
                    m.select()
                    self.table11.setModel(m)
                if not success:
                    self.show_warning('Token not in database')
            else :
                for r in range(m.rowCount()):
                    check = str(m.index(r,1).data()).lower()
                    b = b.lower()
                    if b in check or b == check:
                        if btn_txt == 'SEARCH':
                            i = m.index(r,1)
                            s_m.select(i,QItemSelectionModel.Select | QItemSelectionModel.Rows)
                            self.table11.scrollTo(i)
                            success =True
                        elif btn_txt == 'DELETE':
                            if self.d.delete_dhadi(b,1):
                                success = True
                                self.success_msg('Deleted successfully')
                            else:
                                self.show_warning('Not able to delete')
                        else:
                            pass
                    m.select()
                    self.table11.setModel(m)    
                if not success:
                    self.show_warning('Name not in database')
        else:
            self.show_warning('No model selected')


    def r_dhadi_function(self):
        self.n11.clear()
        self.i11.clear()
        self.w11.clear()
        self.l11.clear()
        self.net11.clear()
        self.cat11.setCurrentIndex(0)
        self.m11.clear()
        self.cla11.setCurrentIndex(0)
        self.dh11.clear()
        self.i_d11.setDate(self.temp_date)
        self.e_d11.setDate(self.temp_date)
        self.s11.setCurrentIndex(0)
        self.r11.clear()
    
    def status_function(self):
        self.search12.show()
        self.update12.hide()
        self.t12_label.hide()
        self.t12.hide()
        self.dh11_label.hide()
        self.dh11.hide()
        self.l12_label.hide()
        self.l12.hide()
        self.net12_label.hide()
        self.net12.hide()
        self.e_d11_label.hide()
        self.e_d11.hide()
        self.s12_label.hide()
        self.s12.hide()
        self.r12_label.hide()
        self.r12.hide()
        self.stack_.setCurrentWidget(self.frame12)

    def update_status_function(self):
        self.search12.hide()
        self.update12.show()
        self.t12_label.show()
        self.t12.show()
        self.dh11_label.show()
        self.dh11.show()
        self.l12_label.show()
        self.l12.show()
        self.net12_label.show()
        self.net12.show()
        self.e_d11_label.show()
        self.e_d11.show()
        self.s12_label.show()
        self.s12.show()
        self.r12_label.show()
        self.r12.show()
        self.stack_.setCurrentWidget(self.frame12)

    def update_karagir_function(self):
        t = self.t12.text().strip()
        n = self.n12.text().strip()
        a = self.dh11.text().strip()
        b = self.l12.text().strip()
        c = self.net12.text().strip()
        d = self.e_d11.date().toString('dd-MM-yyyy')
        e = self.s12.currentText()
        f = self.r12.text().strip()
        if t == '' and a == '' and b == '' and c == '' and f == '':
            self.show_warning('Empty Fields')
            return
        else:
            if self.d.update_dhadi_status(t,n,a,b,c,d,e,f):
                self.success_msg('Dhadi Status')
            else:
                self.show_warning('Not able to update')

    def close_win(self):
        sys.exit()

    #------------------------------initialising database-----------------------

    def init_db(self):

        """ if QSqlDatabase.contains('qt_sql_default_connection'):
            db = QSqlDatabase.database('qt_sql_default_connection')
        else: """
        """ db = QSqlDatabase.addDatabase('QSQLITE')
        cur_dir = Path(__file__).resolve().parent
        db_path = cur_dir/"Stock"/"Stock_database.db"
        db.setDatabaseName(str(db_path))
        if not db.open():
            QMessageBox.critical(self,db.lastError().text())
            return False 
        else:"""
        self.d = Db_Manager()
        self.table_model = QSqlTableModel(self)
        self.table_model.setTable('stock')
        self.table_model.select()
        while self.table_model.canFetchMore():
                    self.table_model.fetchMore()
        return True

    #----------------------Path for json file-----------------------------

    def path_check(self):
        cur_dir = Path(__file__).resolve().parent
        config_path = cur_dir/"Data"/"config.json"
        return config_path

    #-----------------------loading configuration file-------------------------

    def load_config(self):
        p = self.path_check()
        if p.exists():
            try:
                with open(str(p),'r') as file:
                    file_data = json.load(file)
                    return file_data
            except Exception as e:
                print(e)
        else:
            return {}

    #------------------------Writing back to file-----------------------------

    def write_config(self,file_data):
         p = self.path_check()
         if p.exists():
             try:
                 with open(str(p),'w',encoding='utf-8') as file:
                     json.dump(file_data,file,indent=4)
             except Exception as e:
                 print(e)
                     
    #--------------------------Designing layout--------------------------------

    def set_layout(self):
        container_widget = QWidget()
        self.stack_ = QStackedWidget()
        self.frame1 = QFrame()
        self.frame1.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.frame1.setLineWidth(2)
        self.frame2 = QFrame()
        self.frame2.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.frame2.setLineWidth(2)
        self.frame3 = QFrame()
        self.frame3.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.frame3.setLineWidth(2)
        self.frame4 = QFrame()
        self.frame4.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.frame4.setLineWidth(2)
        self.frame5 = QFrame()
        self.frame5.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.frame5.setLineWidth(2)
        self.frame6 = QFrame()
        self.frame5.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.frame6.setLineWidth(2)
        self.gold_rate_label = QLabel('Enter Gold Rate')
        self.g_r_ = QLineEdit()
        self.g_r_.setPlaceholderText('Enter New Gold Rate')
        self.curr_g_r = QLabel()
        self.update_g_r = QPushButton('Update Rate')
        self.update_g_r.pressed.connect(self.update_g_r_function)
        self.update_g_r.released.connect(self.clear_fields)
        layout1 = QHBoxLayout()
        layout1.addWidget(self.gold_rate_label,stretch=20)
        layout1.addWidget(self.g_r_,stretch=20)
        layout1.addWidget(self.curr_g_r,stretch=20)
        layout1.addWidget(self.update_g_r,stretch=20)
        self.frame1.setLayout(layout1)
        self.silver_rate_label = QLabel('Enter Silver Rate')
        self.s_r_ = QLineEdit()
        self.s_r_.setPlaceholderText('Enter new Silver Rate')
        self.curr_s_r = QLabel()
        self.update_s_r = QPushButton('Update Rate')
        self.update_s_r.pressed.connect(self.update_s_r_function)
        self.update_s_r.pressed.connect(self.clear_fields)
        layout2 = QHBoxLayout()
        layout2.addWidget(self.silver_rate_label,stretch=20)
        layout2.addWidget(self.s_r_,stretch=20)
        layout2.addWidget(self.curr_s_r,stretch=20)
        layout2.addWidget(self.update_s_r,stretch=20)
        self.frame2.setLayout(layout2)
        layout3 = QVBoxLayout()
        self.table = QTableView()
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        center_item = AlignedItem(Qt.AlignmentFlag.AlignCenter)
        self.table.setItemDelegate(center_item)
        self.table.setModel(self.table_model)
        self.table_model.select()
        layout3.addWidget(self.table)
        self.frame3.setLayout(layout3)
        layout4 = QVBoxLayout()
        self.b = Bill(self)
        layout4.addWidget(self.b)
        self.frame4.setLayout(layout4)
        main_layout = QVBoxLayout()
        layout5 = QVBoxLayout()
        category_layout = QHBoxLayout()
        self.category_label = QLabel('Category :')
        self.category = QComboBox()
        self.category.addItems(['Gold','Silver'])
        category_layout.addWidget(self.category_label,stretch=30)
        category_layout.addWidget(self.category,stretch=70)
        search_by_layout = QHBoxLayout()
        self.search_label = QLabel('Search by :')
        self.search_ = QComboBox()
        self.search_.setEditable(True)
        self.search_.lineEdit().setPlaceholderText('Select from list')
        self.search_.addItems(['Name','Bill number','Date'])
        self.search_.setCurrentIndex(-1)
        self.search_.currentTextChanged.connect(self.show_search_list)
        search_by_layout.addWidget(self.search_label,stretch=30)
        search_by_layout.addWidget(self.search_,stretch=70)
        name_layout = QHBoxLayout()
        self.name_label = QLabel('Name :')
        self.name = QLineEdit()
        name_layout.addWidget(self.name_label,stretch=30)
        name_layout.addWidget(self.name,stretch=70)
        self.name_label.hide()
        self.name.hide()
        bill_layout = QHBoxLayout()
        self.billno_label = QLabel('Bill no. :')
        self.billno = QLineEdit()
        bill_layout.addWidget(self.billno_label,stretch=30)
        bill_layout.addWidget(self.billno,stretch=70)
        self.billno_label.hide()
        self.billno.hide()
        date_layout = QHBoxLayout()
        self.date_label = QLabel('Date :')
        self.datee = QDateEdit()
        self.datee.setCalendarPopup(True)
        self.datee.setDisplayFormat("dd-MM-yyyy")
        din = date.today()
        d = din.day
        m = din.month
        y = din.year
        self.temp_date = QDate(y,m,d)
        self.datee.setDate(self.temp_date)
        date_layout.addWidget(self.date_label,stretch=30)
        date_layout.addWidget(self.datee,stretch=70)
        self.date_label.hide()
        self.datee.hide()
        button_layout = QHBoxLayout()
        button_layout_6 = QHBoxLayout()
        self.s_btn = QPushButton('Search')
        self.ss_btn = QPushButton('Search')
        self.s_btn.clicked.connect(self.search_table_function)
        self.ss_btn.clicked.connect(self.search_table_function)
        self.r_btn = QPushButton('Refresh')
        self.rr_btn = QPushButton('Refresh')
        self.r_btn.clicked.connect(self.refresh_function)
        self.rr_btn.clicked.connect(self.refresh_function)
        self.reset_btn = QPushButton('Reset')
        self.resett_btn = QPushButton('Reset')
        self.reset_btn.clicked.connect(self.search_reset_function)
        self.resett_btn.clicked.connect(self.search_reset_function)
        button_layout.addWidget(self.s_btn)
        button_layout.addWidget(self.r_btn)
        button_layout.addWidget(self.reset_btn)
        button_layout_6.addWidget(self.ss_btn)
        button_layout_6.addWidget(self.rr_btn)
        button_layout_6.addWidget(self.resett_btn)
        result_table_layout = QVBoxLayout()
        self.result_table = QTableView()
        self.result_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.result_table.setItemDelegate(center_item)
        result_table_layout.addWidget(self.result_table)
        self.r_t_frame = QFrame()
        self.r_t_frame.setFrameStyle(QFrame.Panel|QFrame.Plain)
        self.r_t_frame.setLineWidth(2)
        self.r_t_frame.setLayout(result_table_layout)
        layout5.addLayout(category_layout)
        layout5.addLayout(search_by_layout)
        layout5.addLayout(name_layout)
        layout5.addLayout(bill_layout)
        layout5.addLayout(date_layout)
        layout5.addLayout(button_layout)
        layout5.addWidget(self.r_t_frame)
        self.frame5.setLayout(layout5)
        layout6 = QVBoxLayout()
        cat_l = QHBoxLayout()
        self.cat_label = QLabel('Category :')
        self.cat = QComboBox()
        self.cat.addItems(['Gold','Silver'])
        cat_l.addWidget(self.cat_label,stretch=30)
        cat_l.addWidget(self.cat,stretch=70)
        start_layout = QHBoxLayout()
        self.start_date_label = QLabel('Start_Date :')
        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDisplayFormat("dd-MM-yyyy")
        self.start_date.setDate(QDate(y,m,d))
        start_layout.addWidget(self.start_date_label,stretch=30)
        start_layout.addWidget(self.start_date,stretch=70)
        end_layout = QHBoxLayout()
        self.end_date_label = QLabel('End_Date :')
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDisplayFormat("dd-MM-yyyy")
        self.end_date.setDate(QDate(y,m,d))
        end_layout.addWidget(self.end_date_label,stretch=30)
        end_layout.addWidget(self.end_date,stretch=70)
        r_l = QVBoxLayout()
        self.result_t = QTableView()
        self.result_t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.result_t.setItemDelegate(center_item)
        r_l.addWidget(self.result_t)
        layout6.addLayout(cat_l)
        layout6.addLayout(start_layout)
        layout6.addLayout(end_layout)
        layout6.addLayout(button_layout_6)
        layout6.addLayout(r_l)
        self.frame6.setLayout(layout6)
        for i in range(7, 16):  # Generates numbers 7 through 15
            frame = QFrame()
            frame.setFrameStyle(QFrame.Panel | QFrame.Plain)
            frame.setLineWidth(2)
            # Assigns the configured QFrame to self.frame7, self.frame8, ..., self.frame15
            setattr(self, f"frame{i}", frame)
        f8_l = QHBoxLayout()
        self.f8_label = QLabel('Firm :')
        self.f8 = QLineEdit()
        self.f8.setPlaceholderText("Enter the name of firm if exists")
        f8_l.addWidget(self.f8_label,stretch=30)
        f8_l.addWidget(self.f8,stretch=70)
        n8_l = QHBoxLayout()
        self.n8_label = QLabel('Name :')
        self.n8 = QLineEdit()
        self.n8.setPlaceholderText("Enter name of dealer of firm")
        n8_l.addWidget(self.n8_label,stretch=30)
        n8_l.addWidget(self.n8,stretch=70)
        a8_l = QHBoxLayout()
        self.a8_label = QLabel('Address :')
        self.a8 = QLineEdit()
        a8_l.addWidget(self.a8_label,stretch=30)
        a8_l.addWidget(self.a8,stretch=70)
        c8_l = QHBoxLayout()
        self.c8_label = QLabel('Contact :')
        self.c8 = QLineEdit()
        c8_l.addWidget(self.c8_label,stretch=30)
        c8_l.addWidget(self.c8,stretch=70)
        g8_l = QHBoxLayout()
        self.g8_label = QLabel('GST :')
        self.g8 = QLineEdit()
        g8_l.addWidget(self.g8_label,stretch=30)
        g8_l.addWidget(self.g8,stretch=70)
        b8_l = QHBoxLayout()
        self.b8_label = QLabel('Bank Name :')
        self.b8 = QLineEdit()
        b8_l.addWidget(self.b8_label,stretch=30)
        b8_l.addWidget(self.b8,stretch=70)
        b8_b_l = QHBoxLayout()
        self.b8_b_label = QLabel('Branch :')
        self.b8_b = QLineEdit()
        b8_b_l.addWidget(self.b8_b_label,stretch=30)
        b8_b_l.addWidget(self.b8_b,stretch=70)
        ifsc8_l = QHBoxLayout()
        self.ifsc8_label = QLabel('IFSC code :')
        self.ifsc8 = QLineEdit()
        ifsc8_l.addWidget(self.ifsc8_label,stretch=30)
        ifsc8_l.addWidget(self.ifsc8,stretch=70)
        ac8_l = QHBoxLayout()
        self.ac8_label = QLabel('A/C no. :')
        self.ac8 = QLineEdit()
        self.ac8.setPlaceholderText('Enter Account number')
        ac8_l.addWidget(self.ac8_label,stretch=30)
        ac8_l.addWidget(self.ac8,stretch=70)
        cat8_l = QHBoxLayout()
        self.cat8_label = QLabel('Category :')
        self.cat8 = QComboBox()
        self.cat8.addItems(['GOLD','SILVER'])
        cat8_l.addWidget(self.cat8_label,stretch=30)
        cat8_l.addWidget(self.cat8,stretch=70)
        btn8_l = QHBoxLayout()
        self.add_btn8 = QPushButton('ADD')
        self.add_btn8.clicked.connect(self.add_vyapari_detail)
        self.reset_btn8 = QPushButton('RESET')
        self.reset_btn8.clicked.connect(self.reset_vyapari_detail)
        btn8_l.addWidget(self.add_btn8)
        btn8_l.addWidget(self.reset_btn8)
        final8 = QVBoxLayout()
        final8.addLayout(f8_l)
        final8.addLayout(n8_l)
        final8.addLayout(a8_l)
        final8.addLayout(c8_l)
        final8.addLayout(g8_l)
        final8.addLayout(b8_l)
        final8.addLayout(b8_b_l)
        final8.addLayout(ifsc8_l)
        final8.addLayout(ac8_l)
        final8.addLayout(cat8_l)
        final8.addLayout(btn8_l)
        self.frame8.setLayout(final8)
        data = self.load_config()
        token = data.get('Lot_Token')
        serachby9_l = QHBoxLayout()
        self.searchby9_label = QLabel('Search by :')
        self.searchby9 = QComboBox()
        self.searchby9.addItems(['','Token','Name','Date'])
        self.searchby9.currentTextChanged.connect(self.show_searchby_function)
        self.searchby9.currentIndexChanged.connect(self.show_searchby_function)
        serachby9_l.addWidget(self.searchby9_label,stretch=30)
        serachby9_l.addWidget(self.searchby9,stretch=70)
        self.searchby9_label.hide()
        self.searchby9.hide()
        t9_l = QHBoxLayout()
        self.t9_label = QLabel('Token :')
        self.t9 = QLineEdit(str(token))
        self.t9.setReadOnly(True)
        t9_l.addWidget(self.t9_label,stretch=30)
        t9_l.addWidget(self.t9,stretch=70)
        n9_l = QHBoxLayout()
        self.n9_label = QLabel('Name :')
        self.n9 = QLineEdit()
        self.n9.setPlaceholderText('Enter firm or vyapari name')
        n9_l.addWidget(self.n9_label,stretch=30)
        n9_l.addWidget(self.n9,stretch=70)
        i9_l = QHBoxLayout()
        self.i9_label = QLabel('Item :')
        self.i9 = QLineEdit()
        i9_l.addWidget(self.i9_label,stretch=30)
        i9_l.addWidget(self.i9,stretch=70)
        cat9_l = QHBoxLayout()
        self.cat9_label = QLabel('Category :')
        self.cat9 = QComboBox()
        self.cat9.addItems(['GOLD','SILVER'])
        cat9_l.addWidget(self.cat9_label,stretch=30)
        cat9_l.addWidget(self.cat9,stretch=70)
        w9_l = QHBoxLayout()
        self.w9_label = QLabel('Weight :')
        self.w9 = QLineEdit()
        w9_l.addWidget(self.w9_label,stretch=30)
        w9_l.addWidget(self.w9,stretch=70)
        l9_l = QHBoxLayout()
        self.l9_label = QLabel('Less :')
        self.l9 = QLineEdit()
        self.l9.setPlaceholderText('Enter if less weight else considered 0')
        self.l9.editingFinished.connect(self.update_netweight)
        l9_l.addWidget(self.l9_label,stretch=30)
        l9_l.addWidget(self.l9,stretch=70)
        net9_l = QHBoxLayout()
        self.net9_label = QLabel('Net Weight :')
        self.net9 = QLineEdit()
        net9_l.addWidget(self.net9_label,stretch=30)
        net9_l.addWidget(self.net9,stretch=70)
        m9_l = QHBoxLayout()
        self.m9_label = QLabel('Melting :')
        self.m9 = QLineEdit()
        m9_l.addWidget(self.m9_label,stretch=30)
        m9_l.addWidget(self.m9,stretch=70)
        wastage9_l = QHBoxLayout()
        self.wastage9_label = QLabel('Wastage :')
        self.wastage9 = QLineEdit()
        self.wastage9.editingFinished.connect(self.update_hisab)
        wastage9_l.addWidget(self.wastage9_label,stretch=30)
        wastage9_l.addWidget(self.wastage9,stretch=70)
        h9_l = QHBoxLayout()
        self.h9_label = QLabel('Hisab :')
        self.h9 = QLineEdit()
        h9_l.addWidget(self.h9_label,stretch=30)
        h9_l.addWidget(self.h9,stretch=70)
        clas9_l = QHBoxLayout()
        self.clas9_label = QLabel('Classification :')
        self.clas9 = QComboBox()
        self.clas9.addItems(['Credit','Cash','Fine','Cash+Fine'])
        clas9_l.addWidget(self.clas9_label,stretch=30)
        clas9_l.addWidget(self.clas9,stretch=70)
        d9_l = QHBoxLayout()
        self.d9_label = QLabel('Date :')
        self.d9 = QDateEdit()
        self.d9.setCalendarPopup(True)
        self.d9.setDisplayFormat('dd-MM-yyyy')
        self.d9.setDate(self.temp_date)
        d9_l.addWidget(self.d9_label,stretch=30)
        d9_l.addWidget(self.d9,stretch=70)
        remark9_l = QHBoxLayout()
        self.r9_label = QLabel('Remark :')
        self.r9 = QLineEdit()
        self.r9.setPlaceholderText('Set about the transaction pattern eg. cash = 100 & fine = 10grams')
        remark9_l.addWidget(self.r9_label,stretch=30)
        remark9_l.addWidget(self.r9,stretch=70)
        s9_l = QHBoxLayout()
        self.s9_label = QLabel('Status :')
        self.s9 = QComboBox()
        self.s9.addItems(['Open','Close'])
        s9_l.addWidget(self.s9_label,stretch=30)
        s9_l.addWidget(self.s9,stretch=70)
        btn9_l = QHBoxLayout()
        self.add9 = QPushButton('ADD')
        self.add9.clicked.connect(self.a_lot_function)
        self.search9 = QPushButton('SEARCH')
        self.search9.clicked.connect(self.search_lot_function)
        self.search9.hide()
        self.delete9 = QPushButton('DELETE')
        self.delete9.clicked.connect(self.delete_lot_function)
        self.delete9.hide()
        self.update9 = QPushButton('UPDATE')
        self.update9.clicked.connect(self.add_lot_function)
        self.reset9 = QPushButton('RESET')
        self.reset9.clicked.connect(self.reset_lot_function)
        btn9_l.addWidget(self.add9)
        btn9_l.addWidget(self.search9)
        btn9_l.addWidget(self.delete9)
        btn9_l.addWidget(self.update9)
        btn9_l.addWidget(self.reset9)
        self.table9 = QTableView()
        self.table9.horizontalHeader().sectionResizeMode(QHeaderView.Stretch)
        self.table9.setItemDelegate(center_item)
        final9 = QVBoxLayout()
        final9.addLayout(serachby9_l) 
        final9.addLayout(t9_l)
        final9.addLayout(n9_l)
        final9.addLayout(i9_l)
        final9.addLayout(cat9_l)
        final9.addLayout(w9_l)
        final9.addLayout(l9_l)
        final9.addLayout(net9_l)
        final9.addLayout(m9_l)
        final9.addLayout(wastage9_l)
        final9.addLayout(h9_l)
        final9.addLayout(clas9_l)
        final9.addLayout(d9_l)
        final9.addLayout(remark9_l)
        final9.addLayout(s9_l)
        final9.addLayout(btn9_l)
        final9.addWidget(self.table9)
        self.frame9.setLayout(final9)
        f10_l = QHBoxLayout()
        self.f10_label = QLabel('Firm Name:')
        self.f10 = QLineEdit()
        self.f10.setPlaceholderText('Enter Firm if Exists')
        f10_l.addWidget(self.f10_label,stretch=30)
        f10_l.addWidget(self.f10,stretch=70)
        n10_l = QHBoxLayout()
        self.n10_label = QLabel('Karagir Name :')
        self.n10 = QLineEdit()
        n10_l.addWidget(self.n10_label,stretch=30)
        n10_l.addWidget(self.n10,stretch=70)
        a10_l = QHBoxLayout()
        self.a10_label = QLabel('Address :')
        self.a10 = QLineEdit()
        self.a10.setPlaceholderText('Enter permanent address')
        a10_l.addWidget(self.a10_label,stretch=30)
        a10_l.addWidget(self.a10,stretch=70)
        c10_l = QHBoxLayout()
        self.c10_label = QLabel('Contact :')
        self.c10 = QLineEdit()
        c10_l.addWidget(self.c10_label,stretch=30)
        c10_l.addWidget(self.c10,stretch=70)
        g10_l = QHBoxLayout()
        self.g10_label = QLabel('GST :')
        self.g10 = QLineEdit()
        self.g10.setPlaceholderText('Enter GST of firm if exists')
        g10_l.addWidget(self.g10_label,stretch=30)
        g10_l.addWidget(self.g10,stretch=70)
        bank10_l = QHBoxLayout()
        self.bank10_label = QLabel('Bank Name :')
        self.bank10 = QLineEdit()
        self.bank10.setPlaceholderText('Enter bank name of karagir or firm or keep blank if not exists')
        bank10_l.addWidget(self.bank10_label,stretch=30)
        bank10_l.addWidget(self.bank10,stretch=70)
        branch10_l = QHBoxLayout()
        self.branch10_label = QLabel('Branch Name :')
        self.branch10 = QLineEdit()
        branch10_l.addWidget(self.branch10_label,stretch=30)
        branch10_l.addWidget(self.branch10,stretch=70)
        ifsc10_l = QHBoxLayout()
        self.ifsc10_label = QLabel('IFSC :')
        self.ifsc10 = QLineEdit()
        ifsc10_l.addWidget(self.ifsc10_label,stretch=30)
        ifsc10_l.addWidget(self.ifsc10,stretch=70)
        ac10_l = QHBoxLayout()
        self.ac10_label = QLabel('Account no. :')
        self.ac10 = QLineEdit()
        ac10_l.addWidget(self.ac10_label,stretch=30)
        ac10_l.addWidget(self.ac10,stretch=70)
        cat10_l = QHBoxLayout()
        self.cat10_label = QLabel('Category :')
        self.cat10 = QComboBox()
        self.cat10.addItems(['Gold','Silver'])
        cat10_l.addWidget(self.cat10_label,stretch=30)
        cat10_l.addWidget(self.cat10,stretch=70)
        btn10_l = QHBoxLayout()
        self.add10 = QPushButton('ADD')
        self.add10.clicked.connect(self.add_karagir_function)
        self.reset10 = QPushButton('RESET')
        self.reset10.clicked.connect(self.reset_karagir_function)
        btn10_l.addWidget(self.add10)
        btn10_l.addWidget(self.reset10)
        l_1 = QVBoxLayout()
        l_1.addLayout(f10_l)
        l_1.addLayout(n10_l)
        l_1.addLayout(a10_l)
        l_1.addLayout(c10_l)
        l_1.addLayout(g10_l)
        l_1.addLayout(bank10_l)
        l_1.addLayout(branch10_l)
        l_1.addLayout(ifsc10_l)
        l_1.addLayout(ac10_l)
        l_1.addLayout(cat10_l)
        l_1.addLayout(btn10_l)
        self.table10 = QTableView()
        self.table10.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table10.setItemDelegate(center_item)
        l_1.addWidget(self.table10)
        self.frame10.setLayout(l_1)
        t11_l = QHBoxLayout()
        self.t11_label = QLabel('Token :')
        self.t11 = QLineEdit()
        t11_l.addWidget(self.t11_label,stretch=30)
        t11_l.addWidget(self.t11,stretch=70)
        i_d11_l = QHBoxLayout()
        self.i_d11_label = QLabel('Issue Date :')
        self.i_d11 = QDateEdit()
        self.i_d11.setCalendarPopup(True)
        self.i_d11.setDisplayFormat('dd-MM-yyyy')
        self.i_d11.setDate(self.temp_date)
        i_d11_l.addWidget(self.i_d11_label,stretch=30)
        i_d11_l.addWidget(self.i_d11,stretch=70)
        cat11_l = QHBoxLayout()
        self.cat11_label = QLabel('Category :')
        self.cat11 = QComboBox()
        self.cat11.addItems(['Gold','Silver'])
        cat11_l.addWidget(self.cat11_label,stretch=30)
        cat11_l.addWidget(self.cat11,stretch=70)
        n11_l = QHBoxLayout()
        self.n11_label = QLabel('Name :')
        self.n11 = QLineEdit()
        n11_l.addWidget(self.n11_label,stretch=30)
        n11_l.addWidget(self.n11,stretch=70)
        i11_l = QHBoxLayout()
        self.i11_label = QLabel('Item :')
        self.i11 = QLineEdit()
        i11_l.addWidget(self.i11_label,stretch=30)
        i11_l.addWidget(self.i11,stretch=70)
        w11_l = QHBoxLayout()
        self.w11_label = QLabel('Weight :')
        self.w11 = QLineEdit()
        w11_l.addWidget(self.w11_label,stretch=30)
        w11_l.addWidget(self.w11,stretch=70)
        l11_l = QHBoxLayout()
        self.l11_label = QLabel('Less :')
        self.l11 = QLineEdit()
        #self.l11.editingFinished.connect(self.dhadi_weight_function)
        #self.l11.setPlaceholderText('While receiving the weight from karagir e.g kala mani,stone weight - to be subtracted from dhadi weight')
        self.l11.setEnabled(True)
        l11_l.addWidget(self.l11_label,stretch=30)
        l11_l.addWidget(self.l11,stretch=70)
        net11_l = QHBoxLayout()
        self.net11_label = QLabel('Net Weight :')
        self.net11 = QLineEdit()
        net11_l.addWidget(self.net11_label,stretch=30)
        net11_l.addWidget(self.net11,stretch=70)
        m11_l = QHBoxLayout()
        self.m11_label = QLabel('Melting :')
        self.m11 = QLineEdit()
        m11_l.addWidget(self.m11_label,stretch=30)
        m11_l.addWidget(self.m11,stretch=70)
        cla11_l = QHBoxLayout()
        self.cla11_label = QLabel('Classification :')
        self.cla11 = QComboBox()
        self.cla11.addItems(['Fine','Cash','Fine+Cash','Credit','Bank'])
        cla11_l.addWidget(self.cla11_label,stretch=30)
        cla11_l.addWidget(self.cla11,stretch=70)
        s11_l = QHBoxLayout()
        self.s11_label = QLabel('Status :')
        self.s11 = QComboBox()
        self.s11.addItems(['OPEN','CLOSE'])
        s11_l.addWidget(self.s11_label,stretch=30)
        s11_l.addWidget(self.s11,stretch=70)
        r11_l = QHBoxLayout()
        self.r11_label = QLabel('Remark :')
        self.r11 = QLineEdit()
        r11_l.addWidget(self.r11_label,stretch=30)
        r11_l.addWidget(self.r11,stretch=70)
        self.table11 = QTableView()
        self.table11.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table11.setItemDelegate(center_item)
        btn11_l = QHBoxLayout()
        self.add11 = QPushButton('ADD')
        self.add11.clicked.connect(self.a_dhadi_function)
        self.delete11 = QPushButton('DELETE')
        self.delete11.clicked.connect(self.s_dhadi_function)
        self.reset11 = QPushButton('RESET')
        self.reset11.clicked.connect(self.r_dhadi_function)
        self.search11 = QPushButton('SEARCH')
        self.search11.clicked.connect(self.s_dhadi_function)
        btn11_l.addWidget(self.add11)
        btn11_l.addWidget(self.delete11)
        btn11_l.addWidget(self.search11)
        btn11_l.addWidget(self.reset11)
        l_2 = QVBoxLayout()
        l_2.addLayout(t11_l)
        l_2.addLayout(n11_l)
        l_2.addLayout(i11_l)
        l_2.addLayout(w11_l)
        l_2.addLayout(l11_l)
        l_2.addLayout(net11_l)
        l_2.addLayout(cat11_l)
        l_2.addLayout(m11_l)
        l_2.addLayout(cla11_l)
        #l_2.addLayout(dh11_l)
        l_2.addLayout(i_d11_l)
        #l_2.addLayout(e_d11_l)
        l_2.addLayout(s11_l)
        l_2.addLayout(r11_l)
        l_2.addLayout(btn11_l)
        l_2.addWidget(self.table11)
        self.frame11.setLayout(l_2)
        t12_l = QHBoxLayout()
        self.t12_label = QLabel('Token :')
        self.t12 = QLineEdit()
        t12_l.addWidget(self.t12_label,stretch=30)
        t12_l.addWidget(self.t12,stretch=70)
        n12_l = QHBoxLayout()
        self.n12_label = QLabel('Name :')
        self.n12 = QLineEdit()
        n12_l.addWidget(self.n12_label,stretch=30)
        n12_l.addWidget(self.n12,stretch=70)
        s12_l = QHBoxLayout()
        self.s12_label = QLabel('Status :')
        self.s12 = QComboBox()
        self.s12.addItems(['CLOSE','OPEN'])
        s12_l.addWidget(self.s12_label,stretch=30)
        s12_l.addWidget(self.s12,stretch=70)
        dh11_l = QHBoxLayout()
        self.dh11_label = QLabel('Dhadi Weight :')
        self.dh11 = QLineEdit()
        dh11_l.addWidget(self.dh11_label,stretch=30)
        dh11_l.addWidget(self.dh11,stretch=70)
        e_d11_l = QHBoxLayout()
        self.e_d11_label = QLabel('Entry Date :')
        self.e_d11 = QDateEdit()
        self.e_d11.setCalendarPopup(True)
        self.e_d11.setDisplayFormat('dd-MM-yyyy')
        self.e_d11.setDate(self.temp_date)
        e_d11_l.addWidget(self.e_d11_label,stretch=30)
        e_d11_l.addWidget(self.e_d11,stretch=70)
        r12_l = QHBoxLayout()
        self.r12_label = QLabel('Remark :')
        self.r12 = QLineEdit()
        r12_l.addWidget(self.r12_label,stretch=30)
        r12_l.addWidget(self.r12,stretch=70)
        l12_l = QHBoxLayout()
        self.l12_label = QLabel('Less :')
        self.l12 = QLineEdit()
        self.l12.editingFinished.connect(self.dhadi_weight_function)
        #self.l12.setPlaceholderText('While receiving the weight from karagir e.g kala mani,stone weight - to be subtracted from dhadi weight')
        #self.l12.setEnabled(False)
        l12_l.addWidget(self.l12_label,stretch=30)
        l12_l.addWidget(self.l12,stretch=70)
        net12_l = QHBoxLayout()
        self.net12_label = QLabel('Net Weight :')
        self.net12 = QLineEdit()
        net12_l.addWidget(self.net12_label,stretch=30)
        net12_l.addWidget(self.net12,stretch=70)
        btn12_l = QHBoxLayout()
        self.search12 = QPushButton('SEARCH')
        self.search12.clicked.connect(self.search_karagir_function)
        self.update12 = QPushButton('UPDATE')
        self.update12.clicked.connect(self.update_karagir_function)
        self.reset12 = QPushButton('RESET')
        self.reset12.clicked.connect(self.reset_karagir_table_function)
        btn12_l.addWidget(self.search12)
        btn12_l.addWidget(self.update12)
        btn12_l.addWidget(self.reset12)
        self.table12 = QTableView()
        self.table12.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table12.setItemDelegate(center_item)
        mm = QSqlTableModel()
        mm.setTable('dhadi')
        mm.setSort(0,Qt.DescendingOrder)
        mm.select()
        self.table12.setModel(mm)
        l_3 = QVBoxLayout()
        l_3.addLayout(t12_l)
        l_3.addLayout(n12_l)
        l_3.addLayout(dh11_l)
        l_3.addLayout(l12_l)
        l_3.addLayout(net12_l)
        l_3.addLayout(e_d11_l)
        l_3.addLayout(s12_l)
        l_3.addLayout(r12_l)
        l_3.addLayout(btn12_l)
        l_3.addWidget(self.table12)
        self.frame12.setLayout(l_3)
        self.stack_.addWidget(self.frame1)
        self.stack_.addWidget(self.frame2)
        self.stack_.addWidget(self.frame3)
        self.stack_.addWidget(self.frame4)
        self.stack_.addWidget(self.frame5)
        self.stack_.addWidget(self.frame6)
        self.stack_.addWidget(self.frame8)
        self.stack_.addWidget(self.frame9)
        self.stack_.addWidget(self.frame10)
        self.stack_.addWidget(self.frame11)
        self.stack_.addWidget(self.frame12)
        main_layout.addWidget(self.stack_)
        container_widget.setLayout(main_layout)
        self.setCentralWidget(container_widget)

class AlignedItem(QStyledItemDelegate):
    def __init__(self, alignment,parent = None):
        super().__init__()
        self.alignment = alignment

    def initStyleOption(self, option, index):                            #Override exsisting initStyleOption method
        super().initStyleOption(option, index)
        # Override the default text alignment for this cell/column
        option.displayAlignment = self.alignment

""" if __name__ == '__main__':
    app =QApplication([])
    a = Admin()
    a.show()
    app.exec_() """