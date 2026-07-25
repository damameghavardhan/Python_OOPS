class Faculty:
    def __init__(self,firstname,lastname,email,facultyid,address,mobilenumber,subjectsteaching,salary,datejoined):
        self.firstname = firstname
        self.lastname = lastname
        self.email = email
        self.facultyid = facultyid
        self.address = address
        self.mobilenumber = mobilenumber
        self.subjectsteaching = subjectsteaching
        self.salary = salary
        self.datejoined = datejoined
    def getFullName(self):
        print("Faculty Full Name :")
        print(self.firstname+" "+self.lastname)


    def changeAddress(self,newaddress):
        self.address = newaddress
        
        print("Your Address has succesfully changed as , ")
        print(self.address)


    def changeNumber(self,newnumber):

        self.mobilenumber = newnumber  
        print("Your Number is successfully changed as ,")
        print(self.mobilenumber)             


    def getSalary(self):
        print("Your Salary Details :")
        print(self.salary)

faculty1=Faculty("Megha","Vardhan,","damamegha3006@gmail.com",608,"Hyderabad",87667,"Python",500000,"01-01-2026")
faculty1.getFullName()
faculty1.changeAddress("Vijayawada")
faculty1.changeNumber("999999999999")
faculty1.getSalary()