import json
from pathlib import Path
from python.reporting.read_extracts import read_extracts as re

def read_personal_data():

    read_file = open("config/starting_point.json", "r")
    data = json.load(read_file)
    
    return data

if __name__ == "__main__":

    ruta_pdf = Path(
        r"C:\Users\AitorValBalmaña\VisualStudioProjects\PP\investing_helper\Extractos\Patrimonio"
        r" neto.pdf"
    )
    reader = re(ruta_pdf, "Trade Republic")
    reader.read_positions()

    print('a')