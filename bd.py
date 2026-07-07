import sqlite3

# def traer_autores():
   # con = sqlite3.connect("libreria.db") #ABRIR COMMUNICACION
    
    #cursor= con.cursor() #QUE QUIERO QUE SE MUESTRE
    
   # sql="select nombre,nacionalidad from Autores"
   # 
   # cursor.execute(sql)
   # 
   # resultado= cursor.fetchall()
   # 
   # 
   # con.close() #CERRAR COMUNICACION
   # 
   # print(resultado) #MOSTRAR RESULTADO
    
#traer_autores()

#INSERT 

def insertar_autores():
    con = sqlite3.connect("libreria.db") #ABRIR COMMUNICACION
    
    cursor= con.cursor() #QUE QUIERO QUE SE MUESTRE
    
    sql="insert into Autores(nombre,nacionalidad) values (?,?)" #MI CONSULTA
    #? es decir un parametro que luego se agrega
   
    nombre= input("INgrese su nombre: ") #EN EL MISMO ORDEN QUE LOS ATRIBUTOS DEFINIR CON UN INPUT
    
    nacionalidad= input("ingrese su nacionalidad: ")
    
    cursor.execute(sql, (nombre,nacionalidad)) #PARA EJECUTAR LOS INPUT Y AGREGAR LOS PARAMETROS
    
    con.commit() #AGREGA PERMANENTEMENTE, SI NO. SE AGREGA PERO LUEGO SE REMUEVE.
    
    con.close() #CERRAR COMUNICACION
    
def actualizar_autor():
    con= sqlite3.connect("libreria.db")
    
    cursor= con.cursor()
    
    sql= "UPDATE Autores(nombre,nacionalidad) values (?,?) where AutorID=7"
    
    nombre= input("ingrese un nombre: ")
    
    nacionalidad= input("Ingrese una nacionalidad: ")
     
    cursor.execute(sql,(nombre,nacionalidad))
    
    con.commit()
    
    con.close()
    
actualizar_autor()
    
    
     