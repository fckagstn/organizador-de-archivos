# Organizador Automático de Archivos

Script de automatización desarrollado en Python que organiza archivos según su extensión, moviéndolos automáticamente a carpetas específicas y registrando cada operación realizada en una bitácora.

## ¿Qué hace este proyecto?

Con el tiempo es común que una carpeta de descargas o de trabajo termine mezclando documentos, imágenes y otros tipos de archivos. Organizar todo manualmente es una tarea repetitiva y propensa a errores.

Este proyecto automatiza ese proceso clasificando los archivos según su extensión y moviéndolos a carpetas específicas. Además, registra cada operación realizada para que el usuario pueda conocer exactamente qué cambios hizo el programa.

Actualmente clasifica los archivos en tres categorías:

- **Documentos**
- **Imágenes**
- **Otros**

Las reglas de clasificación están separadas de la lógica principal, por lo que pueden ampliarse fácilmente para soportar nuevas categorías y extensiones.

---

## ¿Cómo usarlo?

Actualmente el proyecto funciona como un **script configurable**.

Antes de ejecutarlo, modifica la variable `carpeta_a_organizar` para indicar la carpeta que deseas organizar.

```python
carpeta_a_organizar = Path("C:/ruta/de/tu/carpeta")
```

El programa también recibe un parámetro llamado `modo_simulacion`.

Para ejecutar únicamente una simulación:

```python
organizar_archivos(carpeta_a_organizar, reglas, True)
```

En este modo el programa muestra el plan de movimientos, pero **no modifica ningún archivo**.

Cuando hayas comprobado que los movimientos son correctos, puedes ejecutar la organización real:

```python
organizar_archivos(carpeta_a_organizar, reglas, False)
```

### Recomendación

Antes de utilizar el programa sobre archivos importantes, pruébalo primero con una **carpeta desechable o de pruebas**.

Aunque el programa evita sobrescribir archivos existentes, siempre es una buena práctica validar el comportamiento mediante el modo simulación antes de realizar cambios reales.

---

## Decisiones de ingeniería

Este proyecto busca priorizar la seguridad y la mantenibilidad sobre la simplicidad del algoritmo.

### Modo simulación (Dry Run)

Antes de mover archivos, el programa puede ejecutarse en un modo de simulación que únicamente muestra qué movimientos realizaría.

Esta característica permite verificar el resultado esperado sin modificar el sistema de archivos, reduciendo el riesgo de mover archivos por error.

### Manejo de colisiones

Si ya existe un archivo con el mismo nombre en la carpeta de destino, el programa **no lo sobrescribe**.

En su lugar informa la situación al usuario, deja el archivo donde estaba y registra el evento en la bitácora.

Esto evita la pérdida accidental de información.

### Bitácora de eventos

Cada ejecución registra las acciones importantes en `registro.txt`.

Actualmente se registran eventos como:

- Creación de carpetas.
- Movimiento de archivos.
- Colisiones entre archivos.

Cada entrada incluye fecha y hora para facilitar el seguimiento de las operaciones realizadas.

### Reglas configurables

Las categorías no forman parte del algoritmo principal.

El programa utiliza un diccionario de reglas como este:

```python
reglas = {
    "Documentos": [".pdf", ".docx", ".txt"],
    "Imágenes": [".png", ".jpg", ".gif"]
}
```

Esto permite agregar nuevas categorías modificando únicamente la configuración, sin necesidad de cambiar la lógica que organiza los archivos.

---

## Tecnologías utilizadas

- **Python**
- **pathlib** para el manejo de rutas.
- **shutil** para mover archivos.
- **datetime** para registrar los eventos en la bitácora.

---

## Mejoras futuras

Este proyecto aún puede evolucionar en varias direcciones:

- Implementar una función de **Undo** que reconstruya el estado original utilizando la información almacenada en la bitácora.
- Organizar archivos de forma **recursiva**, incluyendo subcarpetas.
- Incorporar una verdadera **interfaz de línea de comandos (CLI)** mediante `argparse`, permitiendo ejecutar el programa de esta forma:

```bash
python main.py "C:/Downloads" --simulacion
```

- Permitir cargar las reglas de clasificación desde un archivo JSON o YAML.
- Resolver automáticamente colisiones renombrando archivos cuando sea necesario.
- Agregar una interfaz gráfica para usuarios no técnicos.