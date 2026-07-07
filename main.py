from rag_system import RagSystem


def run_console():
    try:
        bot = RagSystem(
            pdf_path="kurtulus_savasi.pdf",
            persist_directory="./kurtulus_savasi_db"
        )
        bot.start()

        print("\n" + "=" * 50)
        print("Kurtuluş Savaşı Tarih Asistanına Hoş Geldiniz!")
        print("Çıkmak için 'exit' veya 'quit' yazabilirsiniz.")
        print("=" * 50)

        while True:
            user_question = input("\nSen: ")

            if user_question.lower() in ["exit", "quit", "çıkış", "q"]:
                print("Görüşmek üzere!")
                break

            if not user_question.strip():
                continue

            result = bot.ask(user_question)

            if result and result.startswith("Hata"):
                print("\n[PROGRAM ÇIKIŞI] " + result)

    except Exception as e:
        print(f"Program başlatılırken kritik hata oluştu: {e}")


if __name__ == "__main__":
    run_console()