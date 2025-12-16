# Lectures to Anki

This tool automates the process of extracting high-yield concepts from lecture slides, textbooks, and notes, converting them into Anki flashcards. It supports PDF, PPTX, and TXT files, and can generate both Basic and Cloze deletion format cards.

## Prerequisites

* Python 3.8 or higher
* `pip` package manager

## Installation

1.  **Install Dependencies**
    Open your terminal or command prompt and run:
    ```bash
    pip install openai pypdf python-pptx python-dotenv
    ```

2.  **Project Structure**
    Ensure your directory looks like this:
    ```text
    /ProjectRoot
      ├── main.py
      ├── api_handler.py
      ├── file_parser.py
      ├── data_utils.py
      ├── .env.example              <-- Template File
      └── Presentations/            <-- Put files here
    ```

## Configuration

1.  **Create Config File**
    Locate the file named `.env.example`. Copy this file to `.env` (remove the `.example` extension).

2.  **Add API Key**
    Open the newly created `.env` file in a text editor and replace `PUT KEY HERE` with your actual DeepSeek API key:
    ```env
    DEEPSEEK_API_KEY=sk-...
    ```

## Usage

1.  **Prepare Files**
    Place your lecture slides (`.pptx`), documents (`.pdf`), or raw notes (`.txt`) into the `Presentations` folder.

