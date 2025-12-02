# server.py
import socket
import threading
import json
from gestionnaire import GestionnaireTaches

HOST = "0.0.0.0"
PORT = 5000
ENC = "utf-8"

gm = GestionnaireTaches()

def handle_client(conn, addr):
    print(f"[+] Connexion {addr}")
    with conn:
        buffer = ""
        while True:
            try:
                data = conn.recv(4096)
                if not data:
                    break
                buffer += data.decode(ENC)
                # assume newline delimited messages
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    if not line.strip():
                        continue
                    try:
                        req = json.loads(line)
                    except json.JSONDecodeError:
                        resp = {"status":"error","message":"JSON invalide"}
                        conn.sendall((json.dumps(resp)+"\n").encode(ENC))
                        continue

                    action = req.get("action")
                    if action == "add":
                        titre = req.get("titre","")
                        desc = req.get("description","")
                        auteur = req.get("auteur","anonymous")
                        t = gm.ajouter_tache(titre, desc, auteur)
                        resp = {"status":"ok","tache": t.to_dict()}
                    elif action == "list":
                        resp = {"status":"ok","taches": gm.lister_taches()}
                    elif action == "del":
                        id_ = int(req.get("id", -1))
                        ok = gm.supprimer_tache(id_)
                        resp = {"status":"ok" if ok else "error","deleted": ok}
                    elif action == "status":
                        id_ = int(req.get("id", -1))
                        statut = req.get("statut","")
                        ok = gm.changer_statut(id_, statut)
                        resp = {"status":"ok" if ok else "error","changed": ok}
                    else:
                        resp = {"status":"error","message":"action inconnue"}
                    conn.sendall((json.dumps(resp)+"\n").encode(ENC))
            except ConnectionResetError:
                break
            except Exception as e:
                print("Erreur:", e)
                break
    print(f"[-] Déconnexion {addr}")

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen()
    print(f"Serveur lancé sur {HOST}:{PORT}")
    try:
        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        print("Arrêt serveur")
    finally:
        s.close()

if __name__ == "__main__":
    main()
