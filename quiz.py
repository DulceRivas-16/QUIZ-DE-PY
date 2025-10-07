'''
permitir la creacion de un menu de opciones en python 
que utilice 3 opciones 


1.registrar una lista de aprendices en la empresa satrak
cada aprendiz tiene id nombre edad telefono 

2.permitir ver la list5a de aprendices registrados


3.salir



'''
opciones=0

aspirantes=[]

while opciones !=5:
    print("Bienvenidos a Satrak")
    print("**********************************************************")

    print("1.Digita 1 para registrarte en la empresa  ")
    print("2.Digita 2 para pedir una asesoria sobre los aspirantes ")
    print("3.Digita 3 para algun reclamo  ")
    print("4.Digata 4 si quieres salir ")
  

    opciones=int(input("\nDigita una opciones: "))

    if opciones == 1:
        print("Comencemos a registrar tus datos 🥰\n")

        busquedaaspirantes={}

        busquedaaspirantes["id"]=int(input("Digita tu id :"))
        busquedaaspirantes["nombre"]=input("digita tu nombre")
        busquedaaspirantes["edad"]=int(input("digita tu edad"))
        busquedaaspirantes["telefono"]=int(input("digita tu telefono"))


        aspirantes.append(busquedaaspirantes)
        print("\n Exito se esta listando el aspirante🤗 ")

    elif opciones==2:
        print("te enviaremos nuestros  registro de aspirantes 😁")
    elif opciones==3:
        print("Revisaremos nuestros aspirantes 🔎")
    else:
        print(" 😔Aun no contamos con esa opcion... \n")

