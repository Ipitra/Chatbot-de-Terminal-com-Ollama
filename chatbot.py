import requests

url = "http://localhost:11434/api/chat"
def askBot(msg, hist, mod="llama3"):
    msgs = hist.copy()
    msgs.append({"role": "user", "content": msg})
    
    body = {
        "model": mod,
        "messages": msgs,
        "stream": False
    }
    
    try:
        res = requests.post(url, json=body)
        res.raise_for_status() 
        data = res.json()
        return data.get("message", {}).get("content", "")
        
    except requests.exceptions.ConnectionError:
        print("Erro: Sem conexao com o Ollama local.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Erro na API: {e}")
        return None
    except ValueError:
        print("Erro: JSON invalido.")
        return None