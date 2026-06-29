import os
import json
from pypdf import PdfReader
from docx import Document
import markdown
from bs4 import BeautifulSoup
from dataclasses import dataclass
from ..config import settings

@dataclass
class ParsedDocument:
    documentId: str
    fileName: str
    fileType: str
    text: str
    wordCount: int
    pageCount: int

class DocumentParser:
    def parse(self, file_path: str, file_name: str, document_id: str) -> ParsedDocument:
        ext = os.path.splitext(file_name)[1].lower()
        
        if ext == '.txt':
            text, pages = self._parse_txt(file_path)
        elif ext == '.md':
            text, pages = self._parse_markdown(file_path)
        elif ext == '.pdf':
            text, pages = self._parse_pdf(file_path)
        elif ext == '.docx':
            text, pages = self._parse_docx(file_path)
        else:
            raise ValueError(f"Unsupported file type: {ext}")
            
        word_count = len(text.split())
        
        parsed = ParsedDocument(
            documentId=document_id,
            fileName=file_name,
            fileType=ext,
            text=text,
            wordCount=word_count,
            pageCount=pages
        )
        
        # Save extracted text and metadata
        out_dir = settings.UPLOADS_DIR / document_id
        out_dir.mkdir(parents=True, exist_ok=True)
        
        with open(out_dir / "extracted.txt", "w", encoding="utf-8") as f:
            f.write(text)
            
        with open(out_dir / "metadata.json", "w", encoding="utf-8") as f:
            json.dump({
                "fileName": file_name,
                "fileType": ext,
                "wordCount": word_count,
                "pageCount": pages
            }, f, indent=2)
            
        return parsed

    def _parse_txt(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        return text, 1

    def _parse_markdown(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as f:
            md_text = f.read()
            html = markdown.markdown(md_text)
            soup = BeautifulSoup(html, "html.parser")
            text = soup.get_text(separator="\n")
        return text, 1

    def _parse_pdf(self, file_path: str):
        text = ""
        reader = PdfReader(file_path)
        pages = len(reader.pages)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n\n"
        return text, pages

    def _parse_docx(self, file_path: str):
        doc = Document(file_path)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        # A rough estimate for pages in docx if we can't get actual page count
        pages = max(1, len(text.split()) // 300) 
        return text, pages

document_parser = DocumentParser()
