"""Upload five test questions with expected answers to LangSmith (needs LANGCHAIN_API_KEY)."""
import uuid

from dotenv import load_dotenv
from langsmith import Client

EXAMPLES = [
    ("What is the penalty for violating the NDA in contract 5?", "$50,000"),
    ("Who is the lawyer specialized in Corporate Law?", "Ahmed Youssef"),
    ("Fetch a standard NDA template for me.", "STANDARD NDA"),
    ("Which lawyer handles Employment Law?", "Sara Nabil"),
    ("Who won the Champions League last year?", "I apologize, but I am a legal assistant"),
]

if __name__ == "__main__":
    load_dotenv()
    client = Client()
    dataset = client.create_dataset(f"Legal_Eval_{uuid.uuid4().hex[:6]}")
    for question, answer in EXAMPLES:
        client.create_example(
            inputs={"question": question}, outputs={"answer": answer}, dataset_id=dataset.id
        )
    print(f"Created LangSmith dataset {dataset.name}")
