class OCRService:
    def extract_text(self, file_bytes: bytes) -> str:
        # Stub - integrate with Tesseract or cloud OCR
        return file_bytes.decode('utf-8', errors='ignore')

ocr_service = OCRService()
