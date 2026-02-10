from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.1")

print("Вводи вопросы на английском!")
print("Для выхода нажмите Ctrl+C\n")

try:
    while True:
        question = input("Вопрос: ").strip()

        if not question:
            continue

        try:
            response = llm.invoke(question)
            answer = response.content.encode('utf-8', errors='ignore').decode('utf-8')
            print("Ответ:", answer)

            with open("answers.txt", "a", encoding="utf-8") as f:
                f.write(f"Вопрос: {question}\n")
                f.write(f"Ответ: {answer}\n")
                f.write("-" * 40 + "\n")

        except Exception as e:
            print("Error", str(e)[:50])

except KeyboardInterrupt:
    print("\n\nАгент остановлен. Ответы в файле answers.txt")
