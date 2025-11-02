resposta = input("Greeting: ").strip().lower()

if resposta.startswith("hello"):
    print("$0")

elif resposta.startswith("h"):
    print("$20")

else:
    print("$100")