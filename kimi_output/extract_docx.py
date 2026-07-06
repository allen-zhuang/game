import xml.etree.ElementTree as ET
import re

def extract_text_from_xml(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    
    paragraphs = []
    current_paragraph = []
    
    for child in root.iter():
        if child.tag.endswith('}p'):
            if current_paragraph:
                paragraphs.append(''.join(current_paragraph))
                current_paragraph = []
        elif child.tag.endswith('}t'):
            text = child.text or ''
            current_paragraph.append(text)
    
    if current_paragraph:
        paragraphs.append(''.join(current_paragraph))
    
    return paragraphs

def clean_text(paragraphs):
    cleaned = []
    for p in paragraphs:
        p = p.strip()
        if p:
            p = re.sub(r'\s+', ' ', p)
            cleaned.append(p)
    return cleaned

def save_as_markdown(paragraphs, output_path):
    with open(output_path, 'w', encoding='utf-8') as f:
        for p in paragraphs:
            if len(p) < 20 and p.isupper():
                f.write(f'## {p}\n\n')
            elif len(p) < 30 and p[0].isupper():
                f.write(f'### {p}\n\n')
            else:
                f.write(f'{p}\n\n')

if __name__ == '__main__':
    xml_path = 'temp_docx/word/document.xml'
    output_path = 'indie_game_career_plan.md'
    
    paragraphs = extract_text_from_xml(xml_path)
    cleaned = clean_text(paragraphs)
    save_as_markdown(cleaned, output_path)
    
    print(f'Successfully extracted {len(cleaned)} paragraphs')
    print(f'Saved to {output_path}')
