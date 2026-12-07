# Decisiones de diseño

## Estructura de datos

Se utilizan tres collections.deque, una por cada nivel
de triaje: crítico, urgente y estándar.

Esta estructura permite mantener el orden FIFO de
encolado dentro de cada nivel sin ordenar toda la cola.

Con tres niveles fijos, enqueue, dequeue, peek y stats
tienen complejidad O(1). Listar todos los pacientes
tiene complejidad O(n).

Una deque única o una lista ordenada podría requerir
recorrer elementos durante la inserción.

Un heap sería útil con más niveles dinámicos, pero
requeriría un criterio adicional para mantener FIFO.

## Concurrencia

Se utiliza threading.Lock para proteger las operaciones
sobre el estado compartido.

La selección del nivel prioritario y la extracción del
paciente se realizan dentro del mismo bloqueo.

Si un worker extrae un paciente mientras otro incorpora
uno crítico, las operaciones se ejecutan de forma atómica
respecto a los demás hilos.

El paciente se retira de la cola antes de devolverlo,
evitando que dos workers extraigan la misma entrada.

Si el paciente crítico entra primero, tiene prioridad.
Si la extracción ocurre primero, no se interrumpe.

## Limitaciones

La cola funciona en memoria y dentro de un único proceso.
No ofrece persistencia ni recuperación tras un fallo.
El orden FIFO corresponde al orden de encolado.
Los niveles inferiores pueden sufrir esperas prolongadas.
No es un sistema clínico listo para producción.
