import sys
from chatbot import askBot

def main():
    print("=== Chatbot Ollama ===")
    print("Comandos: /clear (limpa) | /exit (sai)")
    print("-" * 30)
    hist = [] 
    while True:
        try:
            inp = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSaindo...")
            break
        if not inp:
            continue
        cmd = inp.lower()
        if cmd == "/exit":
            print("Ate logo!")
            break
        if cmd == "/clear":
            hist = []
            print("Conversa limpa.")
            continue
        ans = askBot(inp, hist)   
        if ans is not None:
            print(ans)
            hist.append({"role": "user", "content": inp})
            hist.append({"role": "assistant", "content": ans})

if __name__ == "__main__":
    main()