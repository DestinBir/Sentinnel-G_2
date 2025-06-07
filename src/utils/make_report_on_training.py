import json
from datetime import datetime
import yaml

class Report:
    def __init__(self, metrics=None, params=None, notes=None, model=None):
        
        self.metrics = metrics if metrics is not None else {}
        self.params = params if params is not None else {}
        self.notes = notes if notes is not None else ""
        self.created_at = datetime.now().isoformat()
        self.model = model if model is not None else ""

    def save(self, filepath):
        """
        Sauvegarde le rapport dans un fichier JSON.
        """
        report_dict = {
            "model": self.model,
            "created_at": self.created_at,
            "metrics": self.metrics,
            "params": self.params,
            "notes": self.notes
        }
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report_dict, f, ensure_ascii=False, indent=4)