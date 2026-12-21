import docx, sys
from docx.document import Document
def it(d):
    body=d.element.body
    for el in body.iter():
        if el.tag.endswith('}t'): yield el.text or ''
d=docx.Document(sys.argv[1]); print(' '.join(it(d)))
