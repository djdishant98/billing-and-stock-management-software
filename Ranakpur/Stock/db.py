from PyQt5.QtSql import QSqlDatabase,QSqlQuery
from pathlib import Path
import os , sys
from datetime import date , datetime

class Db_Manager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_db()
            cls._instance.create_tables()
            #cls._instance.select_table('sell')
            #cls._instance.select_table('sell_detail')
            #cls._instance.select_table('buy')
            #cls._instance.select_table('buy_detail')
            #cls._instance.select_table('gst_gold')
            #cls._instance.select_table('gst_silver')
            #cls._instance.select_table('buy_silver')
            #cls._instance.select_table('buy_silver_detail')
            #cls._instance.select_table('sell_silver')
            #cls._instance.select_table('vyapari')
            #cls._instance.select_table('karagir')
            #cls._instance.select_table('lot')
            #cls._instance.select_table('dhadi')
            #cls._instance.delete_table('sell')
            #cls._instance.delete_table('sell_detail')
            #cls._instance.delete_table('buy')
            #cls._instance.delete_table('buy_detail')
            #cls._instance.delete_table('buy_silver')
            #cls._instance.delete_table('buy_silver_detail')
            #cls._instance.delete_table('gst_gold')
            #cls._instance.delete_table('gst_silver')
            #cls._instance.delete_table('lot')
            #cls._instance.delete_table('dhadi')
            #cls._instance.delete_table('karagir')
            #cls._instance.delete_table('dhadi')
        return cls._instance

    def _init_db(self):
        _dir = Path(__file__).resolve().parent
        db_path = _dir/"Stock_database.db"
        self.db =QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName(str(db_path))
        if self.db.open():
            print(self.db.isOpen())
        else:
            print("Failed to open")
            sys.exit(1)
        #print(self.db.tables())

    def create_tables(self):
        query = QSqlQuery()
        """ query.exec_("DROP TABLE IF EXISTS buy")
        query.exec_("DROP TABLE IF EXISTS buy_detail")
        query.exec_("DROP TABLE IF EXISTS buy_silver")
        query.exec_("DROP TABLE IF EXISTS buy_silver_detail") """
        query_dict ={'sell_table' : """
                                CREATE TABLE IF NOT EXISTS sell(
                                bill_no INTEGER PRIMARY KEY,
                                name TEXT,
                                address TEXT,
                                contact TEXT,
                                amount NUMERIC(10,3),
                                date TEXT)""",
            'sell_detail_table' :"""
                                CREATE TABLE IF NOT EXISTS sell_detail(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                bill_no INTEGER,
                                product TEXT,
                                weight NUMERIC(10,2),
                                quantity INTEGER,
                                amount NUMERIC(10,3),
                                mode TEXT,
                                date TEXT,
                                FOREIGN KEY(bill_no) REFERENCES sell(bill_no))""",
                'stock_table' :"""CREATE TABLE IF NOT EXISTS stock(
                                p_id INTEGER PRIMARY KEY AUTOINCREMENT,
                                product TEXT,
                                carat TEXT,
                                weight REAL,
                                quantity INT,
                                entry_date TEXT,
                                previous_date TEXT)""",
        'stock_table_silver' :"""CREATE TABLE IF NOT EXISTS stock_silver(
                                p_id INTEGER PRIMARY KEY AUTOINCREMENT,
                                product TEXT,
                                purity TEXT,
                                weight REAL,
                                quantity INT,
                                entry_date TEXT,
                                previous_date TEXT)""",
                        "buy" :"""CREATE TABLE IF NOT EXISTS buy(
                                bill_no INTEGER PRIMARY KEY,
                                name TEXT,
                                address TEXT,
                                contact INTEGER,
                                pan TEXT,
                                amount NUMERIC(10,3),
                                discount NUMERIC(4,3),
                                mode TEXT,
                                date TEXT)""",
                  'buy_detail' :"""CREATE TABLE IF NOT EXISTS buy_detail(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                bill_no INTEGER,
                                product TEXT,
                                carat TEXT,
                                weight NUMERIC(5,3),
                                less NUMERIC(4,3),
                                net NUMERIC(5,3),
                                quantity INTEGER,
                                making TEXT,
                                rate NUMERIC(10,3),
                                amount NUMERIC(10,3),
                                date TEXT,
                                FOREIGN KEY(bill_no) REFERENCES buy(bill_no))""",
                  'buy_silver':"""CREATE TABLE IF NOT EXISTS buy_silver(
                                bill_no INTEGER PRIMARY KEY,
                                name TEXT,
                                address TEXT,
                                contact INTEGER,
                                pan TEXT,
                                amount NUMERIC(10,3),
                                discount NUMERIC(4,3),
                                mode TEXT,
                                date TEXT)""",
            'buy_silver_detail':"""CREATE TABLE IF NOT EXISTS buy_silver_detail(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                bill_no INTEGER,
                                product TEXT,
                                purity TEXT,
                                weight NUMERIC(5,3),
                                less NUMERIC(4,3),
                                net NUMERIC(5,3),
                                quantity INTEGER,
                                making TEXT,
                                rate NUMERIC(10,3),
                                amount NUMERIC(10,3),
                                date TEXT,
                                FOREIGN KEY(bill_no) REFERENCES buy_silver(bill_no))""",
                    'gst_gold':"""CREATE TABLE IF NOT EXISTS gst_gold(
                                bill_no INTEGER,
                                sgst NUMERIC(10,3),
                                cgst NUMERIC(10,3),
                                gst NUMERIC(10,3),
                                date TEXT)""",
                'sell_silver': """CREATE TABLE IF NOT EXISTS sell_silver(
                                bill_no INTEGER PRIMARY KEY,
                                name TEXT,
                                address TEXT,
                                contact TEXT,
                                amount NUMERIC(10,3),
                                date TEXT)""",
        'sell_silver_details':  """CREATE TABLE IF NOT EXISTS sell_silver_detail(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                bill_no INTEGER,
                                product TEXT,
                                weight NUMERIC(10,2),
                                quantity INTEGER,
                                amount NUMERIC(10,3),
                                mode TEXT,
                                date TEXT,
                                FOREIGN KEY(bill_no) REFERENCES sell_silver(bill_no))""",
                    'gst_silver':"""CREATE TABLE IF NOT EXISTS gst_silver(
                                bill_no INTEGER,
                                sgst NUMERIC(10,3),
                                cgst NUMERIC(10,3),
                                gst NUMERIC(10,3),
                                date TEXT)""",
                'vyapari_list':"""CREATE TABLE IF NOT EXISTS vyapari(
                                firm TEXT,
                                name TEXT,
                                address TEXT,
                                contact INTEGER,
                                gst TEXT,
                                bname TEXT,
                                branch TEXT,
                                ifsc TEXT,
                                account INTEGER,
                                category TEXT)""",
                'karagir_list':"""CREATE TABLE IF NOT EXISTS karagir(
                                firm TEXT,
                                name TEXT,
                                address TEXT,
                                contact INTEGER,
                                gst TEXT,
                                bname TEXT,
                                branch TEXT,
                                ifsc TEXT,
                                account INTEGER,
                                category TEXT)""",
                        'lot':"""CREATE TABLE IF NOT EXISTS lot(
                                token INTEGER PRIMARY KEY,
                                name TEXT,
                                item TEXT,
                                category TEXT,
                                weight NUMERIC(10,2),
                                less NUMERIC(10,2),
                                net NUMERIC(10,2),
                                melting NUMERIC(10,2),
                                wastage Numeric(10,2),
                                hisab Numeric(10,2),
                                classification TEXT,
                                date TEXT,
                                remark TEXT,
                                status TEXT)""",
                        "dhadi":"""CREATE TABLE IF NOT EXISTS dhadi(
                                token INTEGER PRIMARY KEY,
                                name TEXT,
                                item TEXT,
                                weight NUMERIC(10,2),
                                less NUMERIC(10,2),
                                net NUMERIC(10,2),
                                category TEXT,
                                melting NUMERIC(10,2),
                                classification TEXT,
                                dhadi_weight NUMERIC(10,2),
                                dhadi_less NUMERIC(10,2),
                                dhadi_net NUMERIC(10,2),
                                issue_date TEXT,
                                entry_date TEXT,
                                status TEXT,
                                remark TEXT)"""
                                }
        for key , value in query_dict.items():
            if not query.exec_(value):
                print(query.lastError().text())
            query.clear()

#-------------------------insertion operation in sell table---------------------------------------

    def insert_into_sell(self,category,b_n,n,a,c,at,d):
        items = [b_n,n,a,c,at,d]
        if category == 'Gold':
            data = """INSERT INTO sell(bill_no,name,address,contact,amount,date) VALUES (?,?,?,?,?,?)"""
        else:
            data = """INSERT INTO sell_silver(bill_no,name,address,contact,amount,date) VALUES (?,?,?,?,?,?)"""
        query = QSqlQuery()
        if len(items) == 6:
            query.prepare(data)
            query.addBindValue(int(items[0]))
            query.addBindValue(items[1])
            query.addBindValue(items[2])
            query.addBindValue(items[3])
            query.addBindValue(float(items[4]))
            query.addBindValue(items[5])
            if not query.exec_():
                print(query.lastError().text())
        else:
            print(f"sell len count {len}")

#--------------------------------------returns bill number of sell table--------------------------------------

    def select_billno_sell(self,category):                                            
        query = QSqlQuery()
        if category == 'Gold':
            if query.exec_("""SELECT MAX(bill_no) FROM sell"""):
                if query.next():
                    raw_query = query.value(0)
                    if str(raw_query).strip() != '' and raw_query is not None:
                        b_n = str(int(raw_query)+1)
                    else:
                        b_n = '1'
                else:
                    b_n ='1'
        else:
            if query.exec_("""SELECT MAX(bill_no) FROM sell_silver"""):
                if query.next():
                    raw_query = query.value(0)
                    if str(raw_query).strip() != '' and raw_query is not None:
                        b_n = str(int(raw_query)+1)
                    else:
                        b_n = '1'
                else:
                    b_n ='1'
        return b_n

#-------------------------------insertion into sell_detail table-------------------------------------------------

    def insert_into_sell_detail(self,category,b_n,item2,item3,item4,item5,item6,datee):
        items = [b_n,item2,item3,item4,item5,item6,datee]
        query = QSqlQuery()
        if category == 'Gold':
            data = """INSERT INTO sell_detail(bill_no,product,weight,quantity,amount,mode,date) VALUES(?,?,?,?,?,?,?)"""
        else:
            data = """INSERT INTO sell_silver_detail(bill_no,product,weight,quantity,amount,mode,date) VALUES(?,?,?,?,?,?,?)"""
        query.prepare(data)
        try:
            val1 = int(items[0])
        except:
            val1 = 0

        val2 = str(items[1])

        try:
            val3 = float(items[2])
        except:
            val3 = 0.0

        try:
            val4 = int(items[3])
        except:
            val4 = 0 

        try:
            val5 = float(items[4])
        except:
            val5 = 0.0

        val6 = str(items[5])
        val7 = str(items[6])
        query.prepare(data)
        query.addBindValue(val1)
        query.addBindValue(val2)
        query.addBindValue(val3)
        query.addBindValue(val4)
        query.addBindValue(val5)
        query.addBindValue(val6)
        query.addBindValue(val7)
        if not query.exec_():
            print(query.lastError().text())
        
#---------------------------------------insertion into stock table--------------------------------------------

    def insert_into_stock(self):
        pass

#--------------------------------------insertion into buy table-------------------------------------------------

    def insert_into_buy(self,bill_no,name,address,contact,pan,amount,discount,mode,datee):
        query = QSqlQuery()
        data = """INSERT INTO buy(bill_no,name,address,contact,pan,amount,discount,mode,date)
                    VALUES
                (?,?,?,?,?,?,?,?,?)"""
        query.prepare(data)
        try:
            bill_no = int(bill_no)
        except:
            bill_no = 0
        try:
            name =str(name)
        except:
            name = 'Null'
        try:
            address = str(address)
        except:
            address = 'Null'
        try:
            contact = int(contact)
        except:
            contact = 0
        try:
            pan =str(pan)
        except:
            pan = 'Null'
        try:
            amount = float(amount)
        except:
            amount = 0.0
        try:
            discount = float(discount)
        except:
            discount = 0.0
        try:
            mode = str(mode)
        except:
            mode = 'Cash'
        try:
            datee = str(datee)
        except:
            today = date.today()
            datee=today.strftime("%d-%m-%Y")
        query.addBindValue(bill_no)
        query.addBindValue(name)
        query.addBindValue(address)
        query.addBindValue(contact)
        query.addBindValue(pan)
        query.addBindValue(amount)
        query.addBindValue(discount)
        query.addBindValue(mode)
        query.addBindValue(datee)
        if query.exec_():
            print("buy table updated")
        else:
            print(query.lastError().text())

#-------------------------------------insertion into buy_detail table--------------------------------------

    def insert_into_buy_detail(self,bill_no,product,carat,weight,less,net,quantity,making,rate,amount,datee):
        query = QSqlQuery()
        data = """INSERT INTO buy_detail(bill_no,product,carat,weight,less,net,quantity,making,rate,amount,date)
                    VALUES
                  (?,?,?,?,?,?,?,?,?,?,?)"""
        query.prepare(data)
        try:
            bill_no = int(bill_no)
        except:
            bill_no = 0
        try:
            product = str(product)
        except:
            product ='Null'
        try:
            carat = str(carat)
        except:
            carat = "Null"
        try:
            weight = float(weight)
        except:
            weight = 0.0
        try:
            less = float(less)
        except:
            less =0.0
        try:
            net = float(net)
        except:
            net =0.0
        try:
            quantity = int(quantity)
        except:
            quantity = 0
        try:
            making = str(making)
        except:
            making ="Null"
        try:
            rate = float(rate)
        except:
            rate = 0.0
        try:
            amount = float(amount)
        except:
            amount =0.0
        try:
            datee = str(datee)
        except:
            today = date.today()
            datee=today.strftime("%d-%m-%Y")
        query.addBindValue(bill_no)
        query.addBindValue(product)
        query.addBindValue(carat)
        query.addBindValue(weight)
        query.addBindValue(less)
        query.addBindValue(net)
        query.addBindValue(quantity)
        query.addBindValue(making)
        query.addBindValue(rate)
        query.addBindValue(amount)
        query.addBindValue(datee)
        if query.exec_():
            print("buy_detail table updated")
        else:
            print(query.lastError().text())

#-----------------------------------insertion into buy_silver_detail table---------------------------------

    def insert_into_buy_silver_detail(self,bill_no,product,purity,weight,less,net,qunatity,making,rate,amount,datee):
        query = QSqlQuery()
        data = """INSERT INTO buy_silver_detail(bill_no,product,purity,weight,less,net,quantity,making,rate,amount,date)
                    VALUES
                    (?,?,?,?,?,?,?,?,?,?,?)"""
        query.prepare(data)
        try:
            bill_no = int(bill_no)
        except:
            bill_no = 0
        try:
            product = str(product)
        except:
            product ='Null'
        try:
            purity = str(purity)
        except:
            purity = "Null"
        try:
            weight = float(weight)
        except:
            weight = 0.0
        try:
            less = float(less)
        except:
            less =0.0
        try:
            net = float(net)
        except:
            net =0.0
        try:
            quantity = int(quantity)
        except:
            quantity = 0
        try:
            making = str(making)
        except:
            making ="Null"
        try:
            rate = float(rate)
        except:
            rate = 0.0
        try:
            amount = float(amount)
        except:
            amount =0.0
        try:
            datee = str(datee)
        except:
            today = date.today()
            datee=today.strftime("%d-%m-%Y")
        query.addBindValue(bill_no)
        query.addBindValue(product)
        query.addBindValue(purity)
        query.addBindValue(weight)
        query.addBindValue(less)
        query.addBindValue(net)
        query.addBindValue(quantity)
        query.addBindValue(making)
        query.addBindValue(rate)
        query.addBindValue(amount)
        query.addBindValue(datee)
        if query.exec_():
            print("buy_silver_detail table updated")
        else:
            print("Failed to update buy_silver_detail table")

#-----------------------------------insertion into buy_silver table---------------------------------------

    def insert_into_buy_silver(self,bill_no,name,address,contact,pan,amount,discount,mode,datee):
        query = QSqlQuery()
        data = """INSERT INTO buy_silver(bill_no,name,address,contact,pan,amount,discount,mode,date)
                    VALUES
                (?,?,?,?,?,?,?,?,?)"""
        query.prepare(data)
        try:
            bill_no = int(bill_no)
        except:
            bill_no = 0
        try:
            name =str(name)
        except:
            name = 'Null'
        try:
            address = str(address)
        except:
            address = 'Null'
        try:
            contact = int(contact)
        except:
            contact = 0
        try:
            pan =str(pan)
        except:
            pan = 'Null'
        try:
            amount = float(amount)
        except:
            amount = 0.0
        try:
            discount = float(discount)
        except:
            discount = 0.0
        try:
            mode = str(mode)
        except:
            mode = 'Cash'
        try:
            datee = str(datee)
        except:
            today = date.today()
            datee=today.strftime("%d-%m-%Y")
        query.addBindValue(bill_no)
        query.addBindValue(name)
        query.addBindValue(address)
        query.addBindValue(contact)
        query.addBindValue(pan)
        query.addBindValue(amount)
        query.addBindValue(discount)
        query.addBindValue(mode)
        query.addBindValue(datee)
        if query.exec_():
            print("buy_silver table updated")
        else:
            print(query.lastError().text())

#-------------------------------------insertion into gst_gold table---------------------------------------

    def insert_into_gst_gold(self,bill_no,sgst,cgst,gst,datee):
        query =QSqlQuery()
        data = """INSERT INTO gst_gold(bill_no,sgst,cgst,gst,date)
                VALUES
                (?,?,?,?,?)"""
        query.prepare(data)
        try:
            bill_no =int(bill_no)
        except(ValueError,TypeError):
            bill_no =0
        try:
            sgst = float(sgst)
        except(ValueError,TypeError):
            sgst = 0.0
        try:
            cgst = float(cgst)
        except(ValueError,TypeError):
            cgst =0.0
        try:
            gst = float(gst)
        except(ValueError,TypeError):
            gst = 0.0
        try :
            datee = str(datee)
        except:
            today = date.today()
            datee = today.strftime("%d-%m-%Y")
        query.addBindValue(bill_no)
        query.addBindValue(sgst)
        query.addBindValue(cgst)
        query.addBindValue(gst)
        query.addBindValue(datee)
        if query.exec_():
            print("GST of gold Updated")
        else:
            print(query.lastError().text())


#--------------------------------------insertion into gst_silver table-------------------------------------

    def insert_into_gst_silver(self,bill_no,sgst,cgst,gst,datee):
        query =QSqlQuery()
        data = """INSERT INTO gst_silver(bill_no,sgst,cgst,gst,date)
                VALUES
                (?,?,?,?,?)"""
        query.prepare(data)
        try:
            bill_no =int(bill_no)
        except(ValueError,TypeError):
            bill_no =0
        try:
            sgst = float(sgst)
        except(ValueError,TypeError):
            sgst = 0.0
        try:
            cgst = float(cgst)
        except(ValueError,TypeError):
            cgst =0.0
        try:
            gst = float(gst)
        except(ValueError,TypeError):
            gst = 0.0
        try :
            datee = str(datee)
        except:
            today = date.today()
            datee = today.strftime("%d-%m-%Y")
        query.addBindValue(bill_no)
        query.addBindValue(sgst)
        query.addBindValue(cgst)
        query.addBindValue(gst)
        query.addBindValue(datee)
        if query.exec_():
            print("GST of silver Updated")
        else:
            print("Failed to update silver gst")

#---------------------------------insertion into Vyapari-----------------------------------------------

    def insert_into_vyapari(self,firm,name,address,contact,gst,bank,branch,ifsc,ac,category):
        query = QSqlQuery()
        data = """INSERT INTO vyapari(firm,name,address,contact,gst,bname,branch,ifsc,account,category)
                    VALUES(?,?,?,?,?,?,?,?,?,?)"""
        query.prepare(data)
        firm = firm if firm !='' else '-'
        name = name or '-'
        address = address or '-'
        contact = int(contact) or '-'
        gst = gst or '-'
        bank = bank or '-'
        branch = branch or '-'
        ifsc = ifsc or '-'
        ac = int(ac) or '-'
        query.addBindValue(firm)
        query.addBindValue(name)
        query.addBindValue(address)
        query.addBindValue(contact)
        query.addBindValue(gst)
        query.addBindValue(bank)
        query.addBindValue(branch)
        query.addBindValue(ifsc)
        query.addBindValue(ac)
        query.addBindValue(category)
        if query.exec_():
            print("Vyapari added as beneficiary")
        else:
            print("Unsuccessful vyapari operation")

#----------------------------------insertion into lot----------------------------------------------------

    def insert_into_lot(self,token,a,b,c,d,e,f,g,h,i,j,k,l,m):
        query = QSqlQuery()
        data = """INSERT INTO lot(token,name,item,category,weight,less,net,melting,wastage,hisab,classification,date,remark,status)
                  VALUES
                  (?,?,?,?,?,?,?,?,?,?,?,?,?,?)"""
        if not query.prepare(data):
            print(query.lastError().text())
        a = a if a else '-'
        b = b if b else 'mix'
        d = float(d) if d else 0.0
        e = float(e) if e else 0.0
        f = float(f) if f else 0.0
        g = float(g) if g else 0.0
        h = float(h) if h else 0.0
        i = float(i) if i else g+h
        l = l if l else '-'
        m = m if m else '-'
        query.addBindValue(token)
        query.addBindValue(a)
        query.addBindValue(b)
        query.addBindValue(c)
        query.addBindValue(d)
        query.addBindValue(e)
        query.addBindValue(f)
        query.addBindValue(g)
        query.addBindValue(h)
        query.addBindValue(i)
        query.addBindValue(j)
        query.addBindValue(k)
        query.addBindValue(l)
        query.addBindValue(m)
        if query.exec_():
            print('Successfully inserted lot')
            return True
        else:
            print(query.lastError().text())
            return False

#------------------------------------Update in lot Table----------------------------------------------

    def update_lot_table(self,token,classification,remark,status):
        query = QSqlQuery()
        data  = """UPDATE lot
                    SET classification = ?,
                    remark = ?,
                    status = ?
                    WHERE token = ?"""
        if not query.prepare(data):
            print(query.lastError().text())
            return False
        query.addBindValue(classification)
        query.addBindValue(remark)
        query.addBindValue(status)
        query.addBindValue(token)
        if query.exec_():
            print(f"{token} is updated")
            return True
        else:
            print(f"{token} is not updated")
            return False

#_--------------------------------delete from lot table-----------------------------------------------

    def delete_lot_from_table(self,token):
        query = QSqlQuery()
        data = """DELETE FROM lot WHERE token = ?"""
        if not query.prepare(data):
            print(query.lastError().text())
            return False
        query.addBindValue(token)
        if query.exec_():
            print(f'Successfully deleted token {token}')
            return True
        else:
            print(query.lastError().text())
            return False

#--------------------------------insert into karagir-------------------------------------------

    def insert_into_karagir(self,a,b,c,d,e,f,g,h,i,j):
        query = QSqlQuery()
        data = """INSERT INTO karagir(firm,name,address,contact,gst,bname,branch,ifsc,account,category)
                VALUES
                (?,?,?,?,?,?,?,?,?,?)"""
        if not query.prepare(data):
            print(query.lastError().text())
            return False
        a = a if a else '-'
        b = b if b else '-'
        c = c if c else '-'
        d = d if int(d) else '0'
        d =int(d)
        e = e if e else '-'
        f = f if f else '-'
        g = g if g else '-'
        h = h if h else '-'
        i = i if int(i) else '0'
        i =int(i)
        query.addBindValue(a)
        query.addBindValue(b)
        query.addBindValue(c)
        query.addBindValue(d)
        query.addBindValue(e)
        query.addBindValue(f)
        query.addBindValue(g)
        query.addBindValue(h)
        query.addBindValue(i)
        query.addBindValue(j)
        if query.exec_():
            print('Karagir inserted in table')
            return True
        else:
            print(query.lastError().text())
            return False

    def insert_into_dhadi(self,a,b,c,d,e,f,g,h,i,k,m,n):
        query = QSqlQuery()
        data = """INSERT INTO dhadi(token,name,item,weight,less,net,category,melting,classification,dhadi_weight,dhadi_less,dhadi_net,issue_date,entry_date,status,remark)
                  VALUES
                  (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"""
        if not query.prepare(data):
            print(query.lastError().text())
            return False
        l = '-'
        j = '-'
        j1 = '-'
        j2 = '-'
        query.addBindValue(a)
        query.addBindValue(b)
        query.addBindValue(c)
        query.addBindValue(d)
        query.addBindValue(e)
        query.addBindValue(f)
        query.addBindValue(g)
        query.addBindValue(h)
        query.addBindValue(i)
        query.addBindValue(j)
        query.addBindValue(j1)
        query.addBindValue(j2)    
        query.addBindValue(k)
        query.addBindValue(l)
        query.addBindValue(m)
        query.addBindValue(n)
        if not query.exec_():
            print(query.lastError().text())
            return False
        else:
            print('Dhadi added successfully')
            return True

#-----------------------------Update from dhadi table------------------------------------------------

    def update_dhadi_status(self,t,n,a,b,c,d,e,f):
        query = QSqlQuery()
        query1 = QSqlQuery()
        data1 = """SELECT name FROM dhadi WHERE token = ?"""
        if not query1.prepare(data1):
            print(query1.lastError().text())
            return False
        query1.addBindValue(t)
        if not query1.exec_():
            print(query1.lastError().text())
            return False
        if query1.next():
            name = query1.value(0)
        query1.clear()
        data1 = """SELECT remark FROM dhadi WHERE token = ?"""
        if not query1.prepare(data1):
            print(query1.lastError().text())
            return False
        query1.addBindValue(t)
        if not query1.exec_():
            print(query1.lastError().text())
            return False
        if query1.next():
            remark = query1.value(0)

        data = """UPDATE dhadi SET 
                name = ?,
                dhadi_weight = ?,
                dhadi_less = ?,
                dhadi_net = ?,
                entry_date = ?,
                status = ?,
                remark = ?
                WHERE token = ?"""
        if not query.prepare(data):
            print(query.lastError().text())
            return False
        a =  float(a) if a else 0.0
        b =  float(b) if b else 0.0
        c =  float(c) if c else 0.0
        if n == '':
            n = name
        if f == '':
            f = remark
        else:
            f = f"{remark}\n{f}"
        query.addBindValue(n)
        query.addBindValue(a)
        query.addBindValue(b)
        query.addBindValue(c)
        query.addBindValue(d)
        query.addBindValue(e)
        query.addBindValue(f)
        query.addBindValue(t)
        if not query.exec_():
            print(query.lastError().text())
            return False
        else:
            print(f'{t} updated successfully in dhadi')
            return True

#-------------------------------Delete from table dhadi---------------------------------------------

    def delete_dhadi(self,val,index):
        query = QSqlQuery()
        if index == 0:
            data ="""DELETE FROM dhadi WHERE token = ?"""
        else:
            data = """DELETE FROM dhadi WHERE LOWER(name) = ?"""
        if not query.prepare(data):
            print(query.lastError().text())
            return False
        query.addBindValue(val)
        if not query.exec_():
            print(query.lastError().text())
            return False
        else:
            print(f'{val} deleted successfully from dhadi')
            return True

#--------------------------------DISPLAYING TABLES----------------------------------------------

    def select_table(self,table_name):
        data = f"SELECT * FROM {table_name}"
        query = QSqlQuery()
        query.exec_(data)
        record = query.record()
        cols = record.count()
        headers = [record.fieldName(i) for i in range(cols)]

        # Collect all rows first to calculate dynamic column widths
        rows = []
        while query.next():
            rows.append([str(query.value(i)) for i in range(cols)])

        if not rows:
            print(f"\nTable '{table_name}' is currently empty.\n")
            return

        # Calculate max width for each column dynamically
        widths = [len(h) for h in headers]
        for row in rows:
            for i, val in enumerate(row):
                widths[i] = max(widths[i], len(val))

        # Generate structural dividers
        divider = "+" + "+".join(["-" * (w + 2) for w in widths]) + "+"
        
        # Print Header
        print(f"\n[TABLE: {table_name.upper()}]")
        print(divider)
        header_row = "|" + "|".join([f" {headers[i]:<{widths[i]}} " for i in range(cols)]) + "|"
        print(header_row)
        print(divider)

        # Print Data Rows
        for row in rows:
            data_row = "|" + "|".join([f" {row[i]:<{widths[i]}} " for i in range(cols)]) + "|"
            print(data_row)
            
        print(divider + "\n")

    def delete_table(self,table_name):
        data = f'DROP TABLE IF EXISTS {table_name}'
        data1 = f"DELETE FROM sqlite_sequence WHERE name ='{table_name}'" 
        query = QSqlQuery()
        if not query.exec_(data):
            print(f"Unable to perform delete on {table_name}")
        else:
            print(f"delete performed on {table_name}")
        query.clear()
        if not query.exec_(data1):
            print(f"Unsuccessful deletetion for {table_name}")
        else:
            print(f"{table_name} is deleted from schema")


#d = Db_Manager()