import os
import json
import struct
from datetime import datetime

ARCHIVO_TEXTO = 'notas.txt'
ARCHIVO_BINARIO = 'notas.bin'


class Nota:
    def __init__(self, titulo, contenido, fecha):
        self.titulo = titulo
        self.contenido = contenido
        self.fecha = fecha

    def __str__(self):
        return f'Título: {self.titulo}\nContenido: {self.contenido}\nFecha: {self.fecha}'

    def to_dict(self):
        return {'titulo': self.titulo, 'contenido': self.contenido, 'fecha': self.fecha}

    @classmethod
    def from_dict(cls, datos):
        if not isinstance(datos, dict) or not all(
            isinstance(datos.get(campo), str) and datos[campo].strip()
            for campo in ('titulo', 'contenido', 'fecha')
        ):
            raise ValueError('La nota contiene campos inválidos.')
        return cls(datos['titulo'], datos['contenido'], datos['fecha'])


class GestorNotas:
    def __init__(self):
        self._notas = []

    def agregar_nota(self, titulo, contenido, fecha):
        if not all(isinstance(valor, str) and valor.strip()
                   for valor in (titulo, contenido, fecha)):
            raise ValueError('El título, el contenido y la fecha son obligatorios.')
        self._notas.append(Nota(titulo.strip(), contenido.strip(), fecha.strip()))
        print('\nNota agregada correctamente.')

    def listar_notas(self):
        if not self._notas:
            print('\nNo hay notas registradas.')
            return
        for numero, nota in enumerate(self._notas, 1):
            print(f'\nNota {numero}\n{nota}\n' + '-' * 35)

    def buscar_por_titulo(self, titulo):
        titulo = titulo.strip().casefold()
        for nota in self._notas:
            if nota.titulo.casefold() == titulo:
                return nota
        return None

    def guardar_texto(self, ruta):
        try:
            with open(ruta, 'w', encoding='utf-8') as archivo:
                for nota in self._notas:
                    archivo.write(json.dumps(nota.to_dict(), ensure_ascii=False) + '\n')
            print('\nNotas guardadas en archivo de texto.')
        except OSError as error:
            print('Error al guardar:', error)

    def cargar_texto(self, ruta):
        try:
            nuevas = []
            with open(ruta, 'r', encoding='utf-8') as archivo:
                for linea in archivo:
                    if linea.strip():
                        nuevas.append(Nota.from_dict(json.loads(linea)))
            self._notas = nuevas
            print('\nNotas cargadas desde archivo de texto.')
        except FileNotFoundError:
            print('\nError: el archivo de texto no existe.')
        except (json.JSONDecodeError, KeyError, TypeError, UnicodeError, ValueError):
            print('\nError: el archivo de texto está dañado.')
        except OSError as error:
            print('Error al leer:', error)

    def guardar_binario(self, ruta):
        try:
            with open(ruta, 'wb') as archivo:
                archivo.write(struct.pack('<I', len(self._notas)))
                for nota in self._notas:
                    for dato in (nota.titulo, nota.contenido, nota.fecha):
                        datos = dato.encode('utf-8')
                        archivo.write(struct.pack('<I', len(datos)))
                        archivo.write(datos)
            print('\nNotas guardadas en archivo binario.')
        except (OSError, struct.error) as error:
            print('Error al guardar:', error)

    def cargar_binario(self, ruta):
        try:
            nuevas = []
            with open(ruta, 'rb') as archivo:
                encabezado = archivo.read(4)
                if len(encabezado) != 4:
                    raise struct.error('Encabezado incompleto')
                cantidad = struct.unpack('<I', encabezado)[0]
                for _ in range(cantidad):
                    campos = []
                    for _ in range(3):
                        longitud_bytes = archivo.read(4)
                        if len(longitud_bytes) != 4:
                            raise struct.error('Longitud incompleta')
                        longitud = struct.unpack('<I', longitud_bytes)[0]
                        datos = archivo.read(longitud)
                        if len(datos) != longitud:
                            raise struct.error('Datos incompletos')
                        campos.append(datos.decode('utf-8'))
                    nuevas.append(Nota.from_dict(dict(zip(('titulo', 'contenido', 'fecha'), campos))))
                if archivo.read(1):
                    raise struct.error('Datos adicionales inesperados')
            self._notas = nuevas
            print('\nNotas cargadas desde archivo binario.')
        except FileNotFoundError:
            print('\nError: el archivo binario no existe.')
        except (struct.error, UnicodeDecodeError, ValueError, MemoryError) as error:
            print('\nError: archivo binario corrupto.', error)
        except OSError as error:
            print('Error al leer:', error)

    def comparar_tamanos(self):
        try:
            texto = os.path.getsize(ARCHIVO_TEXTO)
            binario = os.path.getsize(ARCHIVO_BINARIO)
            print(f'\nArchivo de texto: {texto} bytes')
            print(f'Archivo binario: {binario} bytes')
            if texto > binario:
                print('El archivo de texto es más grande.')
            elif binario > texto:
                print('El archivo binario es más grande.')
            else:
                print('Ambos archivos tienen el mismo tamaño.')
            # JSON incluye etiquetas, comillas y separadores. El binario solo
            # guarda longitudes y datos, así que normalmente es más compacto.
            # El tamaño real depende de las notas guardadas en cada archivo.
        except FileNotFoundError:
            print('\nError: guarda primero las notas en ambos formatos.')
        except OSError as error:
            print('Error al comparar:', error)


def pedir_texto_obligatorio(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print('Error: este campo no puede estar vacío. Inténtalo de nuevo.')


def menu():
    gestor = GestorNotas()
    while True:
        print('\n========================================')
        print('          SISTEMA DE NOTAS')
        print('========================================')
        print('1. Crear nueva nota')
        print('2. Listar todas las notas')
        print('3. Buscar nota por título')
        print('4. Guardar en archivo de texto')
        print('5. Guardar en archivo binario')
        print('6. Cargar desde archivo de texto')
        print('7. Cargar desde archivo binario')
        print('8. Comparar tamaños de archivos')
        print('9. Salir')
        print('========================================')
        try:
            opcion = input('Seleccione una opción (1-9): ').strip()
            if opcion not in tuple(str(i) for i in range(1, 10)):
                print('\nOpción inválida. Ingresa un número del 1 al 9.')
                continue
            if opcion == '1':
                titulo = pedir_texto_obligatorio('\nIngrese el título: ')
                contenido = pedir_texto_obligatorio('Ingrese el contenido: ')
                fecha = datetime.now().strftime('%d/%m/%Y %H:%M')
                gestor.agregar_nota(titulo, contenido, fecha)
            elif opcion == '2':
                gestor.listar_notas()
            elif opcion == '3':
                titulo = pedir_texto_obligatorio('\nTítulo que desea buscar: ')
                nota = gestor.buscar_por_titulo(titulo)
                print(f'\nNota encontrada:\n{nota}' if nota else '\nNo se encontró la nota.')
            elif opcion == '4':
                gestor.guardar_texto(ARCHIVO_TEXTO)
            elif opcion == '5':
                gestor.guardar_binario(ARCHIVO_BINARIO)
            elif opcion == '6':
                gestor.cargar_texto(ARCHIVO_TEXTO)
            elif opcion == '7':
                gestor.cargar_binario(ARCHIVO_BINARIO)
            elif opcion == '8':
                gestor.comparar_tamanos()
            elif opcion == '9':
                print('\nGracias por utilizar el sistema de notas.')
                break
        except (EOFError, KeyboardInterrupt):
            print('\nPrograma interrumpido. Recuerda guardar tus notas antes de salir.')
            break


if __name__ == '__main__':
    menu()
