# Organizador Automático de Archivos

Aplicación de consola desarrollada en Python que organiza archivos automáticamente según su extensión, moviéndolos a carpetas específicas y registrando cada operación realizada en una bitácora.

## ¿Qué hace este proyecto?

Cuando una carpeta comienza a llenarse de documentos, imágenes y otros archivos, encontrar un archivo específico se vuelve más complicado. Este proyecto automatiza esa tarea clasificando los archivos en carpetas según su tipo, evitando tener que moverlos manualmente uno por uno.

Actualmente organiza los archivos en las categorías **Documentos**, **Imágenes** y **Otros**, aunque las reglas de clasificación pueden ampliarse fácilmente para soportar nuevos tipos de archivos.

Además de mover archivos, el programa registra todas las operaciones realizadas, permitiendo conocer exactamente qué ocurrió durante la ejecución.

## ¿Cómo usarlo?

1. Clona este repositorio.

2. Modifica la variable `zona_pruebas` para que apunte a la carpeta que deseas organizar.

```python
zona_pruebas = Path("C:/ruta/de/tu/carpeta")
```

3. Antes de realizar cambios reales, ejecuta el programa en **modo simulación**.

```python
organizar_archivos(zona_pruebas, reglas, True)
```

En este modo el programa únicamente muestra el plan de movimientos sin modificar ningún archivo.

**Se recomienda probar primero con una carpeta desechable o de pruebas**, especialmente si es la primera vez que ejecutas la aplicación. Esto permite verificar que la clasificación sea la esperada antes de mover archivos importantes.

4. Cuando estés conforme con el resultado, ejecuta la organización real.

```python
organizar_archivos(zona_pruebas, reglas, False)
```

Los archivos serán movidos automáticamente a sus carpetas correspondientes y todas las acciones quedarán registradas en `registro.txt`.

## Decisiones de ingeniería

Este proyecto incorpora varias decisiones de diseño pensadas para hacer la herramienta más segura y mantenible que un organizador básico.

### Modo simulación (Dry Run)

Antes de modificar el sistema de archivos, el programa puede ejecutarse en un modo que únicamente muestra el plan de movimientos.

Esto permite validar el comportamiento de la aplicación sin riesgo de mover archivos accidentalmente, una práctica común en herramientas que realizan operaciones potencialmente destructivas.

### Detección de colisiones

Si el archivo ya existe en la carpeta de destino, el programa **no sobrescribe el archivo existente**.

En su lugar informa la colisión al usuario y registra el evento en la bitácora. De esta forma se evita la pérdida accidental de información.

### Bitácora de eventos

Cada acción importante queda registrada en `registro.txt`, incluyendo:

- Creación de carpetas.
- Movimiento de archivos.
- Colisiones entre archivos.

Cada registro incluye fecha y hora, facilitando la auditoría de lo ocurrido durante una ejecución.

### Reglas de clasificación configurables

Las categorías no están codificadas directamente en la lógica del programa.

La clasificación se basa en un diccionario de reglas:

```python
reglas = {
    "Documentos": [".pdf", ".docx", ".txt"],
    "Imágenes": [".png", ".jpg", ".gif"]
}
```

Esto permite agregar nuevas categorías o extensiones modificando únicamente la configuración, sin necesidad de cambiar el algoritmo principal.

## Tecnologías utilizadas

- **Python**
- **pathlib** para el manejo moderno de rutas y archivos.
- **shutil** para mover archivos entre directorios.
- **datetime** para registrar los eventos con fecha y hora.

## Mejoras futuras

Aunque el proyecto ya automatiza la organización de archivos de forma segura, existen mejoras que aumentarían su utilidad:

- Implementar una función de **deshacer (Undo)** utilizando la información almacenada en la bitácora para restaurar los archivos a su ubicación original.
- Organizar archivos de manera **recursiva**, procesando también las subcarpetas.
- Permitir cargar las reglas de clasificación desde un archivo de configuración (`JSON` o `YAML`).
- Resolver automáticamente colisiones renombrando archivos cuando sea necesario.
- Incorporar una interfaz gráfica para facilitar su uso por usuarios no técnicos.