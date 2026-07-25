class Student:
    def __init__(self,firstname,lastname,email,studentid,address,mobilenumber,subjectlearning,gpa,datejoined) :
        self.firstname = firstname
        self.lastname = lastname
        self.email = email
        self.studentid = studentid
        self.address = address
        self.mobilenumber = mobilenumber
        self.subjectlearning = subjectlearning
        self.gpa= gpa
        self.datejoined = datejoined
    def fullname(self):
        print(self.firstname+" "+self.lastname)
    def changeaddress(self,newaddress):
        self.address= newaddress
        print("Address has Changed Successfully as ,")
        print(self.address)
    def changenumber(self,newnumber):
        self.mobilenumber=newnumber
        print("Your Number is Changed Successfully as ,")
        print(self.mobilenumber)
    def getgpa(self):
        print("Your gpa is :",self.gpa)

student1=Student("Megha","Vardhan","damamegha3006",608,"Tirupati",8331840305,"Machine Learning",9.9,"30-06-2006")
student1.fullname()
student1.changeaddress("Tirumala")
student1.changenumber("7305952063")
student1.getgpa()

