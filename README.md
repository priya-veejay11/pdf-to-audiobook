# PDF to Audiobook Converter

A modular Python CLI tool that extracts text from PDF documents, cleans up line breaks and punctuation pacing, splits long text into sentence-safe chunks, and converts it into a natural-sounding MP3 audiobook using the VoiceRSS Text-to-Speech API.

## Features
- **Multi-Page PDF Extraction:** Reads and extracts text across all pages using `pypdf`.
- **Smart Pacing & Text Cleanup:** Normalizes line breaks, formats short headings with natural pauses, and adjusts comma and sentence pacing for smooth narration.
- **Sentence-Safe Chunking:** Splits longer PDFs into ~3,500-character chunks at sentence boundaries and stitches the audio seamlessly into a single `.mp3` file.
- **Customizable Output & Speech Speed:** Prompts for any PDF file path, custom output `.mp3` filename, and speech speed (`-10` to `10`).
- **Secure Credential Management:** Loads the VoiceRSS API key from a `.env` file via `python-dotenv`.

## Project Structure
```text
pdf-to-audiobook/
├── main.py             # Main PDF-to-audiobook CLI script
├── requirements.txt    # Project dependencies
├── .env                # Local API key (ignored by Git)
├── .gitignore          # Excludes .env, .venv, and IDE files
└── README.md           # Project documentation
```

## Setup & Usage
1. **Clone the repository:**
   ```bash
   git clone https://github.com/priya-veejay11/pdf-to-audiobook.git
   cd pdf-to-audiobook
   ```
2. **Create and activate a virtual environment, then install dependencies:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. **Configure your API key:**
   Create a `.env` file in the root directory and add your VoiceRSS API key:
   ```env
   VOICERSS_API_KEY=your_voicerss_api_key_here
   ```
4. **Run the converter:**
   ```bash
   python main.py
   ```
   Follow the prompts to enter your PDF file path, desired `.mp3` output name, and speech speed.