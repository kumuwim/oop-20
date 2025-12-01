#1 masala
class Car:
    def __init__(self,model,year):
        self.model=model
        self.year=year
    def __str__(self):
        return f"mashinaning modeli: {self.model}  yili: {self.year} "
malumot=Car("Malibu 2",2017)
print(malumot.model)   
print(malumot.year) 
print(malumot)

#2 masala
class Student:
    def __init__(self,name,age):
        self.ism=name
        self.yosh=age
    def __str__(self):
        return f"assalomu aleykum {self.ism} lashara , sizni yoshngiz {self.yosh}"  
malumot1=Student("mubina", 99)   
print(malumot1) 


#3 masala
class Rectangle:
    def __init__(self,width,length):
        self.length=length
        self.width=width
    def area(self):
        return self.length * self.width    
Rectangle1=Rectangle(70,75)    
print (Rectangle1.area())

        

#4 masala
class Phone:
    def __init__(self,model,memory):
        self.model=model
        self.memory=memory
        print("telifon yaratildi")

malumot3=Phone("iphone 17","512 GB")    
print(malumot3.model,"hotirasi: ",malumot3.memory)  

#5 masala
class Bankacaunt:
    def __init__(self,balns):
        self.balns=balns
        
    def __str__(self):
        return f" hisob ochildi sizning balansingz:  {self.balns}"  
balns1=Bankacaunt("1000$")  
print(balns1)        
        
#6 masala
class Store:
    tax=12
    def __init__(self,name,mahsulotlarsoni):
        self.name=name
        self.mahsulotlarsoni=mahsulotlarsoni
    def __str__(self):
        return f"mahsulot nomi:  {self.name}, mahsulotsoni:  {self.mahsulotlarsoni}"
    
    def info(self):
        return f"bizning mahsulotmiz:{self.name},  ularning soni:{self.mahsulotlarsoni}"

store1=Store("pichoq", 70)
print(store1.name, store1.mahsulotlarsoni)  
print(store1)  
print(store1.info())  


#7 masala
class School:
    country="uzbekiston"
    def __init__(self,nomi,oquvchilar_soni):
        self.nomi=nomi
        self.oquvchilar_soni=oquvchilar_soni
    def __str__(self):
        return f"maktabimiz nomi:{self.nomi}, oquvchilarimiz soni:{self.oquvchilar_soni}"

malumotlari=School("155-maktab", "2 mln")      
malumotlari2=School("bunyodkor", 1200)  

print(malumotlari.nomi, malumotlari.oquvchilar_soni)
print(malumotlari.country)
print(malumotlari2.nomi,  malumotlari2.oquvchilar_soni)
print(malumotlari2.country)


#8 masala
class Worker:
     company="google"
     def __init__(self,isim,lavozm):
         self.isim=isim
         self.lavozm=lavozm
     def __str__(self):
         return f" sizning ismingiz:{self.isim}, sizning lavozimingiz {self.lavozm} "   
odam1=Worker("Ali","beckend")   
odam2=Worker("Alyosha","fronted")   

print(odam1.company)
print(odam1.isim, odam1.lavozm)


print(odam2.company)
print(odam2.isim, odam2.lavozm)


#9 masala
class Car:
    count=0
    def __init__(self,nomi,modeli,matori):
        self.nomi=nomi
        self.modeli=modeli
        self.matori=matori
        Car.count+=1

car1=Car("BMW", "M5", "4.4L V8")
car2=Car("Chevrolet", "Malibu2", "2.0L I4")
car3=Car("Kia", "Sorento", "3.5L V6")

print("mashina nomi:",car1.nomi,", mashina modelai:",car1.modeli,", mashina matori:",car1.matori)
print("mashina nomi:",car2.nomi,", mashina modelai:",car2.modeli,", mashina matori:",car2.matori)
print("mashina nomi:",car3.nomi,", mashina modelai:",car3.modeli,", mashina matori:",car3.matori)

print("yaratilgan mashinalar soni: ",Car.count )

    

#10 masala
class University :
    max_students=1000
    def __init__(self,talaba_nomi,yonalishi):
        self.talaba_nomi=talaba_nomi
        self.yonalishi=yonalishi
    def __str__(self):
        return f"talaba nomi: {self.talaba_nomi}, uning yonalishi {self.yonalishi}"    
odamcha1=University("mubina","infarmatika")
odamcha2=University("kamron","matematika")

print(odamcha1.talaba_nomi)
print(odamcha1.yonalishi)
print(odamcha1.max_students)
        
print(odamcha2.talaba_nomi)
print(odamcha2.yonalishi)
print(odamcha2.max_students)

#11 masala
class Math_op:
    def multiply (self,a,b=1):
        return a*b
m=Math_op()
print(m.multiply(5,10))



#12 masala
class Employee:
    def __init__(self,name,salary):
        self.ism=name
        self.oylik=salary
    def update_salary (self,new_salary):
         self.oylik=new_salary    
malumot=Employee("mubina",100000)
print(malumot.ism, malumot.oylik)
malumot.update_salary( 200000)
print("yengi oyligi:",malumot.oylik)


#13 masala
class User:
       def init(self,re1,re2,re3):
         self.re1=re1
         self.re2=re2
         self.re3=re3
       def ban(self,reason="unknown"):
         return f"birinchisi:{self.re1}, ikkinchisi:{self.re2}, uchinchisi:{self.re3} va {reason}"
use=User("lmnofg","khjglf","ndfh")
print(use.ban())



#14 masala
class Temperature:
    def __init__(self,value):
        self.value=value
    def  increase(self,value=1):    
        self.value+=self.value  

tempiratura=Temperature(70)

print("tempiratura",tempiratura.value)
tempiratura.increase()
print(tempiratura.value)



#15 masala
class Calkulyatr:
    def add (self,a,b=0):
        return a+b
son=Calkulyatr()   
print(son.add(56,30))


#16 masala
class Bus:
     max_seats=50
     def init(self,b1,b2,b3):
         self.avt1=b1
         self.avt2=b2
         self.avt3=b3
     def add_passenger(self,count=0):
         return f"passenger1:{self.avt1}, passenger2:{self.avt2}, passenger3:{self.avt3} va umumiy passangers:{count+self.avt1+self.avt2+self.avt3}"
passenger=Bus(1,2,3)
print(passenger.add_passenger())


#17 masala
class Restaurant:
    def order(self, price, fee=5):
        return price+fee
nmadr=Restaurant()
print(nmadr.order(150000,40))
print(nmadr.order(150000))

#19 masala
class Team:
    max_players=11
    def add_player(self,name, role='player'):
        return f"O'yinchining ismi: {name}, vazifasi esa {role}. Maximal o'yinchilar soni {self.max_players}"
    
p=Team()
print(p.add_player("Cristiano Messi","murabbiy"))
p1=Team()
print(p1.add_player("Lianel Ronaldo"))


#20 masala
class Library:
    default_limit=3
    def add_book(self,name,limit=default_limit):
        return f'Kitob nomi: {name} limiti: {limit}'
l=Library()
print(l.add_book("kema",4))

l1=Library()
print(l1.add_book("oq"))




    
        







        

    
        
        


        