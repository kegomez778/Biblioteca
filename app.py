from datetime import datetime, timedelta
from typing import Optional, List
import os

# ==================== ESTRUCTURAS DE DATOS LINEALES ====================

class Nodo:
    """Nodo para listas enlazadas"""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    """Implementación de lista enlazada"""
    def __init__(self):
        self.cabeza = None
        self.tamanio = 0
    
    def agregar(self, dato):
        nuevo_nodo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        self.tamanio += 1
    
    def eliminar(self, criterio):
        if not self.cabeza:
            return False
        if criterio(self.cabeza.dato):
            self.cabeza = self.cabeza.siguiente
            self.tamanio -= 1
            return True
        actual = self.cabeza
        while actual.siguiente:
            if criterio(actual.siguiente.dato):
                actual.siguiente = actual.siguiente.siguiente
                self.tamanio -= 1
                return True
            actual = actual.siguiente
        return False
    
    def buscar(self, criterio):
        actual = self.cabeza
        while actual:
            if criterio(actual.dato):
                return actual.dato
            actual = actual.siguiente
        return None
    
    def listar(self):
        elementos = []
        actual = self.cabeza
        while actual:
            elementos.append(actual.dato)
            actual = actual.siguiente
        return elementos
    
    def esta_vacia(self):
        return self.cabeza is None

class Pila:
    """Implementación de pila (LIFO)"""
    def __init__(self, capacidad=50):
        self.items = []
        self.capacidad = capacidad
    
    def apilar(self, item):
        if len(self.items) >= self.capacidad:
            self.items.pop(0)
        self.items.append(item)
    
    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
        return None
    
    def tope(self):
        if not self.esta_vacia():
            return self.items[-1]
        return None
    
    def esta_vacia(self):
        return len(self.items) == 0
    
    def listar(self):
        return self.items[::-1]

class Cola:
    """Implementación de cola (FIFO)"""
    def __init__(self):
        self.items = []
    
    def encolar(self, item):
        self.items.append(item)
    
    def desencolar(self):
        if not self.esta_vacia():
            return self.items.pop(0)
        return None
    
    def frente(self):
        if not self.esta_vacia():
            return self.items[0]
        return None
    
    def esta_vacia(self):
        return len(self.items) == 0
    
    def listar(self):
        return self.items.copy()

# ==================== ESTRUCTURAS DE DATOS NO LINEALES (ÁRBOLES) ====================

class NodoABB:
    """Nodo para Árbol Binario de Búsqueda"""
    def __init__(self, clave, dato):
        self.clave = clave
        self.dato = dato
        self.izquierdo = None
        self.derecho = None

class ArbolBinarioBusqueda:
    """Árbol Binario de Búsqueda para búsquedas O(log n)"""
    def __init__(self):
        self.raiz = None
        self.tamanio = 0
        self.comparaciones = 0  # Para análisis de eficiencia
    
    def insertar(self, clave, dato):
        """Inserta un elemento en el árbol"""
        if self.raiz is None:
            self.raiz = NodoABB(clave, dato)
            self.tamanio += 1
        else:
            self._insertar_recursivo(self.raiz, clave, dato)
    
    def _insertar_recursivo(self, nodo, clave, dato):
        if clave < nodo.clave:
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoABB(clave, dato)
                self.tamanio += 1
            else:
                self._insertar_recursivo(nodo.izquierdo, clave, dato)
        elif clave > nodo.clave:
            if nodo.derecho is None:
                nodo.derecho = NodoABB(clave, dato)
                self.tamanio += 1
            else:
                self._insertar_recursivo(nodo.derecho, clave, dato)
        else:
            nodo.dato = dato  # Actualizar si la clave ya existe
    
    def buscar(self, clave):
        """Busca un elemento por clave - O(log n) promedio"""
        self.comparaciones = 0
        return self._buscar_recursivo(self.raiz, clave)
    
    def _buscar_recursivo(self, nodo, clave):
        if nodo is None:
            return None
        self.comparaciones += 1
        if clave == nodo.clave:
            return nodo.dato
        elif clave < nodo.clave:
            return self._buscar_recursivo(nodo.izquierdo, clave)
        else:
            return self._buscar_recursivo(nodo.derecho, clave)
    
    def eliminar(self, clave):
        """Elimina un elemento del árbol"""
        self.raiz = self._eliminar_recursivo(self.raiz, clave)
    
    def _eliminar_recursivo(self, nodo, clave):
        if nodo is None:
            return None
        
        if clave < nodo.clave:
            nodo.izquierdo = self._eliminar_recursivo(nodo.izquierdo, clave)
        elif clave > nodo.clave:
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, clave)
        else:
            # Caso 1: Nodo hoja o con un hijo
            if nodo.izquierdo is None:
                self.tamanio -= 1
                return nodo.derecho
            elif nodo.derecho is None:
                self.tamanio -= 1
                return nodo.izquierdo
            
            # Caso 2: Nodo con dos hijos
            sucesor = self._minimo(nodo.derecho)
            nodo.clave = sucesor.clave
            nodo.dato = sucesor.dato
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, sucesor.clave)
        
        return nodo
    
    def _minimo(self, nodo):
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual
    
    def recorrido_inorden(self):
        """Recorrido inorden - retorna elementos ordenados"""
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        return elementos
    
    def _inorden_recursivo(self, nodo, elementos):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, elementos)
            elementos.append(nodo.dato)
            self._inorden_recursivo(nodo.derecho, elementos)
    
    def altura(self):
        """Calcula la altura del árbol"""
        return self._altura_recursiva(self.raiz)
    
    def _altura_recursiva(self, nodo):
        if nodo is None:
            return 0
        return 1 + max(self._altura_recursiva(nodo.izquierdo), 
                      self._altura_recursiva(nodo.derecho))

class NodoAVL:
    """Nodo para Árbol AVL (auto-balanceado)"""
    def __init__(self, clave, dato):
        self.clave = clave
        self.dato = dato
        self.izquierdo = None
        self.derecho = None
        self.altura = 1

class ArbolAVL:
    """Árbol AVL auto-balanceado para búsquedas O(log n) garantizado"""
    def __init__(self):
        self.raiz = None
        self.tamanio = 0
        self.rotaciones = 0  # Contador de rotaciones para análisis
    
    def insertar(self, clave, dato):
        """Inserta y balancea automáticamente"""
        self.raiz = self._insertar_recursivo(self.raiz, clave, dato)
    
    def _insertar_recursivo(self, nodo, clave, dato):
        # Inserción estándar BST
        if nodo is None:
            self.tamanio += 1
            return NodoAVL(clave, dato)
        
        if clave < nodo.clave:
            nodo.izquierdo = self._insertar_recursivo(nodo.izquierdo, clave, dato)
        elif clave > nodo.clave:
            nodo.derecho = self._insertar_recursivo(nodo.derecho, clave, dato)
        else:
            nodo.dato = dato
            return nodo
        
        # Actualizar altura
        nodo.altura = 1 + max(self._obtener_altura(nodo.izquierdo),
                             self._obtener_altura(nodo.derecho))
        
        # Obtener factor de balance
        balance = self._obtener_balance(nodo)
        
        # Caso Izquierda-Izquierda
        if balance > 1 and clave < nodo.izquierdo.clave:
            self.rotaciones += 1
            return self._rotacion_derecha(nodo)
        
        # Caso Derecha-Derecha
        if balance < -1 and clave > nodo.derecho.clave:
            self.rotaciones += 1
            return self._rotacion_izquierda(nodo)
        
        # Caso Izquierda-Derecha
        if balance > 1 and clave > nodo.izquierdo.clave:
            self.rotaciones += 2
            nodo.izquierdo = self._rotacion_izquierda(nodo.izquierdo)
            return self._rotacion_derecha(nodo)
        
        # Caso Derecha-Izquierda
        if balance < -1 and clave < nodo.derecho.clave:
            self.rotaciones += 2
            nodo.derecho = self._rotacion_derecha(nodo.derecho)
            return self._rotacion_izquierda(nodo)
        
        return nodo
    
    def _rotacion_izquierda(self, z):
        y = z.derecho
        T2 = y.izquierdo
        y.izquierdo = z
        z.derecho = T2
        z.altura = 1 + max(self._obtener_altura(z.izquierdo),
                          self._obtener_altura(z.derecho))
        y.altura = 1 + max(self._obtener_altura(y.izquierdo),
                          self._obtener_altura(y.derecho))
        return y
    
    def _rotacion_derecha(self, z):
        y = z.izquierdo
        T3 = y.derecho
        y.derecho = z
        z.izquierdo = T3
        z.altura = 1 + max(self._obtener_altura(z.izquierdo),
                          self._obtener_altura(z.derecho))
        y.altura = 1 + max(self._obtener_altura(y.izquierdo),
                          self._obtener_altura(y.derecho))
        return y
    
    def _obtener_altura(self, nodo):
        if nodo is None:
            return 0
        return nodo.altura
    
    def _obtener_balance(self, nodo):
        if nodo is None:
            return 0
        return self._obtener_altura(nodo.izquierdo) - self._obtener_altura(nodo.derecho)
    
    def buscar(self, clave):
        """Búsqueda O(log n) garantizado"""
        return self._buscar_recursivo(self.raiz, clave)
    
    def _buscar_recursivo(self, nodo, clave):
        if nodo is None:
            return None
        if clave == nodo.clave:
            return nodo.dato
        elif clave < nodo.clave:
            return self._buscar_recursivo(nodo.izquierdo, clave)
        else:
            return self._buscar_recursivo(nodo.derecho, clave)
    
    def recorrido_inorden(self):
        """Retorna elementos ordenados alfabéticamente"""
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        return elementos
    
    def _inorden_recursivo(self, nodo, elementos):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, elementos)
            elementos.append(nodo.dato)
            self._inorden_recursivo(nodo.derecho, elementos)
    
    def altura(self):
        return self._obtener_altura(self.raiz)

class NodoArbolGeneral:
    """Nodo para Árbol General (N-ario)"""
    def __init__(self, nombre, datos=None):
        self.nombre = nombre
        self.datos = datos if datos else []
        self.hijos = []
    
    def agregar_hijo(self, hijo):
        self.hijos.append(hijo)

class ArbolCategorias:
    """Árbol N-ario para sistema jerárquico de categorías"""
    def __init__(self):
        self.raiz = NodoArbolGeneral("Biblioteca")
    
    def agregar_categoria(self, ruta):
        """Agrega categoría siguiendo ruta (ej: ['Literatura', 'Novela', 'Ciencia Ficción'])"""
        nodo_actual = self.raiz
        for categoria in ruta:
            hijo_encontrado = None
            for hijo in nodo_actual.hijos:
                if hijo.nombre == categoria:
                    hijo_encontrado = hijo
                    break
            
            if hijo_encontrado is None:
                nuevo_nodo = NodoArbolGeneral(categoria)
                nodo_actual.agregar_hijo(nuevo_nodo)
                nodo_actual = nuevo_nodo
            else:
                nodo_actual = hijo_encontrado
        
        return nodo_actual
    
    def buscar_categoria(self, ruta):
        """Busca una categoría específica"""
        nodo_actual = self.raiz
        for categoria in ruta:
            encontrado = False
            for hijo in nodo_actual.hijos:
                if hijo.nombre == categoria:
                    nodo_actual = hijo
                    encontrado = True
                    break
            if not encontrado:
                return None
        return nodo_actual
    
    def listar_libros_categoria(self, ruta):
        """Lista todos los libros de una categoría"""
        nodo = self.buscar_categoria(ruta)
        if nodo:
            return nodo.datos.copy()
        return []
    
    def agregar_libro_categoria(self, ruta, libro):
        """Agrega libro a una categoría"""
        nodo = self.buscar_categoria(ruta)
        if nodo:
            nodo.datos.append(libro)
            return True
        return False
    
    def mostrar_estructura(self, nodo=None, nivel=0):
        """Muestra la estructura jerárquica del árbol"""
        if nodo is None:
            nodo = self.raiz
        
        resultado = []
        indentacion = "  " * nivel
        if nivel == 0:
            resultado.append(f"{nodo.nombre} ({len(nodo.datos)} libros)")
        else:
            resultado.append(f"{indentacion}├── {nodo.nombre} ({len(nodo.datos)} libros)")
        
        for hijo in nodo.hijos:
            resultado.extend(self.mostrar_estructura(hijo, nivel + 1))
        
        return resultado

# ==================== CLASES DE ENTIDAD ====================

class Libro:
    """Clase para representar un libro"""
    def __init__(self, isbn, titulo, autor, editorial, anio, categoria, copias=1):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.anio = anio
        self.categoria = categoria
        self.copias_totales = copias
        self.copias_disponibles = copias
        self.veces_prestado = 0
    
    def __str__(self):
        return f"{self.titulo} - {self.autor} [{self.isbn}] ({self.copias_disponibles}/{self.copias_totales} disponibles)"
    
    def esta_disponible(self):
        return self.copias_disponibles > 0

class Usuario:
    """Clase para representar un usuario"""
    def __init__(self, id_usuario, nombre, documento, direccion, telefono, email):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.documento = documento
        self.direccion = direccion
        self.telefono = telefono
        self.email = email
        self.fecha_registro = datetime.now()
        self.activo = True
        self.prestamos_activos = 0
    
    def __str__(self):
        estado = "Activo" if self.activo else "Inactivo"
        return f"{self.nombre} - ID: {self.id_usuario} ({estado}) - Préstamos: {self.prestamos_activos}"

class Prestamo:
    """Clase para representar un préstamo"""
    def __init__(self, id_prestamo, usuario, libro, dias_prestamo=14):
        self.id_prestamo = id_prestamo
        self.usuario = usuario
        self.libro = libro
        self.fecha_prestamo = datetime.now()
        self.fecha_vencimiento = datetime.now() + timedelta(days=dias_prestamo)
        self.fecha_devolucion = None
        self.estado = "Activo"
    
    def __str__(self):
        dias_restantes = (self.fecha_vencimiento - datetime.now()).days
        return f"Préstamo #{self.id_prestamo} - {self.libro.titulo} - Usuario: {self.usuario.nombre} - Vence en: {dias_restantes} días"
    
    def esta_vencido(self):
        return datetime.now() > self.fecha_vencimiento and self.estado == "Activo"
    
    def calcular_multa(self):
        if self.esta_vencido():
            dias_retraso = (datetime.now() - self.fecha_vencimiento).days
            return dias_retraso * 1000
        return 0

class Operacion:
    """Clase para registrar operaciones en el historial"""
    def __init__(self, tipo, descripcion):
        self.tipo = tipo
        self.descripcion = descripcion
        self.fecha_hora = datetime.now()
    
    def __str__(self):
        return f"[{self.fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}] {self.tipo}: {self.descripcion}"

# ==================== GESTORES DEL SISTEMA (OPTIMIZADOS CON ÁRBOLES) ====================

class GestorLibros:
    """Gestor optimizado con múltiples índices de árboles"""
    def __init__(self):
        # Mantener lista para compatibilidad
        self.catalogo = ListaEnlazada()
        
        # NUEVOS ÍNDICES CON ÁRBOLES
        self.indice_isbn = ArbolBinarioBusqueda()  # ABB para búsqueda por ISBN
        self.indice_titulo = ArbolAVL()  # AVL para búsqueda por título
        self.arbol_categorias = ArbolCategorias()  # Árbol N-ario para categorías
        
        self.contador_isbn = 1000
        self._inicializar_categorias()
    
    def _inicializar_categorias(self):
        """Inicializa estructura de categorías"""
        categorias_base = [
            ["Literatura", "Novela", "Ciencia Ficción"],
            ["Literatura", "Novela", "Fantasía"],
            ["Literatura", "Novela", "Histórica"],
            ["Literatura", "Poesía"],
            ["Ciencias", "Matemáticas"],
            ["Ciencias", "Física"],
            ["Ciencias", "Química"],
            ["Historia", "Antigua"],
            ["Historia", "Moderna"],
            ["Infantil"],
            ["Clásico"]
        ]
        for ruta in categorias_base:
            self.arbol_categorias.agregar_categoria(ruta)
    
    def agregar_libro(self, titulo, autor, editorial, anio, categoria, copias=1):
        """Agrega libro en todos los índices"""
        isbn = f"978-{self.contador_isbn}"
        self.contador_isbn += 1
        libro = Libro(isbn, titulo, autor, editorial, anio, categoria, copias)
        
        # Agregar en todos los índices
        self.catalogo.agregar(libro)
        self.indice_isbn.insertar(isbn, libro)
        self.indice_titulo.insertar(titulo.lower(), libro)
        
        # Agregar a árbol de categorías
        ruta_categoria = [categoria] if categoria else ["Sin categoría"]
        self.arbol_categorias.agregar_libro_categoria(ruta_categoria, libro)
        
        return libro
    
    def buscar_por_isbn(self, isbn):
        """Búsqueda optimizada O(log n) con ABB"""
        return self.indice_isbn.buscar(isbn)
    
    def buscar_por_titulo(self, titulo):
        """Búsqueda parcial de títulos"""
        todos = self.indice_titulo.recorrido_inorden()
        return [l for l in todos if titulo.lower() in l.titulo.lower()]
    
    def buscar_por_autor(self, autor):
        """Búsqueda por autor"""
        libros = self.catalogo.listar()
        return [l for l in libros if autor.lower() in l.autor.lower()]
    
    def buscar_por_categoria(self, categoria):
        """Búsqueda por categoría usando árbol N-ario"""
        return self.arbol_categorias.listar_libros_categoria([categoria])
    
    def eliminar_libro(self, isbn):
        """Elimina libro de todos los índices"""
        libro = self.buscar_por_isbn(isbn)
        if libro:
            self.catalogo.eliminar(lambda l: l.isbn == isbn)
            self.indice_isbn.eliminar(isbn)
            return True
        return False
    
    def listar_todos(self):
        return self.catalogo.listar()
    
    def listar_disponibles(self):
        return [l for l in self.catalogo.listar() if l.esta_disponible()]
    
    def listar_ordenados_por_titulo(self):
        """Lista libros ordenados alfabéticamente usando AVL"""
        return self.indice_titulo.recorrido_inorden()
    
    def obtener_estadisticas_arboles(self):
        """Retorna estadísticas de los árboles para análisis"""
        return {
            "altura_abb_isbn": self.indice_isbn.altura(),
            "altura_avl_titulo": self.indice_titulo.altura(),
            "rotaciones_avl": self.indice_titulo.rotaciones,
            "total_libros": self.indice_isbn.tamanio,
            "comparaciones_ultima_busqueda": self.indice_isbn.comparaciones
        }
    
    def mostrar_categorias(self):
        """Muestra estructura de categorías"""
        return self.arbol_categorias.mostrar_estructura()

class GestorUsuarios:
    """Gestor optimizado con ABB para usuarios"""
    def __init__(self):
        self.usuarios = ListaEnlazada()
        self.indice_usuarios = ArbolBinarioBusqueda()  # ABB para búsqueda por ID
        self.contador_id = 1000
    
    def registrar_usuario(self, nombre, documento, direccion, telefono, email):
        id_usuario = self.contador_id
        self.contador_id += 1
        usuario = Usuario(id_usuario, nombre, documento, direccion, telefono, email)
        
        self.usuarios.agregar(usuario)
        self.indice_usuarios.insertar(id_usuario, usuario)
        
        return usuario
    
    def buscar_por_id(self, id_usuario):
        """Búsqueda optimizada O(log n)"""
        return self.indice_usuarios.buscar(id_usuario)
    
    def buscar_por_documento(self, documento):
        return self.usuarios.buscar(lambda u: u.documento == documento)
    
    def listar_todos(self):
        return self.usuarios.listar()
    
    def listar_ordenados(self):
        """Lista usuarios ordenados por ID usando ABB"""
        return self.indice_usuarios.recorrido_inorden()
    
    def desactivar_usuario(self, id_usuario):
        usuario = self.buscar_por_id(id_usuario)
        if usuario:
            usuario.activo = False
            return True
        return False

class GestorPrestamos:
    """Gestor de préstamos (mantiene estructuras lineales óptimas para FIFO/LIFO)"""
    def __init__(self):
        self.prestamos_activos = ListaEnlazada()
        self.listas_espera = {}
        self.contador_prestamo = 1
    
    def registrar_prestamo(self, usuario, libro, dias=14):
        if not libro.esta_disponible():
            return None, "Libro no disponible"
        
        if not usuario.activo:
            return None, "Usuario inactivo"
        
        id_prestamo = self.contador_prestamo
        self.contador_prestamo += 1
        prestamo = Prestamo(id_prestamo, usuario, libro, dias)
        
        self.prestamos_activos.agregar(prestamo)
        libro.copias_disponibles -= 1
        libro.veces_prestado += 1
        usuario.prestamos_activos += 1
        
        return prestamo, "Préstamo registrado exitosamente"
    
    def registrar_devolucion(self, id_prestamo):
        prestamo = self.prestamos_activos.buscar(lambda p: p.id_prestamo == id_prestamo)
        
        if not prestamo:
            return None, "Préstamo no encontrado"
        
        prestamo.fecha_devolucion = datetime.now()
        prestamo.estado = "Devuelto"
        prestamo.libro.copias_disponibles += 1
        prestamo.usuario.prestamos_activos -= 1
        
        multa = prestamo.calcular_multa()
        self.prestamos_activos.eliminar(lambda p: p.id_prestamo == id_prestamo)
        
        isbn = prestamo.libro.isbn
        if isbn in self.listas_espera and not self.listas_espera[isbn].esta_vacia():
            siguiente_usuario = self.listas_espera[isbn].frente()
            mensaje_espera = f"El libro '{prestamo.libro.titulo}' está disponible para {siguiente_usuario.nombre}"
        else:
            mensaje_espera = None
        
        return prestamo, multa, mensaje_espera
    
    def agregar_a_lista_espera(self, usuario, libro):
        if libro.isbn not in self.listas_espera:
            self.listas_espera[libro.isbn] = Cola()
        
        self.listas_espera[libro.isbn].encolar(usuario)
        posicion = len(self.listas_espera[libro.isbn].listar())
        return f"Usuario agregado a lista de espera. Posición: {posicion}"
    
    def listar_prestamos_activos(self):
        return self.prestamos_activos.listar()
    
    def listar_prestamos_usuario(self, usuario):
        prestamos = self.prestamos_activos.listar()
        return [p for p in prestamos if p.usuario.id_usuario == usuario.id_usuario]
    
    def listar_prestamos_vencidos(self):
        prestamos = self.prestamos_activos.listar()
        return [p for p in prestamos if p.esta_vencido()]
    
    def obtener_libros_mas_prestados(self, gestor_libros):
        """Obtiene top libros más prestados"""
        libros = gestor_libros.listar_todos()
        libros_ordenados = sorted(libros, key=lambda l: l.veces_prestado, reverse=True)
        return libros_ordenados[:10]

class SistemaBiblioteca:
    """Sistema principal integrado con estructuras lineales y no lineales"""
    def __init__(self):
        self.gestor_libros = GestorLibros()
        self.gestor_usuarios = GestorUsuarios()
        self.gestor_prestamos = GestorPrestamos()
        self.historial = Pila(capacidad=50)
        self.inicializar_datos_prueba()
    
    def inicializar_datos_prueba(self):
        # Libros de prueba con categorías
        libros_prueba = [
            ("Cien Años de Soledad", "Gabriel García Márquez", "Sudamericana", 1967, "Literatura", 3),
            ("El Principito", "Antoine de Saint-Exupéry", "Gallimard", 1943, "Infantil", 2),
            ("Don Quijote de la Mancha", "Miguel de Cervantes", "Francisco de Robles", 1605, "Clásico", 2),
            ("1984", "George Orwell", "Secker & Warburg", 1949, "Literatura", 4),
            ("Crónica de una Muerte Anunciada", "Gabriel García Márquez", "Oveja Negra", 1981, "Literatura", 2),
            ("Fundación", "Isaac Asimov", "Gnome Press", 1951, "Literatura", 3),
            ("El Hobbit", "J.R.R. Tolkien", "George Allen & Unwin", 1937, "Literatura", 2),
            ("Álgebra Lineal", "Howard Anton", "Wiley", 2010, "Ciencias", 3),
        ]
        
        for libro_data in libros_prueba:
            self.gestor_libros.agregar_libro(*libro_data)
        
        # Usuarios de prueba
        usuarios_prueba = [
            ("Juan Pérez", "123456789", "Calle 10 #20-30", "3001234567", "juan@email.com"),
            ("María González", "987654321", "Carrera 15 #30-40", "3109876543", "maria@email.com"),
            ("Carlos Rodríguez", "456789123", "Avenida 20 #50-60", "3207654321", "carlos@email.com"),
        ]
        
        for usuario_data in usuarios_prueba:
            self.gestor_usuarios.registrar_usuario(*usuario_data)
    
    def registrar_operacion(self, tipo, descripcion):
        operacion = Operacion(tipo, descripcion)
        self.historial.apilar(operacion)
    
    def limpiar_pantalla(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        input("\nPresione Enter para continuar...")

# ==================== INTERFAZ DE USUARIO ====================

def mostrar_menu_principal():
    print("\n" + "="*60)
    print("    SISTEMA DE GESTIÓN DE BIBLIOTECA v2.0".center(60))
    print("    [Con Estructuras No Lineales - Árboles]".center(60))
    print("="*60)
    print("\n1. Gestión de Libros")
    print("2. Gestión de Usuarios")
    print("3. Préstamos y Devoluciones")
    print("4. Consultas y Reportes")
    print("5. Análisis de Eficiencia (Árboles)")
    print("6. Navegación por Categorías")
    print("7. Historial de Operaciones")
    print("8. Salir")
    print("\n" + "-"*60)

def menu_gestion_libros(sistema):
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    GESTIÓN DE LIBROS".center(60))
        print("="*60)
        print("\n1. Agregar nuevo libro")
        print("2. Buscar libro (optimizado con árboles)")
        print("3. Listar todos los libros")
        print("4. Listar libros disponibles")
        print("5. Listar ordenados alfabéticamente (AVL)")
        print("6. Eliminar libro")
        print("7. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- AGREGAR NUEVO LIBRO ---")
            titulo = input("Título: ")
            autor = input("Autor: ")
            editorial = input("Editorial: ")
            anio = input("Año de publicación: ")
            
            print("\nCategorías disponibles:")
            print("Literatura, Ciencias, Historia, Infantil, Clásico")
            categoria = input("Categoría: ")
            
            copias = int(input("Número de copias: "))
            
            libro = sistema.gestor_libros.agregar_libro(titulo, autor, editorial, anio, categoria, copias)
            sistema.registrar_operacion("AGREGAR_LIBRO", f"Agregado: {libro.titulo} [{libro.isbn}]")
            print(f"\n✓ Libro agregado exitosamente.")
            print(f"  ISBN: {libro.isbn}")
            print(f"  Indexado en ABB (ISBN) y AVL (Título)")
            sistema.pausar()
        
        elif opcion == "2":
            print("\n--- BUSCAR LIBRO (Optimizado con Árboles) ---")
            print("1. Buscar por ISBN (ABB - O(log n))")
            print("2. Buscar por título (AVL)")
            print("3. Buscar por autor")
            print("4. Buscar por categoría (Árbol N-ario)")
            criterio = input("\nSeleccione criterio: ")
            
            if criterio == "1":
                isbn = input("Ingrese ISBN: ")
                libro = sistema.gestor_libros.buscar_por_isbn(isbn)
                stats = sistema.gestor_libros.obtener_estadisticas_arboles()
                
                if libro:
                    print(f"\n✓ Libro encontrado en {stats['comparaciones_ultima_busqueda']} comparaciones:")
                    print(f"  {libro}")
                    print(f"  Editorial: {libro.editorial} | Año: {libro.anio}")
                else:
                    print("\n✗ Libro no encontrado")
            
            elif criterio == "2":
                titulo = input("Ingrese título (parcial): ")
                libros = sistema.gestor_libros.buscar_por_titulo(titulo)
                if libros:
                    print(f"\n✓ Se encontraron {len(libros)} libro(s):")
                    for libro in libros:
                        print(f"  - {libro}")
                else:
                    print("\n✗ No se encontraron libros")
            
            elif criterio == "3":
                autor = input("Ingrese autor (parcial): ")
                libros = sistema.gestor_libros.buscar_por_autor(autor)
                if libros:
                    print(f"\n✓ Se encontraron {len(libros)} libro(s):")
                    for libro in libros:
                        print(f"  - {libro}")
                else:
                    print("\n✗ No se encontraron libros")
            
            elif criterio == "4":
                print("\nCategorías: Literatura, Ciencias, Historia, Infantil, Clásico")
                categoria = input("Ingrese categoría: ")
                libros = sistema.gestor_libros.buscar_por_categoria(categoria)
                if libros:
                    print(f"\n✓ Libros en categoría '{categoria}': {len(libros)}")
                    for libro in libros:
                        print(f"  - {libro}")
                else:
                    print(f"\n✗ No hay libros en la categoría '{categoria}'")
            
            sistema.pausar()
        
        elif opcion == "3":
            libros = sistema.gestor_libros.listar_todos()
            print(f"\n--- CATÁLOGO COMPLETO ({len(libros)} libros) ---")
            for libro in libros:
                print(f"\n{libro}")
                print(f"  Editorial: {libro.editorial} | Año: {libro.anio}")
                print(f"  Categoría: {libro.categoria} | Prestado {libro.veces_prestado} veces")
            sistema.pausar()
        
        elif opcion == "4":
            libros = sistema.gestor_libros.listar_disponibles()
            print(f"\n--- LIBROS DISPONIBLES ({len(libros)} libros) ---")
            for libro in libros:
                print(f"  - {libro}")
            sistema.pausar()
        
        elif opcion == "5":
            libros = sistema.gestor_libros.listar_ordenados_por_titulo()
            print(f"\n--- LIBROS ORDENADOS ALFABÉTICAMENTE (usando AVL) ---")
            print(f"Total: {len(libros)} libros\n")
            for i, libro in enumerate(libros, 1):
                print(f"{i}. {libro}")
            sistema.pausar()
        
        elif opcion == "6":
            isbn = input("\nIngrese ISBN del libro a eliminar: ")
            if sistema.gestor_libros.eliminar_libro(isbn):
                sistema.registrar_operacion("ELIMINAR_LIBRO", f"Eliminado libro ISBN: {isbn}")
                print("\n✓ Libro eliminado de todos los índices")
            else:
                print("\n✗ Libro no encontrado")
            sistema.pausar()
        
        elif opcion == "7":
            break

def menu_gestion_usuarios(sistema):
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    GESTIÓN DE USUARIOS".center(60))
        print("="*60)
        print("\n1. Registrar nuevo usuario")
        print("2. Buscar usuario (optimizado con ABB)")
        print("3. Listar todos los usuarios")
        print("4. Listar usuarios ordenados por ID")
        print("5. Desactivar usuario")
        print("6. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- REGISTRAR NUEVO USUARIO ---")
            nombre = input("Nombre completo: ")
            documento = input("Documento de identidad: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            email = input("Email: ")
            
            usuario = sistema.gestor_usuarios.registrar_usuario(nombre, documento, direccion, telefono, email)
            sistema.registrar_operacion("REGISTRAR_USUARIO", f"Registrado: {usuario.nombre} [ID: {usuario.id_usuario}]")
            print(f"\n✓ Usuario registrado exitosamente.")
            print(f"  ID: {usuario.id_usuario}")
            print(f"  Indexado en ABB para búsqueda rápida")
            sistema.pausar()
        
        elif opcion == "2":
            print("\n--- BUSCAR USUARIO (ABB - O(log n)) ---")
            print("1. Buscar por ID")
            print("2. Buscar por documento")
            criterio = input("\nSeleccione criterio: ")
            
            if criterio == "1":
                id_usuario = int(input("Ingrese ID: "))
                usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            elif criterio == "2":
                documento = input("Ingrese documento: ")
                usuario = sistema.gestor_usuarios.buscar_por_documento(documento)
            else:
                usuario = None
            
            if usuario:
                print(f"\n✓ Usuario encontrado:")
                print(f"  {usuario}")
                print(f"  Documento: {usuario.documento}")
                print(f"  Dirección: {usuario.direccion}")
                print(f"  Teléfono: {usuario.telefono}")
                print(f"  Email: {usuario.email}")
                print(f"  Registrado: {usuario.fecha_registro.strftime('%Y-%m-%d')}")
            else:
                print("\n✗ Usuario no encontrado")
            sistema.pausar()
        
        elif opcion == "3":
            usuarios = sistema.gestor_usuarios.listar_todos()
            print(f"\n--- TODOS LOS USUARIOS ({len(usuarios)} usuarios) ---")
            for usuario in usuarios:
                print(f"  - {usuario}")
            sistema.pausar()
        
        elif opcion == "4":
            usuarios = sistema.gestor_usuarios.listar_ordenados()
            print(f"\n--- USUARIOS ORDENADOS POR ID (usando ABB) ---")
            for usuario in usuarios:
                print(f"  - {usuario}")
            sistema.pausar()
        
        elif opcion == "5":
            id_usuario = int(input("\nIngrese ID del usuario a desactivar: "))
            if sistema.gestor_usuarios.desactivar_usuario(id_usuario):
                sistema.registrar_operacion("DESACTIVAR_USUARIO", f"Desactivado usuario ID: {id_usuario}")
                print("\n✓ Usuario desactivado exitosamente")
            else:
                print("\n✗ Usuario no encontrado")
            sistema.pausar()
        
        elif opcion == "6":
            break

def menu_prestamos(sistema):
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    PRÉSTAMOS Y DEVOLUCIONES".center(60))
        print("="*60)
        print("\n1. Registrar préstamo")
        print("2. Registrar devolución")
        print("3. Listar préstamos activos")
        print("4. Listar préstamos vencidos")
        print("5. Agregar a lista de espera (Cola)")
        print("6. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- REGISTRAR PRÉSTAMO ---")
            id_usuario = int(input("ID del usuario: "))
            isbn = input("ISBN del libro: ")
            
            usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            libro = sistema.gestor_libros.buscar_por_isbn(isbn)
            
            if not usuario:
                print("\n✗ Usuario no encontrado")
            elif not libro:
                print("\n✗ Libro no encontrado")
            else:
                prestamo, mensaje = sistema.gestor_prestamos.registrar_prestamo(usuario, libro)
                if prestamo:
                    sistema.registrar_operacion("PRÉSTAMO", f"{usuario.nombre} - {libro.titulo}")
                    print(f"\n✓ {mensaje}")
                    print(f"  Préstamo #{prestamo.id_prestamo}")
                    print(f"  Vencimiento: {prestamo.fecha_vencimiento.strftime('%Y-%m-%d')}")
                else:
                    print(f"\n✗ {mensaje}")
            sistema.pausar()
        
        elif opcion == "2":
            print("\n--- REGISTRAR DEVOLUCIÓN ---")
            id_prestamo = int(input("ID del préstamo: "))
            
            resultado = sistema.gestor_prestamos.registrar_devolucion(id_prestamo)
            if resultado[0]:
                prestamo, multa, mensaje_espera = resultado
                sistema.registrar_operacion("DEVOLUCIÓN", f"Préstamo #{id_prestamo} - {prestamo.libro.titulo}")
                print(f"\n✓ Devolución registrada exitosamente")
                if multa > 0:
                    print(f"  ⚠ Multa por retraso: ${multa:,.0f}")
                else:
                    print(f"  Sin multas")
                if mensaje_espera:
                    print(f"  📢 {mensaje_espera}")
            else:
                print(f"\n✗ {resultado[1]}")
            sistema.pausar()
        
        elif opcion == "3":
            prestamos = sistema.gestor_prestamos.listar_prestamos_activos()
            print(f"\n--- PRÉSTAMOS ACTIVOS ({len(prestamos)} préstamos) ---")
            for prestamo in prestamos:
                print(f"\n  {prestamo}")
                if prestamo.esta_vencido():
                    print(f"    ⚠ VENCIDO - Multa: ${prestamo.calcular_multa():,.0f}")
            sistema.pausar()
        
        elif opcion == "4":
            prestamos = sistema.gestor_prestamos.listar_prestamos_vencidos()
            print(f"\n--- PRÉSTAMOS VENCIDOS ({len(prestamos)} préstamos) ---")
            for prestamo in prestamos:
                print(f"\n  {prestamo}")
                print(f"    Multa acumulada: ${prestamo.calcular_multa():,.0f}")
            sistema.pausar()
        
        elif opcion == "5":
            print("\n--- AGREGAR A LISTA DE ESPERA (Cola FIFO) ---")
            id_usuario = int(input("ID del usuario: "))
            isbn = input("ISBN del libro: ")
            
            usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            libro = sistema.gestor_libros.buscar_por_isbn(isbn)
            
            if not usuario:
                print("\n✗ Usuario no encontrado")
            elif not libro:
                print("\n✗ Libro no encontrado")
            else:
                mensaje = sistema.gestor_prestamos.agregar_a_lista_espera(usuario, libro)
                sistema.registrar_operacion("LISTA_ESPERA", f"{usuario.nombre} - {libro.titulo}")
                print(f"\n✓ {mensaje}")
            sistema.pausar()
        
        elif opcion == "6":
            break

def menu_consultas(sistema):
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    CONSULTAS Y REPORTES".center(60))
        print("="*60)
        print("\n1. Estadísticas generales")
        print("2. Préstamos por usuario")
        print("3. Libros más prestados")
        print("4. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            total_libros = len(sistema.gestor_libros.listar_todos())
            libros_disponibles = len(sistema.gestor_libros.listar_disponibles())
            total_usuarios = len(sistema.gestor_usuarios.listar_todos())
            prestamos_activos = len(sistema.gestor_prestamos.listar_prestamos_activos())
            prestamos_vencidos = len(sistema.gestor_prestamos.listar_prestamos_vencidos())
            
            print("\n--- ESTADÍSTICAS GENERALES ---")
            print(f"\n  📚 Total de libros en catálogo: {total_libros}")
            print(f"  ✓ Libros disponibles: {libros_disponibles}")
            print(f"  👥 Usuarios registrados: {total_usuarios}")
            print(f"  📖 Préstamos activos: {prestamos_activos}")
            print(f"  ⚠ Préstamos vencidos: {prestamos_vencidos}")
            sistema.pausar()
        
        elif opcion == "2":
            id_usuario = int(input("\nIngrese ID del usuario: "))
            usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            
            if usuario:
                prestamos = sistema.gestor_prestamos.listar_prestamos_usuario(usuario)
                print(f"\n--- PRÉSTAMOS DE {usuario.nombre} ---")
                print(f"  Préstamos activos: {len(prestamos)}")
                for prestamo in prestamos:
                    print(f"\n  {prestamo}")
            else:
                print("\n✗ Usuario no encontrado")
            sistema.pausar()
        
        elif opcion == "3":
            libros = sistema.gestor_prestamos.obtener_libros_mas_prestados(sistema.gestor_libros)
            print(f"\n--- TOP 10 LIBROS MÁS PRESTADOS ---")
            for i, libro in enumerate(libros, 1):
                print(f"\n  {i}. {libro.titulo} - {libro.autor}")
                print(f"     Prestado {libro.veces_prestado} veces")
            sistema.pausar()
        
        elif opcion == "4":
            break

def menu_analisis_eficiencia(sistema):
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    ANÁLISIS DE EFICIENCIA - ESTRUCTURAS DE ÁRBOLES".center(60))
    print("="*60)
    
    stats = sistema.gestor_libros.obtener_estadisticas_arboles()
    
    print("\n--- ESTADÍSTICAS DE ÁRBOLES ---\n")
    print(f"  📊 Total de libros indexados: {stats['total_libros']}")
    print(f"\n  🌳 Árbol Binario de Búsqueda (ABB) - Índice por ISBN:")
    print(f"     - Altura actual: {stats['altura_abb_isbn']} niveles")
    print(f"     - Altura ideal log₂({stats['total_libros']}): ~{stats['total_libros'].bit_length() - 1} niveles")
    print(f"     - Última búsqueda: {stats['comparaciones_ultima_busqueda']} comparaciones")
    
    print(f"\n  ⚖️ Árbol AVL (Auto-balanceado) - Índice por Título:")
    print(f"     - Altura actual: {stats['altura_avl_titulo']} niveles (siempre balanceado)")
    print(f"     - Rotaciones ejecutadas: {stats['rotaciones_avl']}")
    print(f"     - Garantiza O(log n) en peor caso")
    
    print(f"\n  📂 Árbol N-ario - Sistema de Categorías:")
    print(f"     - Permite navegación jerárquica")
    print(f"     - Estructura multinivel de categorías")
    
    print("\n--- COMPARACIÓN DE EFICIENCIA ---\n")
    print(f"  ⏱️ Búsqueda en Lista Enlazada: O(n) = {stats['total_libros']} comparaciones")
    print(f"  ⚡ Búsqueda en ABB/AVL: O(log n) = ~{stats['altura_abb_isbn']} comparaciones")
    print(f"  🚀 Mejora de rendimiento: ~{stats['total_libros'] / max(stats['altura_abb_isbn'], 1):.1f}x más rápido")
    
    print("\n--- CONCLUSIONES ---\n")
    if stats['altura_abb_isbn'] <= stats['total_libros'].bit_length():
        print("  ✓ Los árboles están bien balanceados")
    else:
        print("  ⚠ Considerar re-balanceo del ABB")
    
    print(f"\n  💡 Con {stats['total_libros']} libros:")
    print(f"     - Estructura lineal: búsqueda promedio {stats['total_libros'] // 2} pasos")
    print(f"     - Estructura de árbol: búsqueda promedio {stats['altura_abb_isbn']} pasos")
    
    sistema.pausar()

def menu_navegacion_categorias(sistema):
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    NAVEGACIÓN POR CATEGORÍAS (Árbol N-ario)".center(60))
    print("="*60)
    
    print("\n--- ESTRUCTURA JERÁRQUICA DE CATEGORÍAS ---\n")
    estructura = sistema.gestor_libros.mostrar_categorias()
    for linea in estructura:
        print(f"  {linea}")
    
    print("\n\n--- BUSCAR LIBROS POR CATEGORÍA ---")
    print("\nCategorías disponibles:")
    print("  • Literatura")
    print("  • Ciencias")
    print("  • Historia")
    print("  • Infantil")
    print("  • Clásico")
    
    categoria = input("\nIngrese categoría para ver libros: ")
    libros = sistema.gestor_libros.buscar_por_categoria(categoria)
    
    if libros:
        print(f"\n✓ Libros en '{categoria}': {len(libros)}")
        for libro in libros:
            print(f"  - {libro}")
    else:
        print(f"\n✗ No hay libros en la categoría '{categoria}'")
    
    sistema.pausar()

def menu_historial(sistema):
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    HISTORIAL DE OPERACIONES (Pila LIFO)".center(60))
    print("="*60)
    
    operaciones = sistema.historial.listar()
    if operaciones:
        print(f"\n  Últimas {len(operaciones)} operaciones (más reciente primero):")
        for i, op in enumerate(operaciones[:20], 1):
            print(f"\n  {i}. {op}")
    else:
        print("\n  No hay operaciones registradas")
    
    sistema.pausar()

def ejecutar_sistema():
    sistema = SistemaBiblioteca()
    
    while True:
        sistema.limpiar_pantalla()
        mostrar_menu_principal()
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            menu_gestion_libros(sistema)
        elif opcion == "2":
            menu_gestion_usuarios(sistema)
        elif opcion == "3":
            menu_prestamos(sistema)
        elif opcion == "4":
            menu_consultas(sistema)
        elif opcion == "5":
            menu_analisis_eficiencia(sistema)
        elif opcion == "6":
            menu_navegacion_categorias(sistema)
        elif opcion == "7":
            menu_historial(sistema)
        elif opcion == "8":
            print("\n" + "="*60)
            print("  ¡Gracias por usar el Sistema de Gestión de Biblioteca!".center(60))
            print("  [Versión 2.0 - Con Estructuras No Lineales]".center(60))
            print("="*60)
            break
        else:
            print("\n✗ Opción inválida. Intente nuevamente.")
            sistema.pausar()

# ==================== PUNTO DE ENTRADA ====================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("  Sistema de Gestión de Biblioteca v2.0".center(60))
    print("  [Refinamiento 2 - Estructuras No Lineales]".center(60))
    print("="*60)
    print("\n  Características:")
    print("    • Árbol Binario de Búsqueda (ABB) para catálogo")
    print("    • Árbol AVL auto-balanceado para títulos")
    print("    • Árbol N-ario para sistema de categorías")
    print("    • Búsquedas optimizadas O(log n)")
    print("="*60)
    input("\nPresione Enter para comenzar...")
    ejecutar_sistema()
