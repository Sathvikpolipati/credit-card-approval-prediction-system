import zipfile
import re
import os

def extract_text_from_docx(docx_path, output_txt_path):
    print(f"Opening docx: {docx_path}")
    if not os.path.exists(docx_path):
        print("Docx file does not exist!")
        return
        
    try:
        # Try importing python-docx first
        import docx
        doc = docx.Document(docx_path)
        fullText = []
        for para in doc.paragraphs:
            fullText.append(para.text)
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text for cell in row.cells]
                fullText.append(" | ".join(row_text))
        text = '\n'.join(fullText)
        with open(output_txt_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print("Extracted text successfully using python-docx")
        return
    except ImportError:
        print("python-docx not installed, using zipfile fallback...")
        
    try:
        # Zipfile fallback
        with zipfile.ZipFile(docx_path) as z:
            xml_content = z.read('word/document.xml')
            
        # Extract text from XML
        # Remove tags using regex
        text_parts = re.findall(r'<w:t.*?>(.*?)</w:t>', xml_content.decode('utf-8'))
        text = "".join(text_parts)
        
        # XML tags cleanup and formatting
        # Let's write raw xml content first to see, or clean it up.
        # Actually, let's parse it properly with xml parser if possible, or just strip tags.
        import xml.etree.ElementTree as ET
        
        # Word document namespace
        namespaces = {
            'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
        }
        
        with zipfile.ZipFile(docx_path) as z:
            tree = ET.fromstring(z.read('word/document.xml'))
            
        paragraphs = []
        for paragraph in tree.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
            texts = [node.text for node in paragraph.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if node.text]
            if texts:
                paragraphs.append("".join(texts))
                
        text = "\n".join(paragraphs)
        with open(output_txt_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print("Extracted text successfully using zipfile xml parsing")
    except Exception as e:
        print(f"Error extracting text: {e}")

if __name__ == "__main__":
    extract_text_from_docx("Credit Card Approval Prediction.docx", "scratch/docx_content.txt")
