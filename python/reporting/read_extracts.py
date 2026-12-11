import pdfplumber
#import fitz
import camelot
import pandas as pd

class read_extracts():
    def __init__(self, file_path, bank):
        self.file_path = file_path
        self.bank = bank

    def read_positions(self):
        
        
        tables = camelot.read_pdf(self.file_path, flavor = 'stream',
                                    header_text='UNIDADES / NOMINAL',
                                    footer_text='RENTA FIJA',
                                    columns = ["140,303,451"],
                                    split_text=True,
                                    edge_tol=30,row_tol=16,column_tol=0)

        print(tables[0].parsing_report)

        valores_df = tables[0].df

        #Comprobacion consistencia
        num_valores = valores_df.tail(1).iloc[:,1]
        total_valores = valores_df.tail(1).iloc[:,3]

        with pdfplumber.open(self.file_path) as pdf:
            page = pdf.pages[0]
            zona = page.crop((60, 400, page.width - 60, 600))
            words = zona.extract_words(x_tolerance=4,y_tolerance=4)
            print('a')
        return 'a'