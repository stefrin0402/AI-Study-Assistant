from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

def ask_ai(text, question):
    try:
        response = client.responses.create(
            model="gpt-5.6",
            input=f"""
            Here is the PDF content:

            {text}

            Student's question:
            {question}
            """
        )

        return response.output_text

    except Exception as e:
        return f"AI Error: {e}"
