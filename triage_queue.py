from collections import deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
from threading import Lock


@dataclass(frozen=True)
class Patient:
    name: str
    triage_level: int
    arrived_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if type(self.triage_level) is not int or self.triage_level not in (1, 2, 3):
            raise ValueError("El nivel debe ser 1, 2 o 3.")


class EmptyQueueError(Exception):
    pass


class TriageQueue:
    def __init__(self):
        self._queues = {level: deque() for level in (1, 2, 3)}
        self._lock = Lock()

    def enqueue(self, patient):
        if not isinstance(patient, Patient):
            raise TypeError("Se requiere un objeto Patient.")
        with self._lock:
            self._queues[patient.triage_level].append(patient)

    def dequeue(self):
        with self._lock:
            for level in (1, 2, 3):
                if self._queues[level]:
                    return self._queues[level].popleft()
            raise EmptyQueueError("No hay pacientes en espera.")

    def peek(self):
        with self._lock:
            for level in (1, 2, 3):
                if self._queues[level]:
                    return self._queues[level][0]
            raise EmptyQueueError("No hay pacientes en espera.")

    def list_queue(self):
        with self._lock:
            return [
                patient
                for level in (1, 2, 3)
                for patient in self._queues[level]
            ]

    def stats(self):
        with self._lock:
            return {
                level: len(self._queues[level])
                for level in (1, 2, 3)
            }


def main():
    queue = TriageQueue()

    while True:
        print("\n--- TRIAGE QUEUE ---")
        print("1. Añadir paciente")
        print("2. Llamar al siguiente paciente")
        print("3. Ver cola actual")
        print("4. Ver estadísticas")
        print("5. Salir")

        try:
            option = input("Selecciona una opción: ").strip()

            if option == "1":
                name = input("Nombre: ").strip()
                level = int(input("Nivel de triaje (1-3): "))
                patient = Patient(name, level)
                queue.enqueue(patient)
                print("Paciente añadido correctamente.")

            elif option == "2":
                patient = queue.dequeue()
                print(f"Siguiente paciente: {patient.name}")

            elif option == "3":
                patients = queue.list_queue()
                if not patients:
                    print("No hay pacientes en espera.")
                for patient in patients:
                    print(
                        f"{patient.name} | "
                        f"Nivel {patient.triage_level} | "
                        f"{patient.arrived_at.isoformat()}"
                    )

            elif option == "4":
                for level, count in queue.stats().items():
                    print(f"Nivel {level}: {count} pacientes")

            elif option == "5":
                print("Programa finalizado.")
                break

            else:
                print("Opción inválida.")

        except (ValueError, EmptyQueueError) as error:
            print(f"Error: {error}")

        except (EOFError, KeyboardInterrupt):
            print("\nPrograma finalizado.")
            break


if __name__ == "__main__":
    main()
