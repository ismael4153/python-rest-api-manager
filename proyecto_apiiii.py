#======gestor de publicaciones======
import requests
url = "https://jsonplaceholder.typicode.com"





def ver_publicaciones():
    respuesta = requests.get(url + "/posts")
    datos = respuesta.json()
    for fila in datos:
        print("\n")
        print("userId:", fila["userId"])
        print("publicacion numero:", fila["id"])
        print("\n")
        print("titulo:", fila["title"])
        print("\n")
        print("cuerpo de la publicacion:", fila["body"])
        print("\n")
        print("-------")
        
def comentarios():
    print("quieres ver los comentarios de alguna publicacion?")
    sel = str(input("si o no:"))
    if sel == "si":
        seleccion = str(input("de cual publicacion quieres ver los comentarios:"))
        union = ("/posts/" + seleccion + "/comments")
        comentarios = requests.get(url + union)
        datoss = comentarios.json()
        for fil in datoss:
            print("\n")
            print("de la publicacion:", fil["postId"])
            print("comentario numero:", fil["id"])
            print("email:", fil["email"])
            print("\n")
            print("titulo:", fil["name"])
            print("\n")
            print("cuerpo de la publicacion:", fil["body"])
            print("\n")
            print("-------")
            
def buscar_publicacion():
    cual = int(input("ingresa el id de la publicacion que quieres buscar:"))
    respuesta = requests.get(url + "/posts")
    datos = respuesta.json()
    for fila in datos:
        if cual == fila["id"]:
            print("\n")
            print("userId:", fila["userId"])
            print("publicacion numero:", fila["id"])
            print("\n")
            print("titulo:", fila["title"])
            print("\n")
            print("cuerpo de la publicacion:", fila["body"])
            print("\n")
            print("-------")

def crear_publicacion():
    respuesta = requests.get(url + "/users")
    datos = respuesta.json()
    pertenece = int(input("ingrese el id a quien pertecese la nueva publicacion:"))
    for fila in datos:
        if pertenece == fila["id"]:
            titulo = str(input("ingresa el titulo:"))
            cuerpo = str(input("ingresa el cuerpo del comentario:"))
            nueva_publicacion = {
                "username": fila["username"],
                "id": fila["id"],
                "title": titulo,
                "body": cuerpo
            }
            requests.post(url + "/posts", json=nueva_publicacion)
            print(respuesta.json())
    
def modificar_publicacion():
    cual = int(input("ingresa el id de la publicacion que quieres modificar:"))
    respuesta = requests.get(url + "/posts")
    datos = respuesta.json()
    for fila in datos:
        if cual == fila["id"]:
            print("\n")
            print("userId:", fila["userId"])
            print("publicacion numero:", fila["id"])
            print("\n")
            print("titulo:", fila["title"])
            print("\n")
            print("cuerpo de la publicacion:", fila["body"])
            print("\n")
            eliminacion = str(input("que deceas modificar, titulo o cuerpo:"))
            if eliminacion == "titulo":
                remplazo = str(input("ingresa el nuevo titulo:"))
                respuesta = requests.patch(url + "/posts/" + str(cual), json={"title" : remplazo})
                print(respuesta.json())

            elif eliminacion == "cuerpo":
                remplazo = str(input("ingresa el nuevo contenido del cuerpo:"))
                respuesta = requests.patch(url + "/posts/" + str(cual), json={"body" : remplazo})
            

def eliminar_publicacion():
    cual = int(input("ingresa el id de la publicacion que quieres eliminar:"))
    respuesta = requests.get(url + "/posts")
    datos = respuesta.json()
    for fila in datos:
        if cual == fila["id"]:
            print("\n")
            print("userId:", fila["userId"])
            print("publicacion numero:", fila["id"])
            print("\n")
            print("titulo:", fila["title"])
            print("\n")
            print("cuerpo de la publicacion:", fila["body"])
            print("\n")
            remplazo = str(input("quieres eliminar la publicacion si o no:"))
            if remplazo == "si":
                respuesta = requests.delete(url + "/posts/" + str(cual))
                print(respuesta.status_code)
            else:
                break
            
def guardar_publicacion():
    cual = int(input("ingresa el id de la publicacion que quieres guardar:"))
    respuesta = requests.get(url + "/posts")
    datos = respuesta.json()
    for fila in datos:
        if cual == fila["id"]:
            print("\n")
            print("userId:", fila["userId"])
            print("publicacion numero:", fila["id"])
            print("\n")
            print("titulo:", fila["title"])
            print("\n")
            print("cuerpo de la publicacion:", fila["body"])
            print("\n")
            seleccion = str(input("quieres guardar esta publicacion en favoritos:"))
            if eliminacion == "titulo":
                remplazo = str(input("ingresa el nuevo titulo:"))
                respuesta = requests.patch(url + "/posts/" + str(cual), json={"title" : remplazo})
                print(respuesta.json())



#userId
#id
#title
#body





regresar = "si"
while regresar == "si":
    print("\n","1-Ver publicaciones\n", "2-Buscar publicación por ID\n", "3-Crear publicación\n", "4-Modificar publicación\n", "5-Eliminar publicación\n", "6-Guardar publicaciones\n", "7-Ver publicaciones guardadas\n", "8-Salir\n")

    seleccion = str(input("selecciona que quieres hacer:"))

    if seleccion == "1":
        ver_publicaciones()
        comentarios()
    elif seleccion == "2":
        buscar_publicacion()
        comentarios()
    elif seleccion == "3":
        crear_publicacion()
    elif seleccion == "4":
        modificar_publicacion()
    elif seleccion == "5":
        eliminar_publicacion()
    elif seleccion == "6":
        print()
    elif seleccion == "7":
        print()
    elif seleccion == "8":
        break
        