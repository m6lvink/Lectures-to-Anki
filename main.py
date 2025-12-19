'''
Lectures To Anki - Convert presentations and documents into Anki flashcards.
Author: MK 
'''

import os
import argparse
import file_parser
import api_handler
import data_utils
import progress_bar
import ui_utils
import config_utils

SUPPORTED_EXTENSIONS = {".pdf", ".pptx", ".txt"}
PARSERS = {
    ".pdf": file_parser.extractPdfText,
    ".pptx": file_parser.extractPptxText,
    ".txt": file_parser.extractTxtText
}

def getValidFiles(folder):
    if not os.path.exists(folder):
        return []
    return [f for f in os.listdir(folder) if os.path.splitext(f)[1].lower() in SUPPORTED_EXTENSIONS]

def displayFileMenu(files):
    print("\n--- Available Files ---")
    for i, name in enumerate(files, 1):
        print(f"{i}. {name}")
    print("-" * 24)

def extractTextsFromFiles(folder, files, indices):
    texts, names = [], []
    
    for idx in indices:
        name = files[idx]
        path = os.path.join(folder, name)
        ext = os.path.splitext(name)[1].lower()
        
        print(f"Reading: {name}")
        
        parser = PARSERS.get(ext)
        if not parser:
            print(f"Skipped (unsupported): {name}")
            continue
            
        content = parser(path)
        if content and content.strip():
            texts.append(content)
            names.append(name)
        else:
            print(f"Skipped (empty): {name}")
    
    return texts, names

def showCostEstimate(texts):
    totalIn, totalOut = 0, 0
    for t in texts:
        inp, out = api_handler.estimateTokensFromText(t)
        totalIn += inp
        totalOut += out
    
    regCost = api_handler.estimateCost(totalIn, totalOut, False)
    thinkCost = api_handler.estimateCost(totalIn, totalOut, True)
    
    print(f"\n--- Estimated Cost ---")
    print(f"Regular mode: ${regCost:.4f}")
    print(f"Thinking mode: ${thinkCost:.4f}")

def processFiles(texts, names, cardType, useThinking, outputMode, client):
    from openai import OpenAI
    import httpx
    
    allCards = []
    
    for text, name in zip(texts, names):
        print(f"\nGenerating cards: {name}")
        chunks = data_utils.chunkText(text, maxWords=800)
        update, stop, thread = progress_bar.startProgressBar(len(chunks))
        pieces = []

        for i, chunk in enumerate(chunks):
            ok, cards = api_handler.generateAnkiCards(chunk, None, cardType, useThinking, client)
            update(i + 1)
            if ok and cards:
                pieces.append(cards)

        stop.set()
        thread.join()

        if pieces:
            combined = "\n".join(pieces)
            if outputMode == "separate":
                data_utils.saveToCsv(combined, name, cardType)
            else:
                allCards.append((name, combined))
        else:
            print(f"No cards generated for {name}")
    
    if outputMode == "combined" and allCards:
        print("\nSaving combined output...")
        data_utils.saveCombinedCsv(allCards, cardType)

