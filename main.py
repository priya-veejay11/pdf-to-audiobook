import os
from pathlib import Path
import requests
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

API_KEY = os.getenv("VOICERSS_API_KEY")
if not API_KEY:
    raise ValueError("Missing VOICERSS_API_KEY. Please add it to your .env file.")

pdf_input = input("Enter the path to your PDF file: ").strip().strip('"')
pdf_path = Path(pdf_input)

if not pdf_path.is_file() or pdf_path.suffix.lower() != ".pdf":
    raise FileNotFoundError(f"Valid PDF file not found at: {pdf_path}")

output_name = input("Enter output MP3 name (press Enter for 'audiobook.mp3'): ").strip()
if not output_name:
    output_name = "audiobook.mp3"
elif not output_name.lower().endswith(".mp3"):
    output_name += ".mp3"

rate_input = input("Enter speech speed from -10 to 10 (press Enter for default 0): ").strip()
speech_rate = int(rate_input) if rate_input else 0
if not -10 <= speech_rate <= 10:
    raise ValueError("Speech speed must be between -10 and 10.")

reader = PdfReader(pdf_path)

pages_text = []
for page in reader.pages:
    page_content = page.extract_text() or ""
    pages_text.append(page_content)

raw_text = " ".join(pages_text)
clean_lines = []
for line in raw_text.splitlines():
    line = line.strip()
    if not line:
        continue
    if not line.endswith((".", "!", "?", ":")) and len(line.split()) < 6:
        line = line + "."
    clean_lines.append(line)

cleaned_text = " ".join(clean_lines)
if not cleaned_text:
    raise ValueError("No readable text found in this PDF (it may be a scanned image PDF).")

paced_text = cleaned_text.replace(", ", "; ").replace(". ", "...\n\n\n")


def split_into_chunks(text: str, max_chars: int = 3500) -> list[str]:
    sentences = text.split("...\n\n\n")
    chunks = []
    current_chunk = ""

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        piece = sentence + "...\n\n\n"
        if len(current_chunk) + len(piece) <= max_chars:
            current_chunk += piece
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = piece

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


chunks = split_into_chunks(paced_text)
endpoint_url = "https://api.voicerss.org/"

with open(output_name, "wb") as audio_file:
    for idx, chunk in enumerate(chunks, start=1):
        print(f"Converting part {idx} of {len(chunks)}...")
        params = {
            "key": API_KEY,
            "hl": "en-gb",
            "v": "Alice",
            "r": speech_rate,
            "src": chunk,
            "c": "MP3",
            "f": "44khz_16bit_mono",
        }
        response = requests.post(endpoint_url, data=params, timeout=30)
        response.raise_for_status()

        if response.text.startswith("ERROR:"):
            raise RuntimeError(f"VoiceRSS API error on part {idx}: {response.text}")

        audio_file.write(response.content)

print(f"Audiobook saved successfully as '{output_name}'!")