a=5

b=3.5 

name="VALENCIA"

is_active=True

print(a,b,name,is_active)

print(type(a))
print(type(name))
print(type(is_active))

device='router'
id=101

print(f'Device: {device} and ID:{id}')


#operaciones aritmeticas
numeroa=2
numerob=3

# FORMAS DE IMPRIMIR EL RESULTADO
#result=numeroa+numerob
#print(f'la suma es: {result}')

print("La suma es: ", numeroa+numerob)
print("La resta es: ", numeroa-numerob)
print("La divición es: ", numeroa/numerob)
print("La multiplicación es: ", numeroa*numerob)
print("La potencia es: ", numeroa**numerob)
print("El modulo/cociente es: ", numeroa//numerob)


#STRIN
print("STRINGS")
name="jerson valencia"
print(name.upper())
print(name.capitalize())
name2=name.upper()
print(name2)
print(name2.lower())

#Extraer el primer y ultimo caracter
language='PYTHON'
print(language[0])
print(language[-1])
print(len(language)) #longitud o número de caracteres


#Contenedor/LIST/listas
print("#LIST/lista")
devices=['router','switch','cable', 45, True, False]
print(len(devices))

#extraer datos de la lista
print(devices[0])
print(devices[-1])

devices.append('Server')
print(devices)


#crear unu nuevo contenedor lista
names=list()
names.append('jerson')
names.append('carlos')
names.append('jose')
names.append('pedro')
print(names)
names[1]='sebastiac'
print(names)
print(names.pop()) #extrea el ultimo elemento y lo elimina del conjunto 
print(names)

numbers=list(range(10)) #nueva lista
print(numbers)
selecterdnumbers=numbers[2:4] #extraer los indices 2, 4
print(selecterdnumbers)

print(numbers[:-1]) #imprime todos menos el ultimi elemento
print(numbers[:3]) #imprimir los primeros 3 elementos

numbers[2:3]=[100,100] #cambiar el valor en ese rango
print(numbers)




#CONTENEDOR TUPLES
containertuple=(10, 20)
print(containertuple[0])
containerlist=list(containertuple) #lo conviero a lista en ves de tuples
print(type(containertuple))



#CONTENEDOR DICTIONARY
print("#TUPLES")

animals={'dog':'nice', 'cat':'pretty', 'monkey':'black'}
print(animals['cat'])

animals['cat']='ugly' #cabiar el valor
print(animals)

print('cat' in animals)  #verificar si existe el valor
print('cagua' in animals)

del animals['monkey']   #Eliminar el elemento del contenedor
print(animals)





# diccionario de animales creado en clases 7
#print("#Diccionario de a nimales")
#myDictionary=()
#myDictionary['humans']=2
#myDictionary['mouse']=4
#myDictionary['spider']=8
#
#for animal in myDictionary:
#    data=myDictionary[animal]
#    print(f'the %s has %d' %(animal,data))


#LOOPS
counter=0
while counter<10:
    print(counter)
    #counter=counter+1
    counter+=1


#PIDE PARA ENTRAR NOMBRE Y SALUDAR EN LA CONSOLA
#name=input('Enter your name: \n')
#print(f'Hello, {name}')  #forma de actualizar la informacion al aplicar


#Numeros pares
counter=0
while counter<100:
    print(counter)
    #counter=counter+1
    counter+=2

myList=list()
for i in range(100):
    if i%2==1:
        myList.append(i)

print(myList)

print('*********')
myList=[ i for i in range(10) if i%2==0]
print(myList)


#numeros del 1 al 100 elevados al cuadrado
print('*********')
myList=[ i*i for i in range(100)]
print(myList)


#definir una funciin saludo
def greetings():
    return f'Hello my friend...'

tmp=greetings()
print(tmp)



#crear una lista con 10 elementos y dentro guardar numeros del 1 al 20, un pequeño codigo que me permita detectar el numero mayor  de la lista, pero sin usar la función max()
import random
mylist=list()
for i in range(10):
    mylist.append(random.randint(1,20))
print(mylist)

mayor=mylist[0]
for num in mylist:
    if num>mayor:
        mayor=num
print(f'El numero mayor es:, {mayor}')


def greetings2(name='friend'):
    print(f'Hello, {name}')
    return

#greetings2('jerson')
greetings2('jerson')

#crear una calculadora que sume, reste, multiplique y divida dos números que el usuario ingrese por consola
while True:
    numbera=int(input('Ingrese el primer numero \n'))
    numberb=input('Ingrese el segundo numero \n')
    numerob=int(numberb)

    operationType=input('ingrese el numero del 1 al 4. \n 1 suma \n 2 resta \n 3 multiplicaicon \n 4 divicion')
    if int(operationType)==1:
        result=numbera+numberb
        print(f'El resultado de la suma es: {result}')
    elif int(operationType)==2:
        result=numbera-numberb
        print(f'El resultado de la resta es: {result}')
    elif int(operationType)==3:
        result=numbera*numberb
        print(f'El resultado de la multiplicación es: {result}')
    elif int(operationType)==4:
        if numberb==0:
            print('No se puede dividir por cero')
        else:
            result=numbera/numberb
            print(f'El resultado de la divición es: {result}')
    else:
        print('Opción no válida')
    salir=input('Desea salir? (s/n) \n')
    if salir.lower()=='s':
        break
    else:
        continue

