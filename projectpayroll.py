def attendance():
    while True:
        print("1 Enter attendance data")
        print("2 Exit")
        ch = int(input("Enter choice: "))
        if ch == 1 :
            while True:
                import mysql.connector as m
                c = m.connect(host = "localhost",user = "root",passwd = "1234",database = "payroll_system")
                cur = c.cursor()
                from datetime import date,time,datetime
                today = date.today() # TAKING CURRENT DATE
                print("__________________________________________",today,"________________________________________________________")
                em_id = input("Enter eployee id: ")
                ename = input("Enter employee name: ")
                cur.execute("select * from employee")
                data = cur.fetchall()
                datapresent = 0
                alreadyexist = 0
                for i in data:
                    if i[0] == em_id.upper():
                        if i[1] == ename.upper():
                            datapresent = 1
                    else:
                        continue
                current_time = datetime.now().time()
                time1 = current_time.strftime("%H:%M:%S")
                cur.execute("select * from tempattendance")
                tempdata = cur.fetchall()
                for i in tempdata :
                    if i[0] == em_id:
                        cur.execute("update tempattendance set leaving_time = %s where eid = %s",(time1,em_id))
                        print("Bye sir")
                        alreadyexist = 1
                        c.commit()
                        break
                    else:
                        continue
                if alreadyexist == 1: 
                    break   
                elif datapresent == 1 and alreadyexist == 0:
                    try:
                        cur.execute('insert into tempattendance(eid,ename,entry_time,date) values(%s,%s,%s,%s)',(em_id,ename,time1,today))
                        c.commit()
                        print("attendance marked")
                        break
                    except Exception as e:
                        print(e)      
                elif datapresent == 0:
                    print("-------------------------------------------no employee found-----------------------------------------------")
                    print("---------------------------------------kindly check your details------------------------------------------------")
                    break
        elif ch == 2:
                while True:
                    password = int(input("enter management password"))
                    if password == 9898:
                        import mysql.connector as m
                        c = m.connect(host = "localhost",user = "root",passwd = "1234",database = "payroll_system")
                        cur = c.cursor()
                        from datetime import time
                        time3 = time(9,30,0)
                        time4 = time(17,30,0)
                        t1 = time3.strftime("%H:%M:%S")
                        t2 = time4.strftime("%H:%M:%S")
                        cur.execute("select * from tempattendance")
                        k = cur.fetchall()
                        att = 0
                        try:
                            for i in k:
                                    if i[2] > t1 and i[3]<t2:
                                        att = 1/2
                                    elif i[3] < t2 and i[2] >=t1:
                                        att = 1/2
                                    elif i[2] > t1 and i[3] < t2:
                                        att = 1/2
                                    elif i[2]<=t1 and i[3] >= t2:
                                        att = 1
                                    else:
                                        att = 0   
                                    cur.execute("insert into attendance values(%s,%s,%s,%s)",(i[0],i[1],att,i[4]))
                            cur.execute("delete from tempattendance")
                            c.commit()
                            exit()
                        except Exception as e :
                            exit()
                    else:
                        print("wrong password")
                        break
        else:
            print("Wrong choice")
            continue

def salary():
    import csv
    import mysql.connector as m
    c = m.connect(host = "localhost",user = "root",passwd = "1234",database = "payroll_system")
    cur = c.cursor()
    cur.execute("select * from employee")
    data = cur.fetchall()
    cur.execute("select * from allowance")
    allodata = cur.fetchall()
    cur.execute("select * from deduction")
    deducdata = cur.fetchall()
    for i in data:
        d = {}
        emid = i[0]
        ename = i[1]
        de = i[2]
        dep = i[3]
        pay = i[4]
        salary = i[5]/12
        cur.execute("select eid,emp_name,sum(attendance) from attendance group by eid,emp_name")
        attdata = cur.fetchall()
        for x in attdata:
            if x[0].upper() ==  emid:
                if x[1].upper() == ename:
                    att = x[2]
                    break
            else:
                att = 0
        attsalary = (salary/28)*att
        for j in allodata:
            try:
                allowance = j[0]
                try:
                    if j[3] == pay:
                        allowance_offered = salary*(j[1]/100)
                        d[allowance]=allowance_offered
                except:
                    if j[3] == pay:
                        allowance_offered = j[2]
                        d[allowance]=allowance_offered
            except:
                print("not inserting ",allowance," allowane")
                continue
        d1 = {}
        for s in deducdata:
            try:
                deduction = s[0]
                try:
                    if s[3] == pay:
                        deduction_amount = salary*(s[1]/100)
                        d1[deduction]=deduction_amount
                except:
                    if s[3] == pay:
                        deduction_amount = j[2]
                        d1[deduction]=deduction_amount
            except:
                print("not inserting ",deduction," duduction")
                continue     
        total_allowances = sum(d.values())
        l1 = list(d.keys())
        l2 = list(d1.keys())
        l3 = list(d.values())
        l4 = list(d1.values())
        total_deduction = sum(d1.values())
        if att >= 10:  
            net_salary = attsalary+total_allowances-total_deduction
        else:
            net_salary = 0
        with open("salary.csv","a",newline = "") as f:
            cf = csv.writer(f)
            try:
                if f.tell() == 2 :
                    cf.writerow(["emid"]+["ename"]+["designation"]+["department"]+l1+l2+["net_salary"])
            except :
                continue
            cf.writerow([emid]+[ename]+[de]+[dep]+l3+l4+[net_salary])           
    print("salary record inserted")
    cur.execute("delete from attendance")
    c.commit()

def update():
    import mysql.connector as m
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    table_name = input("Enter table name: ")
    e_id = input("Enter employee id: ")
    column_name = input("Enter column name to update: ")
    q = "DESCRIBE {}".format(table_name)
    cur.execute(q)
    table_info = cur.fetchall()
    try:
        for i in table_info:
            if i[0] == column_name:
                data_type = i[1]
                if data_type in ("int", "float", "decimal"):
                    print("ok")
                    new_value = int(input("Enter new value for {}: ".format(column_name)))
                else:
                    new_value = input("Enter new value for {}: ".format(column_name))
                update_query = "UPDATE {} SET {} = %s WHERE eid = %s".format(table_name, column_name)
                cur.execute(update_query, (new_value, e_id))
        print("Record updated successfully ")
        c.commit()
    except Exception as e:
        print("Error:", e)

def check():
    import mysql.connector as m 
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    em_id = input("Enter employee id: ")
    cur.execute("select * from employee")
    data = cur.fetchall()
    dataexist = 0
    correct_passwd = 0
    cur.execute("select * from passwd")
    passwd = cur.fetchall()
    for i in data:
        if i[0] == em_id.upper() :
            dataexist = 1
        else:
            continue
    if dataexist ==1:
        password = int(input("enter password"))
        for j in passwd:
            if j[2]==password:
                correct_passwd = 1
            else:
                continue
        if correct_passwd == 1:
            cur.execute("SELECT * FROM employee WHERE eid = %s",(em_id,))
            for i in cur:
                print("employee id: ",i[0])
                print("name: ",i[1])
                print("designation: ",i[2])
                print("department: ",i[3])
                print("paylevel: ",i[4])
                print("salary: ",i[5])
                print("date of joining:",i[6])
        else:
            print("wrong password")
    else:
        print("wrong details")

def addemp():
    import mysql.connector as m 
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    password = int(input("Enter management password"))
    from datetime import date
    d = date.today()
    data_imserted = 0
    if password == 9898:
        eid = input("Enter employee id: ")
        emp_name = input("Enter employee name: ")
        designation = input("enter designation")
        cur.execute("select * from salary")
        data = cur.fetchall()
        for i in data:
            try:
                if i[1] == designation:
                    department = i[0]
                    paylevel = i[2]
                    salary = i[3]
                    cur.execute("insert into employee values(%s,%s,%s,%s,%s,%s,%s)",(eid.upper(),emp_name.upper(),designation.lower(),department.lower(),paylevel,salary,d))
                    c.commit()
                    data_inserted = 1
            except Exception as e:
                print("error: ",e)
    else:
        print("wrong password")
    try:
        if data_inserted == 1:
            while True:
                try:
                    import random
                    passwd = random.randint(100,99999)
                    cur.execute("insert into passwd values(%s,%s,%s)",(eid.upper(),emp_name.upper(),passwd))
                    c.commit()
                    print("record added succesfully")
                    print("password: ",passwd)
                    break
                except:
                    continue
    except:
        exit()
        
def removeemp():
    import mysql.connector as m 
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    password = int(input("Enter management password"))
    d = 0
    if password == 9898:
        eid = input("Enter employee id: ")
        emp_name = input("Enter employee name: ")
        cur.execute("select * from employee")
        for i in cur:
            if i[0] == eid.upper():
                cur.execute("delete from employee where eid = '{}' ".format(eid.upper()))
                cur.execute("delete from passwd where eid = '{}' ".format(eid.upper()))
                c.commit()
                print("record deleted successfully")
                d = 1
            else:
                continue
        if d == 0:
            print("record already not exist")
    else:
        print("wrong password")

def insert():
    import mysql.connector as m 
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    cur.execute("Select * from employee")
    k = cur.fetchall()
    from datetime import date
    for i in k:
        d = date.today()
        cur.execute("insert into attendance values(%s,%s,%s,%s)",(i[0],i[1],28,d))
        c.commit()

def checkemp():
    import mysql.connector as m 
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    em_id = input("Enter employee id: ")
    cur.execute("select * from employee")
    data = cur.fetchall()
    cur.execute("SELECT * FROM employee WHERE eid = %s",(em_id,))
    for i in cur:
        print("employee id: ",i[0])
        print("name: ",i[1])
        print("designation: ",i[2])
        print("department: ",i[3])
        print("paylevel: ",i[4])
        print("salary: ",i[5])
        print("date of joining:",i[6])

def attendance_list():
    import mysql.connector as m 
    c = m.connect(host="localhost", user="root", passwd="1234", database="payroll_system")
    cur = c.cursor()
    cur.execute("Select eid,emp_name,sum(attendance) as 'Total attendance' from attendance group by eid,emp_name")
    data = cur.fetchall()
    if len(data) == 0:
        print("no data to show")
    else:
        for i in data:
            print(i)

print("...................................WELCOME TO PAYROLL MANAGEMENT SYSTEM..........................................")
while True:
    print("1 Make salary sheet")
    print("2 Check employee data")
    print("3 Add employee data")
    print("4 Remove employee data")
    print("5 Update employee record")
    print("6 Check attendance list")
    print("7 Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        salary()
        insert()
    elif ch == 2:
        checkemp()
    elif ch == 3:
        addemp()
    elif ch == 4:
        removeemp()
    elif ch == 5:
        update()
    elif ch == 6:
        attendance_list()
    elif ch == 7:
        exit()
    else:
        print("wrong choice")

