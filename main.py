# Ponto de entrada do sistema
from src.collectors.log_watcher import watch_logs
from src.brain import AttackDetector

detector = AttackDetector()

def process_event(event):
    # Filtramos apenas eventos de tentativa de login
    if event.get("eventid") == "cowrie.login.success" or event.get("eventid") == "cowrie.login.failed":
        result = detector.analyze(event)
        ip = event.get("src_ip")
        user = event.get("username")
        print(f"[{result}] IP: {ip} | User: {user}")

if __name__ == "__main__":
    LOG_PATH = "logs/cowrie.json"
    print("Iniciando monitoramento inteligente...")
    watch_logs(LOG_PATH, process_event)