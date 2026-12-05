# Sistema de Notas

## ¿Para qué sirve?

Este programa permite escribir notas de clase, consultarlas y guardarlas.


## ¿Cómo funciona el menú?

1. **Crear nueva nota:** escribe un título y un contenido. La fecha se agrega automáticamente.
2. **Listar notas:** muestra las notas que están cargadas en el programa.
3. **Buscar por título:** escribe el título de una nota para encontrarla.
4. **Guardar en texto:** crea o actualiza `notas.txt`, que se puede leer con un editor de texto.
5. **Guardar en binario:** crea o actualiza `notas.bin`, que utiliza un formato más compacto.
6. **Cargar texto:** recupera las notas guardadas en `notas.txt`.
7. **Cargar binario:** recupera las notas guardadas en `notas.bin`.
8. **Comparar tamaños:** muestra cuántos bytes ocupa cada archivo. Primero debes guardar en ambos formatos.
9. **Salir:** termina el programa.


## Validaciones y mensajes

- El menú solo acepta las opciones del **1 al 9**.
- El título, el contenido y el título de búsqueda **no pueden estar vacíos ni contener solo espacios**. Si ocurre, se vuelve a pedir el dato.
- Se eliminan espacios sobrantes al inicio y al final de los datos ingresados.
- Si intentas cargar un archivo que no existe o está dañado, aparece un mensaje de error.

## Importante

**Guarda antes de salir** usando la opción 4 o 5, porque las notas nuevas no se guardan automáticamente.

Al cargar notas desde un archivo, **se reemplaza la lista que está en memoria**. Guardar nuevamente en el mismo formato también reemplaza el contenido anterior de ese archivo.

Los archivos `notas.txt` y `notas.bin` aparecen en la carpeta desde la que se ejecuta el programa.

## Organización del código

- `Nota`: representa una nota con título, contenido y fecha.
- `GestorNotas`: crea, busca, lista, guarda y carga notas.
- `menu()`: permite elegir las nueve funciones del sistema.
- `pedir_texto_obligatorio()`: valida que los campos no queden vacíos.
