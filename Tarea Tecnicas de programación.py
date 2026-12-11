class Estudiante:
    
    def __init__(self, nombre, carrera, semestre):
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
    
    def presentar(self):
        return f"Hola, soy {self.nombre}, estudio {self.carrera} y voy en el semestre {self.semestre}."
    
    def es_ultimo_semestre(self):
        if self.semestre >= 8:
            return f"{self.nombre} está cerca de graduarse."
        else:
            return f"{self.nombre} aún está cursando la carrera."

estudiante1 = Estudiante("Luis Pérez", "Ingeniería de Sistemas", 5)
estudiante2 = Estudiante("Marta Gómez", "Ingeniería Civil", 9)

print("=" * 50)
print("        INFORMACIÓN DE ESTUDIANTES")
print("=" * 50)

print("\n🎓 Estudiante 1:")
print(estudiante1.presentar())
print(estudiante1.es_ultimo_semestre())

print("\n🎓 Estudiante 2:")
print(estudiante2.presentar())
print(estudiante2.es_ultimo_semestre())

print("\n" + "=" * 50)
print("✅ Programa funcionando correctamente")
print("=" * 50)