class Guerrero:
    def __init__(self, nombre, fuerza, salud):
        self.nombre = nombre
        self.fuerza = fuerza
        self.salud = salud

    def saludar(self):
            print(f"¡Hola! Soy {self.nombre}, un guerrero con fuerza {self.fuerza} y salud {self.salud}.")
    def atacar(self, enemigo):
        print(f"{self.nombre} ataca a {enemigo.nombre} con una fuerza de {self.fuerza}.")
        enemigo.salud -= self.fuerza
        print(f"{enemigo.nombre} ahora tiene {enemigo.salud} de salud.")

# Crear una instancia de Guerrero
guerrero1 = Guerrero("Thor", 100, 200)
# Llamar al método saludar
guerrero1.saludar()
# atacar a otro guerrero
guerrero2 = Guerrero("Loki", 80, 150)
guerrero1.atacar(guerrero2)

