import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from triage_queue import (
    Patient, TriageQueue, EmptyQueueError, main
)


class TestTriageQueue(unittest.TestCase):

    def setUp(self):
        self.queue = TriageQueue()

    def test_priority(self):
        self.queue.enqueue(Patient("Ana", 3))
        self.queue.enqueue(Patient("Pedro", 2))
        self.queue.enqueue(Patient("Laura", 1))
        self.assertEqual(self.queue.dequeue().name, "Laura")
        self.assertEqual(self.queue.dequeue().name, "Pedro")
        self.assertEqual(self.queue.dequeue().name, "Ana")

    def test_fifo(self):
        self.queue.enqueue(Patient("Ana", 2))
        self.queue.enqueue(Patient("Pedro", 2))
        self.assertEqual(self.queue.dequeue().name, "Ana")
        self.assertEqual(self.queue.dequeue().name, "Pedro")

    def test_enqueue(self):
        self.queue.enqueue(Patient("Ana", 1))
        self.assertEqual(len(self.queue.list_queue()), 1)

    def test_peek(self):
        self.queue.enqueue(Patient("Ana", 1))
        self.assertEqual(self.queue.peek().name, "Ana")
        self.assertEqual(len(self.queue.list_queue()), 1)

    def test_empty_dequeue(self):
        with self.assertRaises(EmptyQueueError):
            self.queue.dequeue()

    def test_empty_peek(self):
        with self.assertRaises(EmptyQueueError):
            self.queue.peek()

    def test_list_queue(self):
        self.queue.enqueue(Patient("Ana", 3))
        self.queue.enqueue(Patient("Pedro", 1))
        self.queue.enqueue(Patient("Laura", 2))
        self.assertEqual(
            [p.name for p in self.queue.list_queue()],
            ["Pedro", "Laura", "Ana"]
        )

    def test_stats(self):
        self.queue.enqueue(Patient("Ana", 1))
        self.queue.enqueue(Patient("Pedro", 1))
        self.queue.enqueue(Patient("Laura", 3))
        self.assertEqual(
            self.queue.stats(), {1: 2, 2: 0, 3: 1}
        )

    def test_invalid_level(self):
        for level in (0, 4, "1", True):
            with self.assertRaises(ValueError):
                Patient("Ana", level)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Patient(" ", 1)

    def test_invalid_patient(self):
        with self.assertRaises(TypeError):
            self.queue.enqueue("Ana")

    def test_empty_stats(self):
        self.assertEqual(
            self.queue.stats(), {1: 0, 2: 0, 3: 0}
        )

    def test_concurrency(self):
        patients = [
            Patient(str(i), 1) for i in range(100)
        ]
        with ThreadPoolExecutor(max_workers=8) as executor:
            list(executor.map(self.queue.enqueue, patients))
            results = list(executor.map(
                lambda _: self.queue.dequeue(), range(100)
            ))
        self.assertEqual(len(results), 100)
        self.assertEqual(len({p.name for p in results}), 100)
        self.assertEqual(self.queue.list_queue(), [])

    def test_cli_invalid_input(self):
        output = StringIO()
        with patch("builtins.input", side_effect=[
            "9", "1", "Ana", "abc", "2", "5"
        ]):
            with redirect_stdout(output):
                main()
        self.assertIn("Opción inválida", output.getvalue())
        self.assertIn("Error:", output.getvalue())
        self.assertIn("Programa finalizado", output.getvalue())

    def test_cli_operations(self):
        output = StringIO()
        with patch("builtins.input", side_effect=[
            "1", "Ana", "3",
            "1", "Laura", "1",
            "3", "4", "2", "5"
        ]):
            with redirect_stdout(output):
                main()
        self.assertIn("Siguiente paciente: Laura", output.getvalue())
        self.assertIn("Nivel 1: 1 pacientes", output.getvalue())


if __name__ == "__main__":
    unittest.main()
