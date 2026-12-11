import pdfplumber
#import fitz
import camelot
import pandas as pd

class read_extracts():
    def __init__(self, file_path, bank):
        self.file_path = file_path
        self.bank = bank

    def read_positions(self):
        
        tables = camelot.read_pdf(self.file_path, flavor = 'stream')
        print(tables[0].df)

        with pdfplumber.open(self.file_path) as pdf:
            page = pdf.pages[0]
            zona = page.crop((60, 400, page.width - 60, 600))
            words = zona.extract_words(x_tolerance=4,y_tolerance=4)
            print('a')
        return 'a'