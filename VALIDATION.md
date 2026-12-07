# Evidencias de validación

Fecha: 7 de diciembre de 2026.

## Resultados observados

Comando: python -m unittest discover -v

- Pruebas ejecutadas: 15.
- Pruebas superadas: 15.
- Fallos: 0.
- Tiempo observado: 0.009 segundos.
- Resultado: OK.

## Requisitos verificados

- Prioridades de triaje.
- Orden FIFO de encolado.
- Registro y extracción de pacientes.
- Peek no destructivo.
- Listado ordenado.
- Estadísticas por nivel.
- Gestión de cola vacía.
- Validación de nombres y niveles.
- Inserciones y extracciones concurrentes por fases.
- Menú CLI y tratamiento de entradas inválidas.

## Alcance

La prueba de concurrencia utiliza múltiples hilos,
primero para insertar y después para extraer pacientes.
No demuestra todos los escenarios de concurrencia mixta.

No se ha realizado validación clínica ni de producción.
