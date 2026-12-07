# Triage Queue

Gestor de cola de prioridad para el triaje hospitalario,
desarrollado en Python como proyecto de Ingeniería en IA.

## Funcionalidades

- Registro de pacientes con nombre, nivel y fecha de llegada.
- Nivel 1: crítico.
- Nivel 2: urgente.
- Nivel 3: estándar.
- Prioridad estricta y FIFO dentro del mismo nivel.
- Operaciones enqueue, dequeue, peek, list_queue y stats.
- Menú interactivo por terminal.
- Validación de entradas y gestión de excepciones.
- Protección del estado compartido entre hilos.

## Tecnologías

Python, dataclasses, collections.deque, datetime,
threading.Lock y unittest.

No requiere dependencias externas.

## Ejecutar el programa

    python triage_queue.py

## Ejecutar las pruebas

    python -m unittest discover -v

## Archivos

- triage_queue.py: modelo, lógica y menú interactivo.
- test_triage_queue.py: pruebas automatizadas.
- DESIGN.md: decisiones técnicas y concurrencia.
- VALIDATION.md: resultados de validación.

Proyecto educativo de 4Geeks Academy.
