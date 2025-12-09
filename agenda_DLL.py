# Sistema de control de agenda || Sistemas Ventor.

# Primero, creamos el nodo de la lista doblemente enlazada, donde ingresaremos los datos de cada tarea
# y sus respectivos punteros hacia el siguiente y el anterior nodo:
class NodoTarea:
    def __init__(self, nombre, descripcion, fecha, prioridad, estado):
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha = fecha
        self.prioridad = prioridad
        self.estado = estado
        self.siguiente = None
        self.anterior = None

# Luego, creamos la clase de la lista enlazada, en donde vamos a crear nuestras funciones para
# agregar tareas, eliminar, actualizar estados y le asignamos la cabeza (head) y cola (tail) o
# el principio y fin de la lista:


class ListaEnlazadaDoble:
    def __init__(self):
        self.head = None
        self.tail = None

# Empezamos con la función para agregar tareas a la lista, comprobamos primero si hay tareas en la lista
# y continuamos con la inserción correspondiente:
    def agregar_tarea(self, nombre, descripcion, fecha, prioridad, estado):
        nueva_tarea = NodoTarea(nombre, descripcion, fecha, prioridad, estado)
        if self.head is None:
            self.head = nueva_tarea
            self.tail = nueva_tarea
        # Si hay tareas en la lista, creamos una condición para comprobarlo, si nos devuelve "True",
        # ejecutamos lo siguiente:
        else:
            # Puntero de la nueva tarea apunta al nodo final que existía.
            nueva_tarea.anterior = self.tail
            # Actualizamos la cola para que apunte a la nueva tarea.
            self.tail.siguiente = nueva_tarea
            # Actualizamos la nueva tarea para que sea la actual cola.
            self.tail = nueva_tarea


# Seguimos con la función para eliminar tareas que ya han sido completadas.


    def eliminar_tarea_completada(self, nombre):
        if self.head is None:
            print("No hay nada para eliminar")
        # Creamos un puntero ("actual") para recorrer la lista desde la cabeza:
        else:
            actual = self.head
            while actual is not None:
                # Si el nombre de la tarea coincide con el nombre que queremos eliminar, procedemos con la eliminación,
                # tomando en cuenta que podemos eliminar desde el head, tail, un elemento o en medio de la lista:
                if actual.nombre == nombre:
                    if actual == self.head and actual == self.tail: #  
                        self.head = None
                        self.tail = None
                    if actual == self.head:
                        self.head = actual.siguiente
                        self.head.anterior = None
                    elif actual == self.tail:
                        self.tail = actual.anterior
                        self.tail.siguiente = None
                    else:
                        # Enlazamos el nodo anterior con el siguiente, saltándonos el nodo "actual" y lo elimina,
                        # reemplazando los punteros.
                        # El nodo anterior de "actual" apunta al nodo siguiente de "actual" y viceversa.
                        actual.anterior.siguiente = actual.siguiente
                        actual.siguiente.anterior = actual.anterior
                        # //para mi// tenemos A - B - C, queremos eliminar B, entonces ACTUAL = B.
                        # actual.anterior = A, entonces actual.anterior.siguiente es B. por lo tanto actual=siguiente es C.
                        # "actual.anterior.siguiente = actual.siguiente" es A apunta a C, lo que borra la B.

                        # Lo mismo para el otro puntero (actual.siguiente.anterior = actual.anterior) pero al reves.
                        # actual.siguiente.anterior es B, y actual.anterior es  A, entonces B apunta a A y se elimina B.
                        # ((ES MAS FACIL VISUALIZARLO CON UN DIBUJO, LAPIZ Y CUADERNO)).
                    return
                # Avanzamos al siguiente nodo si no se encontró la tarea desde el principio (primer if).
                actual = actual.siguiente
            print("Tarea no encontrada")

# Luego, creamos una función para busqueda de tareas por prioridad y fecha:
    def buscar_tareas(self, prioridad=None, fecha=None):
        # Creamos una lista donde guardaremos la busqueda.
        resultado_busqueda = []
        # Creamos un puntero para recorrer la lista desde la cabeza.
        actual = self.head
        while actual is not None:
            # Si ambos parámetros son proporcionados.
            if prioridad is not None and fecha is not None:
                if actual.prioridad == prioridad and actual.fecha == fecha:  # Comprobamos ambos.
                    # Si coinciden, agregamos a la lista de resultados.
                    resultado_busqueda.append(actual)
            elif fecha is not None:  # Ahora comprobamos solo la fecha.
                if actual.fecha == fecha:
                    resultado_busqueda.append(actual)
            elif prioridad is not None:  # Finalmente, comprobamos solo la prioridad.
                if actual.prioridad == prioridad:
                    resultado_busqueda.append(actual)
            actual = actual.siguiente
        return resultado_busqueda

# Finalmente, creamos una función para actualizar el estado de una tarea:
    def modificar_estado(self, nombre, nuevo_estado):
        if self.head is None:
            print("No hay tareas a modificar")
        else:
            actual = self.head
            while actual is not None:
                if nombre == actual.nombre:
                    actual.estado = nuevo_estado
                    return nuevo_estado
                actual = actual.siguiente
            print("No se ha encontrado la tarea")
