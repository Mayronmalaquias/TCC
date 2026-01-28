import time
import json
import os

def watch_logs(file_path, callback):
    """Monitora o arquivo de log e executa uma função para cada nova linha."""
    with open(file_path, "r") as f:
        # Vai para o fim do arquivo para ignorar logs antigos
        f.seek(0, os.SEEK_END)
        
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.1) # Aguarda nova atividade
                continue
            
            try:
                event_data = json.loads(line)
                callback(event_data) # Envia para a IA
            except json.JSONDecodeError:
                continue