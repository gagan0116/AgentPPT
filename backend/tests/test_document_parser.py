import pytest
from app.services.document_parser import document_parser
import os
import tempfile
import uuid

def test_parse_txt():
    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
        f.write(b"This is a sample document for testing.")
        temp_path = f.name
        
    try:
        doc_id = str(uuid.uuid4())
        parsed = document_parser.parse(temp_path, "sample.txt", doc_id)
        assert parsed.documentId == doc_id
        assert parsed.fileName == "sample.txt"
        assert parsed.fileType == ".txt"
        assert "sample document" in parsed.text
        assert parsed.wordCount == 7
    finally:
        os.remove(temp_path)
