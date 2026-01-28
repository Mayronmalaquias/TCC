# Onde a IA reside (Inference)
import numpy as np
from sklearn.ensemble import IsolationForest

class AttackDetector:
    def __init__(self):
        # contamination=0.1 significa que esperamos 10% de ataques "fora da curva"
        self.model = IsolationForest(contamination=0.1)
        self.is_trained = False
        self.data_points = []

    def prepare_features(self, event):
        """Converte o log bruto em números que a IA entende."""
        # Exemplo: Comprimento da senha e se tentou usar 'root'
        has_root = 1 if event.get("username") == "root" else 0
        pass_len = len(event.get("password", ""))
        return [has_root, pass_len]

    def analyze(self, event):
        if "password" not in event: return
        
        features = self.prepare_features(event)
        
        if not self.is_trained:
            self.data_points.append(features)
            # Treina após os primeiros 50 eventos coletados
            if len(self.data_points) >= 50:
                self.model.fit(self.data_points)
                self.is_trained = True
            return "Coletando dados..."

        prediction = self.model.predict([features])
        return "⚠️ ANOMALIA" if prediction[0] == -1 else "Ataque Comum (Bot)"