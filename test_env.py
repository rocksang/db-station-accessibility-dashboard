import os
from dotenv import load_dotenv

load_dotenv()
client_id = os.getenv("FASTA_CLIENT_ID")
api_key = os.getenv("FASTA_API_KEY")

print("FASTA_CLIENT_ID:", os.getenv("FASTA_CLIENT_ID"))
print("FASTA_API_KEY:", os.getenv("FASTA_API_KEY"))