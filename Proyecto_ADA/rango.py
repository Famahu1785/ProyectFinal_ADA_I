class Rango:

    def __init__(self, valor, inicio, fin):
        self.valor = valor
        self.inicio = inicio
        self.fin = fin

    def contiene(self, posicion):
        return self.inicio <= posicion <= self.fin

    def longitud(self):
        return self.fin - self.inicio + 1

    def __str__(self):
        return f"Valor={self.valor}, Inicio={self.inicio}, Fin={self.fin}"