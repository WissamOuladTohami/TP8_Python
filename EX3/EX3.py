from contextlib import ExitStack
from pathlib import Path
from datetime import datetime
import csv


class BatchProcessor:
    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = Path(csv_path)
        self.log_path = Path(log_path)
        self.stack = ExitStack()
        self.csv_file = None
        self.log_file = None
        self.reader = None

    def __enter__(self):
        try:
            self.csv_file = self.stack.enter_context(self.csv_path.open("r", newline="", encoding="utf-8"))
            self.log_file = self.stack.enter_context(self.log_path.open("a", encoding="utf-8"))

            self.reader = csv.DictReader(self.csv_file)

            self._log(f" Début du traitement du fichier {self.csv_path.name} ")

            return self  

        except OSError as e:
            raise RuntimeError(f"Erreur d'ouverture de fichier : {e}") from e
        except csv.Error as e:
            raise RuntimeError(f"Erreur de lecture CSV : {e}") from e

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self._log(f"!!! Exception durant le traitement : {exc_type.__name__} - {exc_val}")

        self._log(f"--- Fin du traitement du fichier {self.csv_path.name} ---\n")

        self.stack.close()
        return False

    def _log(self, message: str):
        """Écrit une ligne dans le journal avec un timestamp."""
        if self.log_file is not None:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.log_file.write(f"[{now}] {message}\n")

    def process(self):
        """Traite chaque ligne du CSV."""
        if self.reader is None:
            raise RuntimeError("Le lecteur CSV n'est pas initialisé")

        for i, row in enumerate(self.reader, start=1):
            try:
                self._log(f"Début traitement ligne {i} : {row}")
                self._process_row(row)
                self._log(f"Fin traitement ligne {i}")
            except Exception as e:
                self._log(f"Erreur pendant traitement de la ligne {i} : {e}")
                raise

    def _process_row(self, row: dict):
        """
        Traitement simulé.
        Tu peux adapter selon ton énoncé (affichage, transformation, etc.).
        Exemple :
          - action PRINT -> afficher la valeur
          - action UPPER -> afficher la valeur en majuscules
        """
        action = row.get("action", "").upper()
        value = row.get("valeur", "")

        if action == "PRINT":
            print(value)
        elif action == "UPPER":
            print(value.upper())
        else:
            raise RuntimeError(f"Action inconnue : {action}")


if __name__ == "__main__":
    try:
        with BatchProcessor(r"C:\Users\cli\Desktop\vs.code\PYTHON L\TP8\EX3\operations.csv") as processor:
            processor.process()
    except RuntimeError as e:
        print("Une erreur est survenue pendant le batch :", e)
