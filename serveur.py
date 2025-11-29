import socket
import threading
import json
from gestionnaire import Gestionnaire_Taches
from tache import Tache

HOST = "0.0.0.0"
PORT = 5000

gestionnaire = Gestionnaire_Taches()

def handle_client(conn, addr):
    print(f"[+] Connexion de {addr}")
    with conn:
        while True:
            try:
                data = conn.recv(1024).decode()
                if not data:
                    break
                request = json.loads(data)
                action = request.get("action")

                if action == "add":
                    t = gestionnaire.ajouter_tache(request["titre"], request["description"], request["auteur"])
                    conn.send(json.dumps({"status": "ok", "id": t.id}).encode())

                elif action == "list":
                    conn.send(json.dumps(gestionnaire.lister_taches()).encode())

                elif action == "del":
                    success = gestionnaire.supprimer_tache(request["id"])
                    conn.send(json.dumps({"status": "ok" if success else "fail"}).encode())

                elif action == "status":
                    success = gestionnaire.changer_statut(request["id"], request["statut"])
                    conn.send(json.dumps({"status": "ok" if success else "fail"}).encode())

            except Exception as e:
                conn.send(json.dumps({"error": str(e)}).encode())

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"[+] Serveur lancé sur {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
