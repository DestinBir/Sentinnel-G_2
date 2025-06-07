import json
from datetime import datetime
import yaml

# loading the configuration file
with open("../config.yaml", "r") as file:
    CONFIG = yaml.safe_load(file)
    
# define the report path
REPORT_PATH = CONFIG["report_path"]

class Report:
    def __init__(self, metrics=None, params=None, notes=None, model=None):
        
        self.metrics = metrics if metrics is not None else {}
        self.params = params if params is not None else {}
        self.notes = notes if notes is not None else ""
        self.created_at = datetime.now().isoformat()
        self.model = model if model is not None else ""

    def save(self):
        """
        Crée un fichier de rapport JSON dans le dossier de rapports.
        Le nom du fichier est basé sur la date et l'heure de création et le nom.
        Sauvegarde le rapport dans un fichier JSON.
        """
        report_filename = f"{self.created_at.replace(':', '-')}_{self.model}.json"
        report_path = REPORT_PATH / report_filename
        
        with open(report_path, "w") as file:
            json.dump(self.__dict__, file, indent=4)
        
        print(f"Rapport sauvegardé dans {report_path}")