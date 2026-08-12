class Persona:
    def __init__(self, nombre , identificacion):
        self.nombre = nombre 
        self.identificacion = identificacion
    def presentarse (self):
        raise NotImplementedError

class Estudiante(Persona):
    def __init__(self, nombre, identificacion, codigo):
        super().__init__(nombre, identificacion)
        self.codigo = codigo
    def presentarse (self):
        print (f"Hola, mi nombre es {self.nombre} NI : {self.identificacion} y soy un estudiante ; codigo: {self.codigo}")

class Profesor (Persona):
    def __init__(self, nombre, identificacion, area):
        super().__init__(nombre, identificacion)
        self.area = area
    def presentarse(self):
        print(f"Hola soy {self.nombre} , NI: {self.identificacion}, y me especializo en {self.area}")

p = Profesor( "Luis" , 5456789087 , " Ciencia de datos")
e = Estudiante("Juan", 1034567898 , 20242027890)
class Curso(Estudiante , Profesor ):
    def __init__(self, nombre):
        self.nombre = nombre
        self.participantes = []
    def agregar_participante(self, persona):
        self.participantes.append(persona)

    def iniciar_sesion(self):
        for participante in self.participantes:
            participante.presentarse()