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
    pass
