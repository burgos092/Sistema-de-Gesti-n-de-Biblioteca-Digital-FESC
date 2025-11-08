"""
Sistema de Gestión de Biblioteca Digital FESC
Taller Práctico Integrador - Programación Orientada a Objetos

Autor: Santiago Burgos
Fecha: 7 de noviembre de 2025
Descripción: Sistema completo de gestión de biblioteca que implementa
             conceptos de POO: clases, objetos, encapsulamiento, 
             validación y métodos especiales.
"""

import json
import re
from datetime import datetime, timedelta


class Libro:
    """
    Clase que representa un libro en la biblioteca digital.
    
    Atributos:
        __isbn (str): Código ISBN con formato XXX-X-XXXXX-XXX-X
        __titulo (str): Título del libro
        __autor (str): Autor del libro
        __año_publicacion (int): Año de publicación (1900-2025)
        __categoria (str): Categoría del libro
        __disponible (bool): Estado de disponibilidad
        __fecha_prestamo (datetime): Fecha del último préstamo
    """
    
    # Categorías permitidas (constante de clase)
    CATEGORIAS_PERMITIDAS = ["Ficción", "Técnico", "Ciencia", "Historia", "Arte"]
    
    def __init__(self, isbn, titulo, autor, año_publicacion, categoria):
        """
        Inicializa un nuevo libro con validaciones.
        
        Args:
            isbn (str): Código ISBN del libro
            titulo (str): Título del libro
            autor (str): Autor del libro
            año_publicacion (int): Año de publicación
            categoria (str): Categoría del libro
            
        Raises:
            ValueError: Si alguna validación falla
        """
        self.__isbn = None
        self.__titulo = None
        self.__autor = None
        self.__año_publicacion = None
        self.__categoria = None
        self.__disponible = True
        self.__fecha_prestamo = None
        
        # Usar setters para validación
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.año_publicacion = año_publicacion
        self.categoria = categoria
    
    # ========== PROPERTIES Y SETTERS ==========
    
    @property
    def isbn(self):
        """Obtiene el ISBN del libro."""
        return self.__isbn
    
    @isbn.setter
    def isbn(self, valor):
        """
        Establece el ISBN validando el formato XXX-X-XXXXX-XXX-X.
        
        Args:
            valor (str): ISBN a validar
            
        Raises:
            ValueError: Si el formato no es válido
        """
        patron = r'^\d{3}-\d-\d{5}-\d{3}-\d$'
        if not re.match(patron, valor):
            raise ValueError(f"ISBN inválido. Formato esperado: XXX-X-XXXXX-XXX-X")
        self.__isbn = valor
    
    @property
    def titulo(self):
        """Obtiene el título del libro."""
        return self.__titulo
    
    @titulo.setter
    def titulo(self, valor):
        """Establece el título del libro."""
        if not valor or not valor.strip():
            raise ValueError("El título no puede estar vacío")
        self.__titulo = valor.strip()
    
    @property
    def autor(self):
        """Obtiene el autor del libro."""
        return self.__autor
    
    @autor.setter
    def autor(self, valor):
        """Establece el autor del libro."""
        if not valor or not valor.strip():
            raise ValueError("El autor no puede estar vacío")
        self.__autor = valor.strip()
    
    @property
    def año_publicacion(self):
        """Obtiene el año de publicación."""
        return self.__año_publicacion
    
    @año_publicacion.setter
    def año_publicacion(self, valor):
        """
        Establece el año de publicación validando el rango 1900-2025.
        
        Args:
            valor (int): Año de publicación
            
        Raises:
            ValueError: Si el año está fuera del rango
        """
        año = int(valor)
        if año < 1900 or año > 2025:
            raise ValueError(f"Año de publicación debe estar entre 1900 y 2025")
        self.__año_publicacion = año
    
    @property
    def categoria(self):
        """Obtiene la categoría del libro."""
        return self.__categoria
    
    @categoria.setter
    def categoria(self, valor):
        """
        Establece la categoría validando contra la lista permitida.
        
        Args:
            valor (str): Categoría del libro
            
        Raises:
            ValueError: Si la categoría no está permitida
        """
        if valor not in self.CATEGORIAS_PERMITIDAS:
            raise ValueError(f"Categoría inválida. Permitidas: {', '.join(self.CATEGORIAS_PERMITIDAS)}")
        self.__categoria = valor
    
    @property
    def disponible(self):
        """Obtiene el estado de disponibilidad."""
        return self.__disponible
    
    @property
    def fecha_prestamo(self):
        """Obtiene la fecha del último préstamo."""
        return self.__fecha_prestamo
    
    # ========== MÉTODOS DE NEGOCIO ==========
    
    def prestar(self):
        """
        Marca el libro como prestado.
        
        Returns:
            bool: True si se prestó exitosamente, False si no está disponible
        """
        if not self.__disponible:
            return False
        
        self.__disponible = False
        self.__fecha_prestamo = datetime.now()
        return True
    
    def devolver(self):
        """
        Marca el libro como devuelto.
        
        Returns:
            bool: True si se devolvió exitosamente
        """
        self.__disponible = True
        self.__fecha_prestamo = None
        return True
    
    def dias_prestado(self):
        """
        Calcula los días que lleva prestado el libro.
        
        Returns:
            int: Número de días prestados, 0 si está disponible
        """
        if self.__disponible or self.__fecha_prestamo is None:
            return 0
        
        diferencia = datetime.now() - self.__fecha_prestamo
        return diferencia.days
    
    def __str__(self):
        """Representación en string del libro."""
        estado = "Disponible" if self.__disponible else "Prestado"
        return f"{self.__titulo} - {self.__autor} ({self.__año_publicacion}) [{estado}]"
    
    def __repr__(self):
        """Representación técnica del libro."""
        return f"Libro(isbn='{self.__isbn}', titulo='{self.__titulo}')"


class Usuario:
    """
    Clase que representa un usuario de la biblioteca.
    
    Atributos:
        __id_usuario (int): ID único autogenerado
        __nombre (str): Nombre completo del usuario
        __email (str): Correo electrónico validado
        __fecha_registro (datetime): Fecha de registro en el sistema
        __libros_prestados (list): Lista de ISBNs de libros prestados
    """
    
    # Contador de clase para IDs autogenerados
    _contador_id = 1000
    
    # Límite máximo de libros por usuario
    LIMITE_PRESTAMOS = 3
    
    def __init__(self, nombre, email):
        """
        Inicializa un nuevo usuario con ID autogenerado.
        
        Args:
            nombre (str): Nombre completo del usuario
            email (str): Correo electrónico del usuario
            
        Raises:
            ValueError: Si las validaciones fallan
        """
        self.__id_usuario = Usuario._contador_id
        Usuario._contador_id += 1
        
        self.__nombre = None
        self.__email = None
        self.__fecha_registro = datetime.now()
        self.__libros_prestados = []
        
        # Usar setters para validación
        self.nombre = nombre
        self.email = email
    
    # ========== PROPERTIES Y SETTERS ==========
    
    @property
    def id_usuario(self):
        """Obtiene el ID del usuario (solo lectura)."""
        return self.__id_usuario
    
    @property
    def nombre(self):
        """Obtiene el nombre del usuario."""
        return self.__nombre
    
    @nombre.setter
    def nombre(self, valor):
        """Establece el nombre del usuario."""
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.__nombre = valor.strip()
    
    @property
    def email(self):
        """Obtiene el email del usuario."""
        return self.__email
    
    @email.setter
    def email(self, valor):
        """
        Establece el email validando el formato.
        
        Args:
            valor (str): Email a validar
            
        Raises:
            ValueError: Si el formato del email es inválido
        """
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron, valor):
            raise ValueError(f"Email inválido: {valor}")
        self.__email = valor.strip().lower()
    
    @property
    def fecha_registro(self):
        """Obtiene la fecha de registro (solo lectura)."""
        return self.__fecha_registro
    
    @property
    def libros_prestados(self):
        """Obtiene la lista de libros prestados (copia)."""
        return self.__libros_prestados.copy()
    
    @property
    def cantidad_prestamos(self):
        """Obtiene la cantidad actual de préstamos."""
        return len(self.__libros_prestados)
    
    # ========== MÉTODOS DE NEGOCIO ==========
    
    def puede_prestar(self):
        """
        Verifica si el usuario puede tomar más libros prestados.
        
        Returns:
            bool: True si puede prestar más libros
        """
        return len(self.__libros_prestados) < self.LIMITE_PRESTAMOS
    
    def agregar_prestamo(self, isbn):
        """
        Agrega un préstamo al usuario.
        
        Args:
            isbn (str): ISBN del libro prestado
            
        Returns:
            bool: True si se agregó exitosamente
            
        Raises:
            ValueError: Si se alcanzó el límite de préstamos
        """
        if not self.puede_prestar():
            raise ValueError(f"Usuario ha alcanzado el límite de {self.LIMITE_PRESTAMOS} préstamos")
        
        if isbn not in self.__libros_prestados:
            self.__libros_prestados.append(isbn)
            return True
        return False
    
    def quitar_prestamo(self, isbn):
        """
        Quita un préstamo del usuario.
        
        Args:
            isbn (str): ISBN del libro a devolver
            
        Returns:
            bool: True si se quitó exitosamente
        """
        if isbn in self.__libros_prestados:
            self.__libros_prestados.remove(isbn)
            return True
        return False
    
    def __str__(self):
        """Representación en string del usuario."""
        return f"Usuario {self.__id_usuario}: {self.__nombre} ({self.__email}) - {len(self.__libros_prestados)} préstamos"
    
    def __repr__(self):
        """Representación técnica del usuario."""
        return f"Usuario(id={self.__id_usuario}, nombre='{self.__nombre}')"


class Prestamo:
    """
    Clase que representa un préstamo de libro.
    
    Atributos:
        __id_prestamo (int): ID único del préstamo
        __isbn_libro (str): ISBN del libro prestado
        __id_usuario (int): ID del usuario que prestó
        __fecha_prestamo (datetime): Fecha de inicio del préstamo
        __fecha_devolucion (datetime): Fecha de devolución real
        __estado (str): Estado del préstamo (Activo, Devuelto, Vencido)
    """
    
    # Contador para IDs de préstamo
    _contador_id = 1
    
    # Constantes de negocio
    PERIODO_DIAS = 14
    MULTA_POR_DIA = 500
    ESTADOS_VALIDOS = ["Activo", "Devuelto", "Vencido"]
    
    def __init__(self, isbn_libro, id_usuario):
        """
        Inicializa un nuevo préstamo.
        
        Args:
            isbn_libro (str): ISBN del libro prestado
            id_usuario (int): ID del usuario
        """
        self.__id_prestamo = Prestamo._contador_id
        Prestamo._contador_id += 1
        
        self.__isbn_libro = isbn_libro
        self.__id_usuario = id_usuario
        self.__fecha_prestamo = datetime.now()
        self.__fecha_devolucion = None
        self.__estado = "Activo"
    
    # ========== PROPERTIES ==========
    
    @property
    def id_prestamo(self):
        """Obtiene el ID del préstamo."""
        return self.__id_prestamo
    
    @property
    def isbn_libro(self):
        """Obtiene el ISBN del libro prestado."""
        return self.__isbn_libro
    
    @property
    def id_usuario(self):
        """Obtiene el ID del usuario."""
        return self.__id_usuario
    
    @property
    def fecha_prestamo(self):
        """Obtiene la fecha de préstamo."""
        return self.__fecha_prestamo
    
    @property
    def fecha_devolucion(self):
        """Obtiene la fecha de devolución."""
        return self.__fecha_devolucion
    
    @property
    def estado(self):
        """Obtiene el estado actual del préstamo."""
        return self.__estado
    
    @property
    def fecha_limite(self):
        """Calcula la fecha límite de devolución."""
        return self.__fecha_prestamo + timedelta(days=self.PERIODO_DIAS)
    
    # ========== MÉTODOS DE NEGOCIO ==========
    
    def esta_vencido(self):
        """
        Verifica si el préstamo está vencido.
        
        Returns:
            bool: True si está vencido
        """
        if self.__estado == "Devuelto":
            return False
        
        return datetime.now() > self.fecha_limite
    
    def dias_retraso(self):
        """
        Calcula los días de retraso.
        
        Returns:
            int: Días de retraso (0 si no hay retraso)
        """
        if self.__estado == "Devuelto":
            # Calcular retraso al momento de devolución
            if self.__fecha_devolucion > self.fecha_limite:
                return (self.__fecha_devolucion - self.fecha_limite).days
            return 0
        
        # Préstamo activo
        if datetime.now() > self.fecha_limite:
            return (datetime.now() - self.fecha_limite).days
        return 0
    
    def calcular_multa(self):
        """
        Calcula la multa por retraso.
        
        Returns:
            int: Monto de la multa en pesos
        """
        dias = self.dias_retraso()
        return dias * self.MULTA_POR_DIA
    
    def devolver_libro(self):
        """
        Registra la devolución del libro.
        
        Returns:
            dict: Información de la devolución (multa, días de retraso)
        """
        if self.__estado == "Devuelto":
            return {"exito": False, "mensaje": "El libro ya fue devuelto"}
        
        self.__fecha_devolucion = datetime.now()
        dias_retraso = self.dias_retraso()
        multa = self.calcular_multa()
        
        self.__estado = "Devuelto"
        
        return {
            "exito": True,
            "dias_retraso": dias_retraso,
            "multa": multa,
            "fecha_devolucion": self.__fecha_devolucion
        }
    
    def actualizar_estado(self):
        """Actualiza el estado del préstamo según las fechas."""
        if self.__estado != "Devuelto" and self.esta_vencido():
            self.__estado = "Vencido"
    
    def __str__(self):
        """Representación en string del préstamo."""
        multa = self.calcular_multa()
        multa_str = f" - Multa: ${multa:,}" if multa > 0 else ""
        return f"Préstamo #{self.__id_prestamo}: Libro {self.__isbn_libro} - Usuario {self.__id_usuario} [{self.__estado}]{multa_str}"
    
    def __repr__(self):
        """Representación técnica del préstamo."""
        return f"Prestamo(id={self.__id_prestamo}, isbn='{self.__isbn_libro}', estado='{self.__estado}')"


class Biblioteca:
    """
    Clase principal que gestiona toda la biblioteca digital.
    
    Atributos:
        __libros (dict): Diccionario de libros {ISBN: Libro}
        __usuarios (dict): Diccionario de usuarios {ID: Usuario}
        __prestamos (list): Lista de todos los préstamos
        __nombre (str): Nombre de la biblioteca
    """
    
    def __init__(self, nombre="Biblioteca Digital FESC"):
        """
        Inicializa la biblioteca.
        
        Args:
            nombre (str): Nombre de la biblioteca
        """
        self.__libros = {}
        self.__usuarios = {}
        self.__prestamos = []
        self.__nombre = nombre
    
    # ========== PROPERTIES ==========
    
    @property
    def nombre(self):
        """Obtiene el nombre de la biblioteca."""
        return self.__nombre
    
    @property
    def total_libros(self):
        """Obtiene el total de libros en la biblioteca."""
        return len(self.__libros)
    
    @property
    def total_usuarios(self):
        """Obtiene el total de usuarios registrados."""
        return len(self.__usuarios)
    
    @property
    def total_prestamos(self):
        """Obtiene el total de préstamos realizados."""
        return len(self.__prestamos)
    
    # ========== GESTIÓN DE LIBROS ==========
    
    def agregar_libro(self, libro):
        """
        Agrega un libro a la biblioteca.
        
        Args:
            libro (Libro): Objeto libro a agregar
            
        Returns:
            bool: True si se agregó exitosamente
            
        Raises:
            ValueError: Si el ISBN ya existe
        """
        if not isinstance(libro, Libro):
            raise ValueError("Debe ser un objeto de tipo Libro")
        
        if libro.isbn in self.__libros:
            raise ValueError(f"Ya existe un libro con ISBN {libro.isbn}")
        
        self.__libros[libro.isbn] = libro
        return True
    
    def buscar_libro(self, criterio, valor):
        """
        Busca libros por diferentes criterios.
        
        Args:
            criterio (str): 'isbn', 'titulo', 'autor', 'categoria'
            valor (str): Valor a buscar
            
        Returns:
            list: Lista de libros que coinciden
        """
        resultados = []
        valor_lower = valor.lower()
        
        for libro in self.__libros.values():
            if criterio == "isbn" and libro.isbn == valor:
                resultados.append(libro)
            elif criterio == "titulo" and valor_lower in libro.titulo.lower():
                resultados.append(libro)
            elif criterio == "autor" and valor_lower in libro.autor.lower():
                resultados.append(libro)
            elif criterio == "categoria" and libro.categoria == valor:
                resultados.append(libro)
        
        return resultados
    
    def obtener_libro(self, isbn):
        """
        Obtiene un libro por ISBN.
        
        Args:
            isbn (str): ISBN del libro
            
        Returns:
            Libro: Objeto libro o None si no existe
        """
        return self.__libros.get(isbn)
    
    # ========== GESTIÓN DE USUARIOS ==========
    
    def registrar_usuario(self, usuario):
        """
        Registra un nuevo usuario en la biblioteca.
        
        Args:
            usuario (Usuario): Objeto usuario a registrar
            
        Returns:
            bool: True si se registró exitosamente
            
        Raises:
            ValueError: Si el usuario ya existe
        """
        if not isinstance(usuario, Usuario):
            raise ValueError("Debe ser un objeto de tipo Usuario")
        
        if usuario.id_usuario in self.__usuarios:
            raise ValueError(f"Ya existe un usuario con ID {usuario.id_usuario}")
        
        self.__usuarios[usuario.id_usuario] = usuario
        return True
    
    def obtener_usuario(self, id_usuario):
        """
        Obtiene un usuario por ID.
        
        Args:
            id_usuario (int): ID del usuario
            
        Returns:
            Usuario: Objeto usuario o None si no existe
        """
        return self.__usuarios.get(id_usuario)
    
    def buscar_usuario_por_email(self, email):
        """
        Busca un usuario por email.
        
        Args:
            email (str): Email del usuario
            
        Returns:
            Usuario: Usuario encontrado o None
        """
        email_lower = email.lower()
        for usuario in self.__usuarios.values():
            if usuario.email == email_lower:
                return usuario
        return None
    
    # ========== GESTIÓN DE PRÉSTAMOS ==========
    
    def realizar_prestamo(self, isbn, id_usuario):
        """
        Realiza un préstamo de libro a un usuario.
        
        Args:
            isbn (str): ISBN del libro
            id_usuario (int): ID del usuario
            
        Returns:
            dict: Resultado de la operación
        """
        # Validar libro
        libro = self.obtener_libro(isbn)
        if not libro:
            return {"exito": False, "mensaje": f"Libro con ISBN {isbn} no encontrado"}
        
        if not libro.disponible:
            return {"exito": False, "mensaje": "El libro no está disponible"}
        
        # Validar usuario
        usuario = self.obtener_usuario(id_usuario)
        if not usuario:
            return {"exito": False, "mensaje": f"Usuario con ID {id_usuario} no encontrado"}
        
        if not usuario.puede_prestar():
            return {"exito": False, "mensaje": f"Usuario ha alcanzado el límite de {Usuario.LIMITE_PRESTAMOS} préstamos"}
        
        # Realizar préstamo
        try:
            libro.prestar()
            usuario.agregar_prestamo(isbn)
            prestamo = Prestamo(isbn, id_usuario)
            self.__prestamos.append(prestamo)
            
            return {
                "exito": True,
                "mensaje": "Préstamo realizado exitosamente",
                "prestamo": prestamo,
                "fecha_limite": prestamo.fecha_limite
            }
        except Exception as e:
            return {"exito": False, "mensaje": f"Error al realizar préstamo: {str(e)}"}
    
    def devolver_prestamo(self, isbn, id_usuario):
        """
        Registra la devolución de un libro.
        
        Args:
            isbn (str): ISBN del libro
            id_usuario (int): ID del usuario
            
        Returns:
            dict: Resultado de la operación con multa si aplica
        """
        # Buscar préstamo activo
        prestamo_activo = None
        for prestamo in self.__prestamos:
            if (prestamo.isbn_libro == isbn and 
                prestamo.id_usuario == id_usuario and 
                prestamo.estado != "Devuelto"):
                prestamo_activo = prestamo
                break
        
        if not prestamo_activo:
            return {"exito": False, "mensaje": "No se encontró préstamo activo"}
        
        # Procesar devolución
        libro = self.obtener_libro(isbn)
        usuario = self.obtener_usuario(id_usuario)
        
        if libro and usuario:
            libro.devolver()
            usuario.quitar_prestamo(isbn)
            resultado_devolucion = prestamo_activo.devolver_libro()
            
            return {
                "exito": True,
                "mensaje": "Libro devuelto exitosamente",
                "multa": resultado_devolucion["multa"],
                "dias_retraso": resultado_devolucion["dias_retraso"]
            }
        
        return {"exito": False, "mensaje": "Error al procesar devolución"}
    
    def obtener_prestamos_activos(self):
        """
        Obtiene todos los préstamos activos.
        
        Returns:
            list: Lista de préstamos activos
        """
        return [p for p in self.__prestamos if p.estado == "Activo" or p.estado == "Vencido"]
    
    def obtener_prestamos_usuario(self, id_usuario):
        """
        Obtiene todos los préstamos de un usuario.
        
        Args:
            id_usuario (int): ID del usuario
            
        Returns:
            list: Lista de préstamos del usuario
        """
        return [p for p in self.__prestamos if p.id_usuario == id_usuario]
    
    # ========== ESTADÍSTICAS Y REPORTES ==========
    
    def generar_estadisticas(self):
        """
        Genera estadísticas completas de la biblioteca.
        
        Returns:
            dict: Diccionario con todas las estadísticas
        """
        # Actualizar estados de préstamos
        for prestamo in self.__prestamos:
            prestamo.actualizar_estado()
        
        libros_prestados = sum(1 for libro in self.__libros.values() if not libro.disponible)
        libros_disponibles = self.total_libros - libros_prestados
        
        # Multas pendientes
        multas_totales = sum(p.calcular_multa() for p in self.__prestamos if p.estado != "Devuelto")
        
        # Categoría más popular
        prestamos_por_categoria = {}
        for prestamo in self.__prestamos:
            libro = self.obtener_libro(prestamo.isbn_libro)
            if libro:
                cat = libro.categoria
                prestamos_por_categoria[cat] = prestamos_por_categoria.get(cat, 0) + 1
        
        categoria_popular = max(prestamos_por_categoria.items(), key=lambda x: x[1]) if prestamos_por_categoria else ("N/A", 0)
        
        # Usuario más activo
        prestamos_por_usuario = {}
        for prestamo in self.__prestamos:
            uid = prestamo.id_usuario
            prestamos_por_usuario[uid] = prestamos_por_usuario.get(uid, 0) + 1
        
        if prestamos_por_usuario:
            usuario_activo_id = max(prestamos_por_usuario.items(), key=lambda x: x[1])[0]
            usuario_activo = self.obtener_usuario(usuario_activo_id)
            usuario_activo_nombre = usuario_activo.nombre if usuario_activo else "Desconocido"
            usuario_activo_prestamos = prestamos_por_usuario[usuario_activo_id]
        else:
            usuario_activo_nombre = "N/A"
            usuario_activo_prestamos = 0
        
        return {
            "total_libros": self.total_libros,
            "libros_prestados": libros_prestados,
            "libros_disponibles": libros_disponibles,
            "usuarios_activos": self.total_usuarios,
            "total_prestamos": self.total_prestamos,
            "prestamos_activos": len(self.obtener_prestamos_activos()),
            "multas_pendientes": multas_totales,
            "categoria_popular": categoria_popular[0],
            "categoria_popular_count": categoria_popular[1],
            "usuario_activo": usuario_activo_nombre,
            "usuario_activo_prestamos": usuario_activo_prestamos
        }
    
    def exportar_reporte(self, nombre_archivo=None):
        """
        Exporta un reporte completo a archivo de texto.
        
        Args:
            nombre_archivo (str): Nombre del archivo (opcional)
            
        Returns:
            str: Nombre del archivo generado
        """
        if not nombre_archivo:
            fecha_actual = datetime.now().strftime("%Y%m%d")
            nombre_archivo = f"reporte_biblioteca_{fecha_actual}.txt"
        
        stats = self.generar_estadisticas()
        
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            archivo.write("=" * 60 + "\n")
            archivo.write(f"REPORTE DE {self.__nombre.upper()}\n")
            archivo.write(f"Fecha de generación: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            archivo.write("=" * 60 + "\n\n")
            
            archivo.write("=== ESTADÍSTICAS GENERALES ===\n")
            archivo.write(f"Total de libros: {stats['total_libros']}\n")
            archivo.write(f"Libros prestados: {stats['libros_prestados']}\n")
            archivo.write(f"Libros disponibles: {stats['libros_disponibles']}\n")
            archivo.write(f"Usuarios activos: {stats['usuarios_activos']}\n")
            archivo.write(f"Total préstamos realizados: {stats['total_prestamos']}\n")
            archivo.write(f"Préstamos activos: {stats['prestamos_activos']}\n")
            archivo.write(f"Multas pendientes: ${stats['multas_pendientes']:,}\n")
            archivo.write(f"Categoría más popular: {stats['categoria_popular']} ({stats['categoria_popular_count']} préstamos)\n")
            archivo.write(f"Usuario más activo: {stats['usuario_activo']} ({stats['usuario_activo_prestamos']} préstamos)\n\n")
            
            archivo.write("=== PRÉSTAMOS ACTIVOS ===\n")
            prestamos_activos = self.obtener_prestamos_activos()
            if prestamos_activos:
                for prestamo in prestamos_activos:
                    libro = self.obtener_libro(prestamo.isbn_libro)
                    usuario = self.obtener_usuario(prestamo.id_usuario)
                    archivo.write(f"\nPréstamo #{prestamo.id_prestamo}:\n")
                    archivo.write(f"  Libro: {libro.titulo if libro else 'Desconocido'}\n")
                    archivo.write(f"  Usuario: {usuario.nombre if usuario else 'Desconocido'}\n")
                    archivo.write(f"  Estado: {prestamo.estado}\n")
                    archivo.write(f"  Fecha préstamo: {prestamo.fecha_prestamo.strftime('%d/%m/%Y')}\n")
                    archivo.write(f"  Fecha límite: {prestamo.fecha_limite.strftime('%d/%m/%Y')}\n")
                    if prestamo.calcular_multa() > 0:
                        archivo.write(f"  Multa: ${prestamo.calcular_multa():,}\n")
            else:
                archivo.write("No hay préstamos activos\n")
            
            archivo.write("\n" + "=" * 60 + "\n")
            archivo.write("Fin del reporte\n")
            archivo.write("=" * 60 + "\n")
        
        return nombre_archivo
    
    # ========== CARGA DE DATOS ==========
    
    def cargar_desde_json(self, archivo_json):
        """
        Carga datos iniciales desde un archivo JSON.
        
        Args:
            archivo_json (str): Ruta al archivo JSON
            
        Returns:
            dict: Resumen de datos cargados
        """
        try:
            with open(archivo_json, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
            
            libros_cargados = 0
            usuarios_cargados = 0
            
            # Cargar libros
            if 'libros' in datos:
                for libro_data in datos['libros']:
                    try:
                        libro = Libro(
                            isbn=libro_data['isbn'],
                            titulo=libro_data['titulo'],
                            autor=libro_data['autor'],
                            año_publicacion=libro_data['año_publicacion'],
                            categoria=libro_data['categoria']
                        )
                        self.agregar_libro(libro)
                        libros_cargados += 1
                    except Exception as e:
                        print(f"Error al cargar libro {libro_data.get('isbn', 'desconocido')}: {e}")
            
            # Cargar usuarios
            if 'usuarios' in datos:
                for usuario_data in datos['usuarios']:
                    try:
                        usuario = Usuario(
                            nombre=usuario_data['nombre'],
                            email=usuario_data['email']
                        )
                        self.registrar_usuario(usuario)
                        usuarios_cargados += 1
                    except Exception as e:
                        print(f"Error al cargar usuario {usuario_data.get('nombre', 'desconocido')}: {e}")
            
            return {
                "exito": True,
                "libros_cargados": libros_cargados,
                "usuarios_cargados": usuarios_cargados
            }
            
        except FileNotFoundError:
            return {"exito": False, "mensaje": f"Archivo {archivo_json} no encontrado"}
        except json.JSONDecodeError:
            return {"exito": False, "mensaje": "Error al parsear el archivo JSON"}
        except Exception as e:
            return {"exito": False, "mensaje": f"Error inesperado: {str(e)}"}
    
    def __str__(self):
        """Representación en string de la biblioteca."""
        return f"{self.__nombre} - {self.total_libros} libros, {self.total_usuarios} usuarios"
    
    def __repr__(self):
        """Representación técnica de la biblioteca."""
        return f"Biblioteca(nombre='{self.__nombre}', libros={self.total_libros}, usuarios={self.total_usuarios})"


# ========== SCRIPT DE DEMOSTRACIÓN ==========

if __name__ == "__main__":
    print("=" * 70)
    print("SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL FESC")
    print("Taller Práctico Integrador - POO")
    print("=" * 70)
    print()
    
    # Crear instancia de la biblioteca
    biblioteca = Biblioteca("Biblioteca Digital FESC")
    
    print("Inicializando biblioteca...")
    print()
    
    # ========== CREAR LIBROS DE PRUEBA ==========
    print("Agregando 10 libros al catálogo...")
    
    libros_prueba = [
        ("978-3-16180-489-1", "Cien años de soledad", "Gabriel García Márquez", 1967, "Ficción"),
        ("978-0-14043-951-4", "1984", "George Orwell", 1949, "Ficción"),
        ("978-8-43760-494-7", "Don Quijote de la Mancha", "Miguel de Cervantes", 1900, "Ficción"),
        ("978-0-13468-599-1", "Introducción a la Programación", "John Zelle", 2010, "Técnico"),
        ("978-0-13235-088-4", "Clean Code", "Robert C. Martin", 2008, "Técnico"),
        ("978-1-49192-706-9", "Python Crash Course", "Eric Matthes", 2019, "Técnico"),
        ("978-0-38549-081-8", "Breve historia del tiempo", "Stephen Hawking", 1988, "Ciencia"),
        ("978-8-49908-126-7", "Sapiens", "Yuval Noah Harari", 2011, "Historia"),
        ("978-0-39333-703-0", "El arte de la guerra", "Sun Tzu", 1910, "Historia"),
        ("978-0-71487-332-4", "El código Da Vinci", "Dan Brown", 2003, "Arte")
    ]
    
    for isbn, titulo, autor, año, categoria in libros_prueba:
        try:
            libro = Libro(isbn, titulo, autor, año, categoria)
            biblioteca.agregar_libro(libro)
            print(f"  OK - {titulo}")
        except Exception as e:
            print(f"  ERROR: {e}")
    
    print(f"\nTotal de libros en catálogo: {biblioteca.total_libros}")
    print()
    
    # ========== CREAR USUARIOS DE PRUEBA ==========
    print("Registrando 5 usuarios...")
    
    usuarios_prueba = [
        ("Juan Pérez", "juan.perez@fesc.edu.co"),
        ("María González", "maria.gonzalez@fesc.edu.co"),
        ("Carlos Rodríguez", "carlos.rodriguez@fesc.edu.co"),
        ("Ana Martínez", "ana.martinez@fesc.edu.co"),
        ("Luis Hernández", "luis.hernandez@fesc.edu.co")
    ]
    
    for nombre, email in usuarios_prueba:
        try:
            usuario = Usuario(nombre, email)
            biblioteca.registrar_usuario(usuario)
            print(f"  OK - {nombre} (ID: {usuario.id_usuario})")
        except Exception as e:
            print(f"  ERROR: {e}")
    
    print(f"\nTotal de usuarios registrados: {biblioteca.total_usuarios}")
    print()
    
    # ========== REALIZAR PRÉSTAMOS ==========
    print("Realizando 7 préstamos de prueba...")
    print()
    
    prestamos_prueba = [
        ("978-3-16180-489-1", 1000, "Juan Pérez"),
        ("978-0-14043-951-4", 1000, "Juan Pérez"),
        ("978-8-43760-494-7", 1000, "Juan Pérez"),
        ("978-0-13468-599-1", 1001, "María González"),
        ("978-0-13235-088-4", 1001, "María González"),
        ("978-1-49192-706-9", 1002, "Carlos Rodríguez"),
        ("978-0-38549-081-8", 1003, "Ana Martínez")
    ]
    
    for isbn, id_usuario, nombre_usuario in prestamos_prueba:
        resultado = biblioteca.realizar_prestamo(isbn, id_usuario)
        if resultado["exito"]:
            libro = biblioteca.obtener_libro(isbn)
            fecha_limite = resultado["fecha_limite"].strftime("%d/%m/%Y")
            print(f"  OK - {nombre_usuario} prestó '{libro.titulo}'")
            print(f"    Fecha límite: {fecha_limite}")
        else:
            print(f"  ERROR - {nombre_usuario}: {resultado['mensaje']}")
    
    print()
    
    # ========== INTENTAR PRÉSTAMO EXCEDIENDO LÍMITE ==========
    print("Intentando préstamo que excede el límite...")
    resultado = biblioteca.realizar_prestamo("978-8-49908-126-7", 1000)
    print(f"  {resultado['mensaje']}")
    print()
    
    # ========== DEVOLVER UN LIBRO ==========
    print("Devolviendo un libro...")
    resultado = biblioteca.devolver_prestamo("978-3-16180-489-1", 1000)
    if resultado["exito"]:
        print(f"  OK - {resultado['mensaje']}")
        if resultado["multa"] > 0:
            print(f"    Multa: ${resultado['multa']:,} ({resultado['dias_retraso']} días de retraso)")
        else:
            print(f"    Sin multa - Devolución a tiempo")
    print()
    
    # ========== BÚSQUEDA DE LIBROS ==========
    print("Probando búsqueda de libros...")
    print("\n  Búsqueda por autor 'García':")
    resultados = biblioteca.buscar_libro("autor", "García")
    for libro in resultados:
        print(f"    - {libro}")
    
    print("\n  Búsqueda por categoría 'Técnico':")
    resultados = biblioteca.buscar_libro("categoria", "Técnico")
    for libro in resultados:
        print(f"    - {libro}")
    print()
    
    # ========== GENERAR ESTADÍSTICAS ==========
    print("=" * 70)
    print("ESTADÍSTICAS DE LA BIBLIOTECA")
    print("=" * 70)
    
    stats = biblioteca.generar_estadisticas()
    
    print(f"Total de libros: {stats['total_libros']}")
    print(f"Libros prestados: {stats['libros_prestados']}")
    print(f"Libros disponibles: {stats['libros_disponibles']}")
    print(f"Usuarios activos: {stats['usuarios_activos']}")
    print(f"Total de préstamos: {stats['total_prestamos']}")
    print(f"Préstamos activos: {stats['prestamos_activos']}")
    print(f"Multas pendientes: ${stats['multas_pendientes']:,}")
    print(f"Categoría más popular: {stats['categoria_popular']} ({stats['categoria_popular_count']} préstamos)")
    print(f"Usuario más activo: {stats['usuario_activo']} ({stats['usuario_activo_prestamos']} préstamos)")
    print()
    
    # ========== EXPORTAR REPORTE ==========
    print("Generando reporte en archivo de texto...")
    nombre_reporte = biblioteca.exportar_reporte()
    print(f"  OK - Reporte generado: {nombre_reporte}")
    print()
    
    print("=" * 70)
    print("DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")
    print("=" * 70)
