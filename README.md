# ⚙️ Settings Manager (Python)

Un gestor simple de configuraciones desarrollado en Python que permite **agregar, actualizar, eliminar y visualizar ajustes** usando diccionarios.

Este proyecto es ideal para practicar conceptos fundamentales como:

* Manipulación de diccionarios
* Funciones en Python
* Validación de datos
* Formateo de strings

---

## 🚀 Funcionalidades

El sistema implementa operaciones tipo CRUD:

* ➕ **Add Setting**: Agrega una nueva configuración
* ✏️ **Update Setting**: Actualiza una configuración existente
* ❌ **Delete Setting**: Elimina una configuración
* 👀 **View Settings**: Muestra todas las configuraciones formateadas

---

## 🛠️ Funciones

### 1. `add_setting(settings, new_setting)`

Agrega una nueva configuración.

* Convierte clave y valor a minúsculas
* Evita duplicados

**Ejemplo:**

```python
add_setting({'theme': 'light'}, ('volume', 'high'))
```

---

### 2. `update_setting(settings, new_setting)`

Actualiza una configuración existente.

* Verifica que la clave exista antes de actualizar

---

### 3. `delete_setting(settings, key)`

Elimina una configuración del diccionario.

* Retorna error si la clave no existe

---

### 4. `view_settings(settings)`

Muestra todas las configuraciones formateadas.

**Salida:**

```
Current User Settings:
Theme: dark
Volume: high
```

---

## 📌 Tecnologías utilizadas

* Python 3

---

## 🎯 Objetivo

Este proyecto fue desarrollado como práctica para fortalecer habilidades en Python y lógica de programación, simulando un sistema básico de gestión de configuraciones.

---

## 📄 Licencia

Este proyecto es de uso libre para fines educativos.

---

## 🙌 Autor

Desarrollado por **Jhon Cuji**
