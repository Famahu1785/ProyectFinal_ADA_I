from rango import Rango

class MotorRangos:

    def __init__(self):
        self.rangos = []

    # ==========================
    # INSERTAR RANGO ORDENADO
    # ==========================
    def insertar_rango(self, nuevo_rango):

        if len(self.rangos) == 0:
            self.rangos.append(nuevo_rango)
            return

        posicion = len(self.rangos)

        for i in range(len(self.rangos)):
            if nuevo_rango.inicio < self.rangos[i].inicio:
                posicion = i
                break

        self.rangos.append(None)

        for i in range(len(self.rangos) - 1, posicion, -1):
            self.rangos[i] = self.rangos[i - 1]

        self.rangos[posicion] = nuevo_rango

    # ==========================
    # CARGAR RANGOS INICIALES
    # ==========================
    def cargar_rangos(self, datos):

        for valor, inicio, fin in datos:
            self.insertar_rango(
                Rango(valor, inicio, fin)
            )

    # ==========================
    # ELIMINAR RANGO
    # ==========================
    def eliminar_rango(self, inicio, fin):

        indice = -1

        for i in range(len(self.rangos)):

            rango = self.rangos[i]

            if rango.inicio == inicio and rango.fin == fin:
                indice = i
                break

        if indice == -1:
            return False

        for i in range(indice, len(self.rangos) - 1):
            self.rangos[i] = self.rangos[i + 1]

        self.rangos.pop()

        return True

    # ==========================
    # VALUE posicion
    # Divide y vencerás
    # ==========================
    def value(self, posicion):

        izquierda = 0
        derecha = len(self.rangos) - 1

        while izquierda <= derecha:

            medio = (izquierda + derecha) // 2

            rango = self.rangos[medio]

            if rango.contiene(posicion):
                return rango.valor

            if posicion < rango.inicio:
                derecha = medio - 1
            else:
                izquierda = medio + 1

        return "NO_EXISTE"

    # ==========================
    # COUNT_RANGES
    # ==========================
    def count_ranges(self):
        return len(self.rangos)
    
    
    def frequency(self, valor):

        frecuencia = 0

        for rango in self.rangos:

            if rango.valor == valor:
                frecuencia += rango.longitud()

        return frecuencia
    
    
    def max_range(self, inicio, fin):

        maximo = None

        for rango in self.rangos:

            if rango.fin < inicio:
                continue

            if rango.inicio > fin:
                break

            if maximo is None or rango.valor > maximo:
                maximo = rango.valor

        if maximo is None:
            return "NO_EXISTE"

        return maximo
    
    
    def min_range(self, inicio, fin):

        minimo = None

        for rango in self.rangos:

            if rango.fin < inicio:
                continue

            if rango.inicio > fin:
                break

            if minimo is None or rango.valor < minimo:
                minimo = rango.valor

        if minimo is None:
            return "NO_EXISTE"

        return minimo
    
    # ==========================
    # UPDATE
    # ==========================
    def update(self, inicio, fin, nuevo_valor):

        nuevos_rangos = []

        for rango in self.rangos:

            # rango totalmente fuera
            if rango.fin < inicio or rango.inicio > fin:
                nuevos_rangos.append(rango)
                continue

            # parte izquierda
            if rango.inicio < inicio:

                nuevos_rangos.append(
                    Rango(
                        rango.valor,
                        rango.inicio,
                        inicio - 1
                    )
                )

            # parte derecha
            if rango.fin > fin:

                nuevos_rangos.append(
                    Rango(
                        rango.valor,
                        fin + 1,
                        rango.fin
                    )
                )

        self.rangos = nuevos_rangos

        if inicio <= fin:

            self.insertar_rango(
                Rango(
                    nuevo_valor,
                    inicio,
                    fin
                )
            )

        self.merge()

        return "OK"
    
    # ==========================
    # MERGE
    # ==========================
    def merge(self):

        if len(self.rangos) <= 1:
            return

        resultado = []

        actual = self.rangos[0]

        for siguiente in self.rangos[1:]:

            if (
                actual.valor == siguiente.valor
                and
                actual.fin + 1 == siguiente.inicio
            ):

                actual.fin = siguiente.fin

            else:

                resultado.append(actual)

                actual = siguiente

        resultado.append(actual)

        self.rangos = resultado
    
    def sum_range(self, inicio, fin):

        suma = 0

        for rango in self.rangos:

            if rango.fin < inicio:
                continue

            if rango.inicio > fin:
                break

            inicio_interseccion = max(
                inicio,
                rango.inicio
            )

            fin_interseccion = min(
                fin,
                rango.fin
            )

            cantidad = (
                fin_interseccion
                - inicio_interseccion
                + 1
            )

            suma += cantidad * rango.valor

        return suma

    # ==========================
    # MOSTRAR RANGOS
    # ==========================
    def mostrar_rangos(self):

        for rango in self.rangos:
            print(rango)
            
    def mostrar_rangos_detallado(self):

        print()

        for rango in self.rangos:

            print(
                rango.valor,
                rango.inicio,
                rango.fin
            )

        print()

    # ==========================
    # LEER entrada.txt
    # ==========================
    def cargar_desde_archivo(self, nombre_archivo):

        archivo = open(nombre_archivo, "r")

        n = int(archivo.readline().strip())

        for _ in range(n):

            linea = archivo.readline().split()

            valor = int(linea[0])
            inicio = int(linea[1])
            fin = int(linea[2])

            self.insertar_rango(
                Rango(valor, inicio, fin)
            )

        archivo.close()

    # ==========================
    # PROCESAR OPERACIONES
    # ==========================
    def procesar_operaciones(self, entrada, salida):

        archivo_entrada = open(entrada, "r")

        n = int(archivo_entrada.readline().strip())

        for _ in range(n):
            archivo_entrada.readline()

        q = int(archivo_entrada.readline().strip())

        resultados = []

        for _ in range(q):

            datos = archivo_entrada.readline().split()

            operacion = datos[0]

            if operacion == "VALUE":

                posicion = int(datos[1])

                resultado = self.value(posicion)

                resultados.append(
                    f"VALUE {posicion} = {resultado}"
                )

            elif operacion == "COUNT_RANGES":

                resultado = self.count_ranges()

                resultados.append(
                    f"COUNT_RANGES = {resultado}"
                )
                
            # se agrego aqui operciones como sum, frequency, max_range y min_range
            elif operacion == "SUM":

                inicio = int(datos[1])
                fin = int(datos[2])

                resultado = self.sum_range(
                    inicio,
                    fin
                )

                resultados.append(
                    f"SUM {inicio} {fin} = {resultado}"
                )
                
            elif operacion == "FREQUENCY":

                valor = int(datos[1])

                resultado = self.frequency(valor)

                resultados.append(
                    f"FREQUENCY {valor} = {resultado}"
                )
                
            elif operacion == "MAX_RANGE":

                inicio = int(datos[1])
                fin = int(datos[2])

                resultado = self.max_range(
                    inicio,
                    fin
                )

                resultados.append(
                    f"MAX_RANGE {inicio} {fin} = {resultado}"
                )
                
            elif operacion == "MIN_RANGE":

                inicio = int(datos[1])
                fin = int(datos[2])

                resultado = self.min_range(
                    inicio,
                    fin
                )

                resultados.append(
                    f"MIN_RANGE {inicio} {fin} = {resultado}"
                )
                
            elif operacion == "UPDATE":

                inicio = int(datos[1])
                fin = int(datos[2])
                valor = int(datos[3])

                resultado = self.update(
                    inicio,
                    fin,
                    valor
                )

                resultados.append(
                    f"UPDATE {inicio} {fin} {valor} = {resultado}"
                )
                
            elif operacion == "MERGE":

                self.merge()

                resultados.append(
                    "MERGE = OK"
                )

            elif operacion == "DECOMPRESS":

                inicio = int(datos[1])
                fin = int(datos[2])

                resultado = self.decompress(inicio, fin)

                resultados.append(
                    f"DECOMPRESS {inicio} {fin} = {resultado}"
                )

        archivo_entrada.close()

        archivo_salida = open(salida, "w")

        for linea in resultados:
            archivo_salida.write(linea + "\n")

        archivo_salida.close()
    # ==========================
    # DECOMPRESS inicio fin
    # ==========================
    def decompress(self, inicio, fin):

        partes = []

        for rango in self.rangos:

            if rango.fin < inicio:
                continue

            if rango.inicio > fin:
                break

            inicio_interseccion = max(inicio, rango.inicio)
            fin_interseccion = min(fin, rango.fin)

            cantidad = fin_interseccion - inicio_interseccion + 1

            for _ in range(cantidad):
                partes.append(str(rango.valor))

        if len(partes) == 0:
            return "NO_EXISTE"

        return " ".join(partes)
