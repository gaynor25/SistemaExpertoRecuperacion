#HECHOS
def crear_hechos(distancia, clima, transporte_publico):
    return {
        "distancia": distancia,
        "clima": clima,
        "transporte_publico": transporte_publico,
    }

#REGLAS
class Regla:
    def __init__(self, nombre, condicion, conclusion):
        self.nombre = nombre
        self.condicion = condicion
        self.conclusion = conclusion

    def evaluar(self, hechos):
        return self.condicion(hechos)


def obtener_reglas():
    return [
        Regla(
            "Distancia corta y clima bueno",
            lambda h: h["distancia"] == "corta" and h["clima"] == "bueno",
            "Recomendación: CAMINAR"
        ),
        Regla(
            "Distancia media y transporte público",
            lambda h: h["distancia"] == "media" and h["transporte_publico"] is True,
            "Recomendación: AUTOBÚS"
        ),
        Regla(
            "Distancia larga",
            lambda h: h["distancia"] == "larga",
            "Recomendación: AUTOMÓVIL"
        )

    ]

#MOTOR
class MotorInferencia:
    def __init__(self, reglas):    #recibimos las reglas
        self.reglas = reglas

    def inferir(self, hechos):      #recibimos los hechos                     #EVALUA LAS REGLAS
        for regla in self.reglas:
            if regla.evaluar(hechos):     #aqui se revisan
                return regla.nombre, regla.conclusion

        return None, "Sin recomendación"