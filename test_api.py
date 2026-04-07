import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def main() -> None:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Thiếu OPENAI_API_KEY trong .env")

    llm = ChatOpenAI(model="gpt-4o-mini")
    print(llm.invoke("Xin chào?").content)


if __name__ == "__main__":
    main()
