import datetime

from django.shortcuts import render
import sqlite3

# Create your views here.
def loadpage(request):
    return render(request,"home.html")

def loadaboutpage(request):
    return render(request,"about.html")

def loadservicepage(request):
    return render(request,"services.html")

def loadcareerpage(request):
    return render(request,"career.html")

def loadloginpage(request):
    return render(request, "signin.html")

def loadregistrationpage(request):
    return render(request,"newuser.html")


def loadcontactpage(request):
    return render(request,"contact.html")

def loadtutorsignuppage(request):
    return render(request,"tutorsignup.html")

def loadschoolsignuppage(request):
    return render(request,"schoolsignup.html")

def loadcollegesignuppage(request):
    return render(request,"collegesignup.html")

def loadtutordashboardpage(request):
    return render(request,"tutordashboard.html")

def loadschooldashboardpage(request):
    return render(request,"schooldashboard.html")

def loadcollegedashboardpage(request):
    return render(request,"collegedashboard.html")

def loadcompanyloginpage(request):
    return render(request,"companylogin.html")

def loadcompanydashboardpage(request):
    return render(request,"companydashboard.html")

def tutorsignupdb(request):
    userid=request.POST['uid']
    password = request.POST['pass']
    fullName = request.POST['fnm']
    gender = request.POST['gen']
    contact = request.POST['cont']
    mail = request.POST['mail']
    address = request.POST['addr']
    city = request.POST['city']
    pincode = request.POST['pin']
    dob = request.POST['dob']
    qualification = request.POST['quali']
    skills = request.POST['skills']

    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into tutorsignuptable values(?,?,?,?,?,?,?,?,?,?,?,?)"
    values =(userid,password,fullName,gender,contact,mail,address,city,pincode,dob,qualification,skills)
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request,"signin.html")

def schoolsignupdb(request):
    userid=request.POST['uid']
    password = request.POST['pass']
    fullName = request.POST['fnm']
    gender = request.POST['gen']
    contact = request.POST['cont']
    mail = request.POST['mail']
    address = request.POST['addr']
    city = request.POST['city']
    pincode = request.POST['pin']
    dob = request.POST['dob']
    school = request.POST['school']
    standard = request.POST['std']
    medium = request.POST['med']
    board = request.POST['board']

    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into schoolsignuptable values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
    values =(userid,password,fullName,gender,contact,mail,address,city,pincode,dob,school,standard,medium,board)
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request,"signin.html")

def collegesignupdb(request):
    userid =request.POST['uid']
    password = request.POST['pass']
    fullName = request.POST['fnm']
    gender = request.POST['gen']
    contact = request.POST['cont']
    mail = request.POST['mail']
    address = request.POST['addr']
    city = request.POST['city']
    pincode = request.POST['pin']
    dob = request.POST['dob']
    uniname = request.POST['uninm']
    clgname = request.POST['clgnm']
    degree = request.POST['deg']
    branch = request.POST['branch']
    semester = request.POST['sem']

    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into collegesignuptable values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
    values =(userid,password,fullName,gender,contact,mail,address,city,pincode,dob,uniname,clgname,degree,branch,semester)
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request,"signin.html")

def signindb(request):
    userid= request.POST['userid']
    password = request.POST['pass']
    post = request.POST['post']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    if(post=='Tutor'):
        sql ="select * from tutorsignuptable where id=? and password=?"
        values = (userid, password)
        operation.execute(sql, values)
        if operation.fetchone():
            return render(request, "tutordashboard.html")
        else:
            return render(request, "signin.html")
    elif(post=="School Student"):
        sql = "select * from schoolsignuptable where id=? and password=?"
        values = (userid, password)
        operation.execute(sql, values)
        if (operation.fetchone()):
            return render(request, "schooldashboard.html")
        else:
            return render(request, "signin.html")
    elif(post=='College Student'):
        sql = "select * from collegesignuptable where id=? and password=?"
        values = (userid, password)
        operation.execute(sql, values)
        if (operation.fetchone()):
            return render(request, "collegedashboard.html")
        else:
            return render(request, "signin.html")
    return render(request, "signin.html")
    con.close();

def clonerequest(request):
    return render(request,"tutorclonerequest.html")

def orderclonedb(request):
    tutorid=request.POST['tid']
    quantity = request.POST['q']

    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into tutorordertable(tutorid,quantity,dateoforder,status) values(?,?,?,?)"
    values =(tutorid,quantity,datetime.datetime.now(),"under process")
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request,"tutorclonerequest.html")

def tutorrequest(request):
    return render(request, "studenttutorrequest.html")

def ordertutordb(request):
    studentid=request.POST['sid']
    subjectname = request.POST['sbjnm']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into studentordertable(studentid,subjectnm,dateoforder) values(?,?,?)"
    values =(studentid,subjectname,datetime.datetime.now())
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request,"studenttutorrequest.html")

def complain(request):
    return render(request, "tutorcomplain.html")

def tutorcomplaindb(request):
    tutorid=request.POST['tid']
    complain = request.POST['complain']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into tutorcomplaintable(tutorid,complain,dateofcomplain,status) values(?,?,?,?)"
    values =(tutorid,complain,datetime.datetime.now(),"under process")
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request,"tutorcomplain.html")

def studentcomplain(request):
    return render(request, "studentcomplain.html")

def studentcomplaindb(request):
    studentid=request.POST['sid']
    complain = request.POST['complain']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql="insert into studentcomplaintable(studentid,complain,dateofcomplain,status) values(?,?,?,?)"
    values =(studentid,complain,datetime.datetime.now(),"under process")
    operation.execute(sql, values)
    con.commit();
    con.close();
    return render(request, "studentcomplain.html")

def companylogindb(request):
    id= request.POST['id']
    password = request.POST['pass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from companylogintab where id=? and password=?"
    values = (id, password)
    operation.execute(sql, values)
    if operation.fetchall():
        return render(request, "companydashboard.html")
    else:
        return render(request, "companylogin.html")
    con.close();

def companypassword(request):
    return render(request, "companypassword.html")

def loadCmpPasswordCode(request):
    userid= request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from companylogintab where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if(newPassword==confirmNewPassword):
            sql = "update companylogintab set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit();
            return render(request, "companylogin.html")
        else:
            return render(request, "companypassword.html",{'msg':'new password and confirm new password does not match'})
    else:
        return render(request, "companypassword.html",{'msg1':'Invalid id/old password'})
    con.close();

def tutorpassword(request):
    return render(request, "tutorpassword.html")

def loadTutorPasswordCode(request):
    userid= request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from tutorsignuptable where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if(newPassword==confirmNewPassword):
            sql = "update tutorsignuptable set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit();
            return render(request, "signin.html")
        else:
            return render(request, "tutorpassword.html")
    else:
        return render(request, "tutorpassword.html")
    con.close();

def schoolpassword(request):
    return render(request, "schoolstupassword.html")

def loadSchoolPasswordCode(request):
    userid= request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from schoolsignuptable where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if(newPassword==confirmNewPassword):
            sql = "update schoolsignuptable set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit();
            return render(request, "signin.html")
        else:
            return render(request, "schoolstupassword.html")
    else:
        return render(request, "schoolstupassword.html")
    con.close();

def collegepassword(request):
    return render(request, "collegestupassword.html")

def loadCollegePasswordCode(request):
    userid= request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from collegesignuptable where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if(newPassword==confirmNewPassword):
            sql = "update collegesignuptable set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit();
            return render(request, "signin.html")
        else:
            return render(request, "collegestupassword.html")
    else:
        return render(request, "collegestupassword.html")
    con.close();

def loadtutorrequest(request):
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from tutorordertable"
    operation.execute(sql)
    records = operation.fetchall()
    return render(request, "viewclonerequest.html",{'list':records})

def loadstudentrequest(request):
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from studentordertable"
    operation.execute(sql)
    records = operation.fetchall()
    return render(request, "viewstudentrequest.html",{'list':records})

def loadtutorcomplain(request):
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from tutorcomplaintable"
    operation.execute(sql)
    records = operation.fetchall()
    return render(request, "viewtutorcomplain.html", {'list':records})

def loadstudentcomplain(request):
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from studentcomplaintable"
    operation.execute(sql)
    records = operation.fetchall()
    return render(request, "viewstudentcomplain.html", {'list':records})

def deleteaccount(request):
    return render(request, "deletetutoraccount.html")

def deletetutoraccdbcode(request):
    tutorid = request.POST['tid']
    password = request.POST['pass']
    con = sqlite3.connect("db.sqlite3")
    operation=con.cursor()
    sql = "select * from tutorsignuptable where id=? and password=?"
    values = (tutorid, password)
    operation.execute(sql, values)
    if operation.fetchone():
        sql = "delete from tutorsignuptable where id=? and password=?"
        values = (tutorid, password)
        operation.execute(sql, values)
        con.commit();
        return render(request, "signin.html",{'msg':'Invalid id/old password'})
    con.close();
