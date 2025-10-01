#while True:
#    number=int(input('Enter a number, please. \n'))
#
#    if number % 2==0:
#        print(f'the number {number} entered is ever')
#    else:
#        print(f'The number {number} entered is odd')


#Formulario de login con usuario y clave por defecto

# userDefault='admin'
# passwordDefault=1234

# user= input('enter the user of the account. \n')
# password=input('enter the password of the account \n')

# if user==userDefault and password==passwordDefault:
#     print('You are allowed to come to the system')
# else:
#     print('You are not user of the system')


#Crear una lista en la que el usuario ingrese un rango de numero y de la suma todos los numeros en ese rango

# repository = list()
# ramdomNumber=int(input('Enter a number please \n'))
# for i in range(ramdomNumber):
#     repository.append[i]

#     for i in repository:
#         sum=sum+i

#     print(f'the total sum is| {sum}')


#crear un programa bancario que tenga como opcion 1:ingresar dinero 2:retirar dinero 3:consultar saldo 4:salir 

#saldo inicial 0
# saldo=1000
# while True:
#     print('Welcome to the ATM')
#     print('1: Deposit money')
#     print('2: Withdraw money')
#     print('3: Check balance')
#     print('4: Exit')

#     opcion=int(input('Enter the option you wish to perform \n'))

#     if opcion==1:
#         ingreso=int(input('Enter the amount of money you wish to deposit \n'))
#         saldo+=ingreso
#         print(f'Your new balance is {saldo}')
#     elif opcion==2:
#         retiro=int(input('Enter the amount of money you wish to withdraw \n'))
#         if retiro>saldo:
#             print('You do not have enough balance to perform this operation \n')
#         else:
#             saldo-=retiro
#             print(f'Your new balance is {saldo} \n')
#     elif opcion==3:
#         print(f'Your current balance is {saldo} \n')
#     elif opcion==4:
#         print('Thank you for using the ATM \n')
#         break
#     else:
#         print('Invalid option, please try again \n')



#Clase estudiante
# class Student:
#     def __init__(self, name, course='AI'):
#         print('The student has been registered....')
#         self.name=name
#         self.course=course
#     def dataStudent(self):
#         print(f'The name of the student is: {self.name} and the course is: {self.course}')
#         return

# Student1=Student('Jerson')
# Student2=Student('Ana','Distributed Systems')

# Student1.dataStudent()
# Student2.dataStudent()



class Student:
    def __init__(self, name, course='AI'):
        print('The student has been registered....')
        self.name=name
        self.course=course
    def dataStudent(self, status='No active'):
        print(f'The name of the student is: {self.name} and the course is: {self.course}')
        return

Student1=Student('Jerson', 'No active')
Student2=Student('Ana','Distributed Systems')

Student1.dataStudent()
Student2.dataStudent()