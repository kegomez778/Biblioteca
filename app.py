from datetime import datetime, timedelta
from typing import Optional, List, Dict, Set
import os
from collections import deque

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
    
    def insertar(self, clave, dato):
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
            nodo.dato = dato
    
    def buscar(self, clave):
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
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        return elementos
    
    def _inorden_recursivo(self, nodo, elementos):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, elementos)
            elementos.append(nodo.dato)
            self._inorden_recursivo(nodo.derecho, elementos)

# ==================== ESTRUCTURAS DE GRAFOS ====================

class GrafoInteracciones:
    """
    Grafo ponderado no dirigido para modelar interacciones usuario-libro
    Nodos: Usuarios y Libros
    Aristas: Relaciones de préstamo (peso = frecuencia de interacción)
    """
    def __init__(self):
        self.grafo = {}  # {nodo: {vecino: peso}}
        self.tipo_nodo = {}  # {nodo: 'usuario' o 'libro'}
        self.total_aristas = 0
    
    def agregar_nodo(self, nodo_id, tipo):
        """Agrega un nodo (usuario o libro) al grafo"""
        if nodo_id not in self.grafo:
            self.grafo[nodo_id] = {}
            self.tipo_nodo[nodo_id] = tipo
    
    def agregar_arista(self, nodo1, nodo2, peso=1):
        """Agrega/actualiza arista entre usuario y libro"""
        if nodo1 not in self.grafo:
            return False
        if nodo2 not in self.grafo:
            return False
        
        # Grafo no dirigido
        if nodo2 in self.grafo[nodo1]:
            self.grafo[nodo1][nodo2] += peso
            self.grafo[nodo2][nodo1] += peso
        else:
            self.grafo[nodo1][nodo2] = peso
            self.grafo[nodo2][nodo1] = peso
            self.total_aristas += 1
        return True
    
    def obtener_vecinos(self, nodo_id):
        """Retorna vecinos de un nodo con sus pesos"""
        return self.grafo.get(nodo_id, {})
    
    def obtener_grado(self, nodo_id):
        """Retorna el grado de un nodo (número de conexiones)"""
        return len(self.grafo.get(nodo_id, {}))
    
    def recomendar_libros(self, usuario_id, top_n=5):
        """
        Sistema de recomendación basado en grafos:
        1. Encuentra usuarios similares (vecinos de segundo nivel)
        2. Recomienda libros que ellos han leído
        """
        if usuario_id not in self.grafo:
            return []
        
        # Libros que el usuario ya ha leído
        libros_leidos = set(self.obtener_vecinos(usuario_id).keys())
        
        # Buscar usuarios similares (que leyeron los mismos libros)
        usuarios_similares = {}
        for libro in libros_leidos:
            for usuario in self.obtener_vecinos(libro):
                if usuario != usuario_id and self.tipo_nodo[usuario] == 'usuario':
                    if usuario not in usuarios_similares:
                        usuarios_similares[usuario] = 0
                    usuarios_similares[usuario] += self.grafo[libro][usuario]
        
        # Recopilar libros recomendados con puntajes
        libros_recomendados = {}
        for usuario_similar, similitud in usuarios_similares.items():
            for libro in self.obtener_vecinos(usuario_similar):
                if libro not in libros_leidos and self.tipo_nodo[libro] == 'libro':
                    if libro not in libros_recomendados:
                        libros_recomendados[libro] = 0
                    # Puntaje = frecuencia * similitud del usuario
                    libros_recomendados[libro] += self.grafo[usuario_similar][libro] * similitud
        
        # Ordenar y retornar top N
        recomendaciones = sorted(libros_recomendados.items(), key=lambda x: x[1], reverse=True)
        return recomendaciones[:top_n]
    
    def encontrar_camino_bfs(self, inicio, fin):
        """Encuentra el camino más corto usando BFS"""
        if inicio not in self.grafo or fin not in self.grafo:
            return None
        
        visitados = {inicio}
        cola = deque([(inicio, [inicio])])
        
        while cola:
            nodo_actual, camino = cola.popleft()
            
            if nodo_actual == fin:
                return camino
            
            for vecino in self.grafo[nodo_actual]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append((vecino, camino + [vecino]))
        
        return None
    
    def calcular_centralidad(self):
        """Calcula la centralidad de grado para identificar nodos importantes"""
        centralidad = {}
        for nodo in self.grafo:
            grado = self.obtener_grado(nodo)
            peso_total = sum(self.grafo[nodo].values())
            centralidad[nodo] = {'grado': grado, 'peso_total': peso_total}
        return centralidad
    
    def obtener_estadisticas(self):
        """Retorna estadísticas del grafo"""
        total_nodos = len(self.grafo)
        usuarios = sum(1 for t in self.tipo_nodo.values() if t == 'usuario')
        libros = sum(1 for t in self.tipo_nodo.values() if t == 'libro')
        
        grados = [self.obtener_grado(n) for n in self.grafo]
        grado_promedio = sum(grados) / len(grados) if grados else 0
        
        return {
            'total_nodos': total_nodos,
            'total_usuarios': usuarios,
            'total_libros': libros,
            'total_aristas': self.total_aristas,
            'grado_promedio': grado_promedio,
            'densidad': (2 * self.total_aristas) / (total_nodos * (total_nodos - 1)) if total_nodos > 1 else 0
        }

class GrafoSimilitud:
    """
    Grafo no dirigido ponderado para modelar similitud entre libros
    Nodos: Libros
    Aristas: Similitud basada en categoría, autor, usuarios compartidos
    """
    def __init__(self):
        self.grafo = {}  # {libro_id: {libro_similar: peso_similitud}}
    
    def agregar_nodo(self, libro_id):
        if libro_id not in self.grafo:
            self.grafo[libro_id] = {}
    
    def calcular_similitud(self, libro1, libro2):
        """Calcula similitud entre dos libros"""
        peso = 0
        
        # Mismo autor: +3 puntos
        if libro1.autor == libro2.autor:
            peso += 3
        
        # Misma categoría: +2 puntos
        if libro1.categoria == libro2.categoria:
            peso += 2
        
        # Misma década: +1 punto
        if abs(libro1.anio - libro2.anio) <= 10:
            peso += 1
        
        return peso
    
    def agregar_arista(self, libro1_id, libro2_id, peso):
        """Agrega arista de similitud"""
        if libro1_id not in self.grafo:
            self.grafo[libro1_id] = {}
        if libro2_id not in self.grafo:
            self.grafo[libro2_id] = {}
        
        self.grafo[libro1_id][libro2_id] = peso
        self.grafo[libro2_id][libro1_id] = peso
    
    def obtener_similares(self, libro_id, top_n=5):
        """Retorna libros más similares"""
        if libro_id not in self.grafo:
            return []
        
        similares = sorted(self.grafo[libro_id].items(), key=lambda x: x[1], reverse=True)
        return similares[:top_n]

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
        self.historial_prestamos = []  # Para análisis de grafos
    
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

class Operacion:
    """Clase para registrar operaciones en el historial"""
    def __init__(self, tipo, descripcion):
        self.tipo = tipo
        self.descripcion = descripcion
        self.fecha_hora = datetime.now()
    
    def __str__(self):
        return f"[{self.fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}] {self.tipo}: {self.descripcion}"

# ==================== GESTORES DEL SISTEMA ====================

class GestorLibros:
    """Gestor optimizado con árboles e integración con grafos"""
    def __init__(self):
        self.catalogo = ListaEnlazada()
        self.indice_isbn = ArbolBinarioBusqueda()
        self.contador_isbn = 1000
    
    def agregar_libro(self, titulo, autor, editorial, anio, categoria, copias=1):
        isbn = f"978-{self.contador_isbn}"
        self.contador_isbn += 1
        libro = Libro(isbn, titulo, autor, editorial, anio, categoria, copias)
        
        self.catalogo.agregar(libro)
        self.indice_isbn.insertar(isbn, libro)
        
        return libro
    
    def buscar_por_isbn(self, isbn):
        return self.indice_isbn.buscar(isbn)
    
    def buscar_por_titulo(self, titulo):
        libros = self.catalogo.listar()
        return [l for l in libros if titulo.lower() in l.titulo.lower()]
    
    def buscar_por_autor(self, autor):
        libros = self.catalogo.listar()
        return [l for l in libros if autor.lower() in l.autor.lower()]
    
    def listar_todos(self):
        return self.catalogo.listar()
    
    def listar_ordenados_por_titulo(self):
        # CORREGIDO: Ahora sí ordena por título
        libros = self.catalogo.listar()
        return sorted(libros, key=lambda x: x.titulo.lower())

class GestorUsuarios:
    """Gestor con ABB para usuarios"""
    def __init__(self):
        self.usuarios = ListaEnlazada()
        self.indice_usuarios = ArbolBinarioBusqueda()
        self.contador_id = 1000
    
    def registrar_usuario(self, nombre, documento, direccion, telefono, email):
        id_usuario = self.contador_id
        self.contador_id += 1
        usuario = Usuario(id_usuario, nombre, documento, direccion, telefono, email)
        
        self.usuarios.agregar(usuario)
        self.indice_usuarios.insertar(id_usuario, usuario)
        
        return usuario
    
    def buscar_por_id(self, id_usuario):
        return self.indice_usuarios.buscar(id_usuario)
    
    def listar_todos(self):
        return self.usuarios.listar()

class GestorPrestamos:
    """Gestor de préstamos con integración de grafos"""
    def __init__(self, grafo_interacciones):
        self.prestamos_activos = ListaEnlazada()
        self.listas_espera = {}
        self.contador_prestamo = 1
        self.grafo = grafo_interacciones
    
    def registrar_prestamo(self, usuario, libro, dias=14):
        if not libro.esta_disponible():
            return None, "Libro no disponible"
        
        if not usuario.activo:
            return None, "Usuario inactivo"
        
        # Límite de préstamos (MEJORA AGREGADA)
        if usuario.prestamos_activos >= 3:
            return None, "Límite de préstamos alcanzado (máximo 3)"
        
        id_prestamo = self.contador_prestamo
        self.contador_prestamo += 1
        prestamo = Prestamo(id_prestamo, usuario, libro, dias)
        
        self.prestamos_activos.agregar(prestamo)
        libro.copias_disponibles -= 1
        libro.veces_prestado += 1
        usuario.prestamos_activos += 1
        usuario.historial_prestamos.append(libro.isbn)
        
        # ACTUALIZAR GRAFO: Registrar interacción usuario-libro
        self.grafo.agregar_arista(f"U{usuario.id_usuario}", f"L{libro.isbn}", peso=1)
        
        return prestamo, "Préstamo registrado exitosamente"
    
    def registrar_devolucion(self, id_prestamo):
        prestamo = self.prestamos_activos.buscar(lambda p: p.id_prestamo == id_prestamo)
        
        if not prestamo:
            return None, "Préstamo no encontrado"
        
        prestamo.fecha_devolucion = datetime.now()
        prestamo.estado = "Devuelto"
        prestamo.libro.copias_disponibles += 1
        prestamo.usuario.prestamos_activos -= 1
        
        multa = 0
        if datetime.now() > prestamo.fecha_vencimiento:
            dias_retraso = (datetime.now() - prestamo.fecha_vencimiento).days
            multa = dias_retraso * 1000
        
        self.prestamos_activos.eliminar(lambda p: p.id_prestamo == id_prestamo)
        
        return prestamo, multa
    
    def listar_prestamos_activos(self):
        return self.prestamos_activos.listar()

class SistemaBiblioteca:
    """Sistema principal con grafos integrados"""
    def __init__(self):
        # Grafos
        self.grafo_interacciones = GrafoInteracciones()
        self.grafo_similitud = GrafoSimilitud()
        
        # Gestores
        self.gestor_libros = GestorLibros()
        self.gestor_usuarios = GestorUsuarios()
        self.gestor_prestamos = GestorPrestamos(self.grafo_interacciones)
        
        self.historial = Pila(capacidad=50)
        self.inicializar_datos_prueba()
    
    def inicializar_datos_prueba(self):
        # Libros de prueba
        libros_prueba = [
            ("Cien Años de Soledad", "Gabriel García Márquez", "Sudamericana", 1967, "Literatura", 3),
            ("El Principito", "Antoine de Saint-Exupéry", "Gallimard", 1943, "Infantil", 2),
            ("Don Quijote de la Mancha", "Miguel de Cervantes", "Francisco de Robles", 1605, "Clásico", 2),
            ("1984", "George Orwell", "Secker & Warburg", 1949, "Literatura", 4),
            ("Crónica de una Muerte Anunciada", "Gabriel García Márquez", "Oveja Negra", 1981, "Literatura", 2),
            ("Fundación", "Isaac Asimov", "Gnome Press", 1951, "Ciencia Ficción", 3),
            ("El Hobbit", "J.R.R. Tolkien", "George Allen & Unwin", 1937, "Fantasía", 2),
            ("Álgebra Lineal", "Howard Anton", "Wiley", 2010, "Ciencias", 3),
        ]
        
        for libro_data in libros_prueba:
            libro = self.gestor_libros.agregar_libro(*libro_data)
            # Agregar libro al grafo de interacciones
            self.grafo_interacciones.agregar_nodo(f"L{libro.isbn}", 'libro')
            # Agregar al grafo de similitud
            self.grafo_similitud.agregar_nodo(libro.isbn)
        
        # Calcular similitudes entre libros
        libros = self.gestor_libros.listar_todos()
        for i, libro1 in enumerate(libros):
            for libro2 in libros[i+1:]:
                similitud = self.grafo_similitud.calcular_similitud(libro1, libro2)
                if similitud > 0:
                    self.grafo_similitud.agregar_arista(libro1.isbn, libro2.isbn, similitud)
        
        # Usuarios de prueba
        usuarios_prueba = [
            ("Juan Pérez", "123456789", "Calle 10 #20-30", "3001234567", "juan@email.com"),
            ("María González", "987654321", "Carrera 15 #30-40", "3109876543", "maria@email.com"),
            ("Carlos Rodríguez", "456789123", "Avenida 20 #50-60", "3207654321", "carlos@email.com"),
        ]
        
        for usuario_data in usuarios_prueba:
            usuario = self.gestor_usuarios.registrar_usuario(*usuario_data)
            # Agregar usuario al grafo
            self.grafo_interacciones.agregar_nodo(f"U{usuario.id_usuario}", 'usuario')
    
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
    print("    SISTEMA DE GESTIÓN DE BIBLIOTECA v3.0".center(60))
    print("    [Con Grafos - Refinamiento 3]".center(60))
    print("="*60)
    print("\n1. Gestión de Libros")
    print("2. Gestión de Usuarios")
    print("3. Préstamos y Devoluciones")
    print("4. Sistema de Recomendaciones (Grafos)")
    print("5. Análisis de Similitud entre Libros")
    print("6. Estadísticas del Grafo")
    print("7. Historial de Operaciones")
    print("8. Salir")
    print("\n" + "-"*60)

def menu_recomendaciones(sistema):
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    SISTEMA DE RECOMENDACIONES (Basado en Grafos)".center(60))
    print("="*60)
    
    try:
        id_usuario = int(input("\nIngrese ID del usuario: "))
        usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
        
        if not usuario:
            print("\n✗ Usuario no encontrado")
            sistema.pausar()
            return
        
        print(f"\n--- RECOMENDACIONES PARA: {usuario.nombre} ---")
        
        # Obtener recomendaciones del grafo
        recomendaciones = sistema.grafo_interacciones.recomendar_libros(f"U{id_usuario}", top_n=5)
        
        if not recomendaciones:
            print("\n  No hay suficientes datos para generar recomendaciones.")
            print("  Sugerencia: Realice más préstamos para mejorar el sistema.")
        else:
            print(f"\n  📚 Top {len(recomendaciones)} libros recomendados:\n")
            for i, (libro_id, puntaje) in enumerate(recomendaciones, 1):
                isbn = libro_id[1:]  # Remover prefijo 'L'
                libro = sistema.gestor_libros.buscar_por_isbn(isbn)
                if libro:
                    print(f"  {i}. {libro.titulo} - {libro.autor}")
                    print(f"     Puntaje de recomendación: {puntaje:.2f}")
                    print(f"     Categoría: {libro.categoria}")
                    print()
    except ValueError:
        print("\n✗ ID de usuario debe ser un número")
    
    sistema.pausar()

def menu_similitud(sistema):
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    ANÁLISIS DE SIMILITUD ENTRE LIBROS".center(60))
    print("="*60)
    
    isbn = input("\nIngrese ISBN del libro: ")
    libro = sistema.gestor_libros.buscar_por_isbn(isbn)
    
    if not libro:
        print("\n✗ Libro no encontrado")
        sistema.pausar()
        return
    
    print(f"\n--- LIBROS SIMILARES A: {libro.titulo} ---")
    
    similares = sistema.grafo_similitud.obtener_similares(isbn, top_n=5)
    
    if not similares:
        print("\n  No se encontraron libros similares.")
    else:
        print(f"\n  📖 Libros más similares:\n")
        for i, (isbn_similar, peso) in enumerate(similares, 1):
            libro_similar = sistema.gestor_libros.buscar_por_isbn(isbn_similar)
            if libro_similar:
                print(f"  {i}. {libro_similar.titulo} - {libro_similar.autor}")
                print(f"     Similitud: {peso}/6 puntos")
                razon = []
                if libro.autor == libro_similar.autor:
                    razon.append("mismo autor")
                if libro.categoria == libro_similar.categoria:
                    razon.append("misma categoría")
                if abs(libro.anio - libro_similar.anio) <= 10:
                    razon.append("misma época")
                print(f"     Razones: {', '.join(razon)}")
                print()
    
    sistema.pausar()

def menu_estadisticas_grafo(sistema):
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    ESTADÍSTICAS DEL GRAFO DE INTERACCIONES".center(60))
    print("="*60)
    
    stats = sistema.grafo_interacciones.obtener_estadisticas()
    
    print("\n--- MÉTRICAS GENERALES ---\n")
    print(f"  📊 Total de nodos: {stats['total_nodos']}")
    print(f"  👥 Usuarios: {stats['total_usuarios']}")
    print(f"  📚 Libros: {stats['total_libros']}")
    print(f"  🔗 Aristas (interacciones): {stats['total_aristas']}")
    print(f"  📈 Grado promedio: {stats['grado_promedio']:.2f}")
    print(f"  📉 Densidad del grafo: {stats['densidad']:.4f}")
    
    # Mostrar nodos más importantes
    centralidad = sistema.grafo_interacciones.calcular_centralidad()
    print("\n--- NODOS MÁS IMPORTANTES ---\n")
    
    # Top 5 libros más populares
    libros_populares = []
    for nodo, datos in centralidad.items():
        if sistema.grafo_interacciones.tipo_nodo.get(nodo) == 'libro':
            libros_populares.append((nodo, datos['grado'], datos['peso_total']))
    
    libros_populares.sort(key=lambda x: x[2], reverse=True)
    print("  📚 Libros más populares:")
    for i, (libro_id, grado, peso) in enumerate(libros_populares[:5], 1):
        isbn = libro_id[1:]  # Remover prefijo 'L'
        libro = sistema.gestor_libros.buscar_por_isbn(isbn)
        if libro:
            print(f"     {i}. {libro.titulo[:30]:30} - Grado: {grado}, Interacciones: {peso}")
    
    sistema.pausar()

# ==================== MENÚS ADICIONALES ====================

def menu_gestion_libros(sistema):
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    GESTIÓN DE LIBROS".center(60))
        print("="*60)
        print("\n1. Agregar nuevo libro")
        print("2. Buscar libro por ISBN")
        print("3. Buscar libro por título")
        print("4. Buscar libro por autor")
        print("5. Listar todos los libros")
        print("6. Listar libros ordenados por título")
        print("7. Volver al menú principal")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            sistema.limpiar_pantalla()
            print("\n--- AGREGAR NUEVO LIBRO ---")
            titulo = input("Título: ")
            autor = input("Autor: ")
            editorial = input("Editorial: ")
            anio = int(input("Año: "))
            categoria = input("Categoría: ")
            copias = int(input("Número de copias: "))
            
            libro = sistema.gestor_libros.agregar_libro(titulo, autor, editorial, anio, categoria, copias)
            sistema.grafo_interacciones.agregar_nodo(f"L{libro.isbn}", 'libro')
            sistema.grafo_similitud.agregar_nodo(libro.isbn)
            
            # Recalcular similitudes
            libros = sistema.gestor_libros.listar_todos()
            for libro_existente in libros:
                if libro_existente.isbn != libro.isbn:
                    similitud = sistema.grafo_similitud.calcular_similitud(libro, libro_existente)
                    if similitud > 0:
                        sistema.grafo_similitud.agregar_arista(libro.isbn, libro_existente.isbn, similitud)
            
            print(f"\n✓ Libro agregado: {libro}")
            sistema.pausar()
            
        elif opcion == "2":
            sistema.limpiar_pantalla()
            print("\n--- BUSCAR LIBRO POR ISBN ---")
            isbn = input("ISBN: ")
            libro = sistema.gestor_libros.buscar_por_isbn(isbn)
            if libro:
                print(f"\n✓ Libro encontrado: {libro}")
            else:
                print("\n✗ Libro no encontrado")
            sistema.pausar()
            
        elif opcion == "3":
            sistema.limpiar_pantalla()
            print("\n--- BUSCAR LIBRO POR TÍTULO ---")
            titulo = input("Título: ")
            libros = sistema.gestor_libros.buscar_por_titulo(titulo)
            if libros:
                print(f"\n✓ {len(libros)} libro(s) encontrado(s):")
                for i, libro in enumerate(libros, 1):
                    print(f"  {i}. {libro}")
            else:
                print("\n✗ No se encontraron libros")
            sistema.pausar()
            
        elif opcion == "4":
            sistema.limpiar_pantalla()
            print("\n--- BUSCAR LIBRO POR AUTOR ---")
            autor = input("Autor: ")
            libros = sistema.gestor_libros.buscar_por_autor(autor)
            if libros:
                print(f"\n✓ {len(libros)} libro(s) encontrado(s):")
                for i, libro in enumerate(libros, 1):
                    print(f"  {i}. {libro}")
            else:
                print("\n✗ No se encontraron libros")
            sistema.pausar()
            
        elif opcion == "5":
            sistema.limpiar_pantalla()
            print("\n--- TODOS LOS LIBROS ---")
            libros = sistema.gestor_libros.listar_todos()
            if libros:
                print(f"\nTotal: {len(libros)} libro(s)")
                for i, libro in enumerate(libros, 1):
                    print(f"\n  {i}. {libro}")
                    print(f"     Categoría: {libro.categoria}")
                    print(f"     Veces prestado: {libro.veces_prestado}")
            else:
                print("\n✗ No hay libros registrados")
            sistema.pausar()
            
        elif opcion == "6":
            sistema.limpiar_pantalla()
            print("\n--- LIBROS ORDENADOS POR TÍTULO ---")
            libros = sistema.gestor_libros.listar_ordenados_por_titulo()
            if libros:
                for i, libro in enumerate(libros, 1):
                    print(f"  {i}. {libro.titulo:40} - {libro.autor}")
            else:
                print("\n✗ No hay libros registrados")
            sistema.pausar()
            
        elif opcion == "7":
            break

def menu_principal(sistema):
    while True:
        sistema.limpiar_pantalla()
        mostrar_menu_principal()
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            menu_gestion_libros(sistema)
        elif opcion == "2":
            # Similar menú para gestión de usuarios
            pass
        elif opcion == "3":
            # Menú para préstamos y devoluciones
            pass
        elif opcion == "4":
            menu_recomendaciones(sistema)
        elif opcion == "5":
            menu_similitud(sistema)
        elif opcion == "6":
            menu_estadisticas_grafo(sistema)
        elif opcion == "7":
            sistema.limpiar_pantalla()
            print("\n--- HISTORIAL DE OPERACIONES ---")
            historial = sistema.historial.listar()
            if historial:
                for operacion in historial:
                    print(f"  {operacion}")
            else:
                print("  No hay operaciones registradas")
            sistema.pausar()
        elif opcion == "8":
            print("\n¡Gracias por usar el Sistema de Gestión de Biblioteca!")
            break

# ==================== EJECUCIÓN PRINCIPAL ====================

if __name__ == "__main__":
    sistema = SistemaBiblioteca()
    menu_principal(sistema)
