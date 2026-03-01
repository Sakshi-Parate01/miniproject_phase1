# app/processors/pdf_processor.py
from PyPDF2 import PdfReader
from .base import Processor


class PDFProcessor(Processor):

    async def process(self):
        reader = PdfReader(self.filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text