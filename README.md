<div align="center">

# JARVIS
**Prototipo de asistente de escritorio en Python.**

Proyecto personal de aprendizaje · Windows · **Desarrollo pausado**

</div>

## De dónde salió

Empecé este proyecto desde cero para estudiar cómo convertir una instrucción escrita o hablada en una acción en el escritorio. Lo dejé como prototipo; no es un producto terminado ni está en mantenimiento activo.

| Entrada | Qué explora |
| --- | --- |
| Texto | Reconocer comandos y abrir aplicaciones o hacer búsquedas |
| Voz | Escuchar órdenes usando un micrófono |
| Interfaz gráfica | Lanzar acciones desde una ventana de escritorio |
| Servicio de IA opcional | Responder a consultas conversacionales con Blackbox AI |

## Cómo está organizado

`Entrada → intérprete de comandos → ejecutor de acciones`

Los módulos separan voz, aplicaciones, teclado, ratón y utilidades del sistema. La integración con el proveedor de IA vive en `core/`; los comandos de escritorio están en `modules/`.

## Explorar el código

- [Guía y ejemplos](./jarvis-ai/README.md)
- [Entrada de consola](./jarvis-ai/jarvis.py)
- [Interfaz gráfica](./jarvis-ai/jarvis_gui.py)
- [Módulos de automatización](./jarvis-ai/modules/)

Si lo pruebas, hazlo en una sesión de Windows de prueba: algunos comandos controlan el teclado y el ratón. No pongas claves en commits; conserva la configuración con credenciales solo en tu copia local. El modo de voz y el servicio conversacional requieren conexión.
