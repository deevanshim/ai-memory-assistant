from docx import Document
from pptx import Presentation
import openpyxl
import pandas as pd


def process_docx(path):

    doc = Document(path)

    text = ""

    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"

    return text



def process_pptx(path):

    presentation = Presentation(path)

    text = ""

    for slide in presentation.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"

    return text



def process_xlsx(path):

    workbook = openpyxl.load_workbook(path)

    text = ""

    for sheet in workbook:

        for row in sheet.iter_rows(values_only=True):
            text += " ".join(
                [str(cell) for cell in row if cell]
            )
            text += "\n"

    return text



def process_csv(path):

    dataframe = pd.read_csv(path)

    return dataframe.to_string()