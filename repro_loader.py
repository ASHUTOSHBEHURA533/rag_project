from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

p = Path(r"C:/Users/behur/Downloads/MS-Dhoni-Biography.docx.pdf")
print('exists', p.exists())
print('is_file', p.is_file())
print('suffix', p.suffix)
loader = PyPDFLoader(str(p))
print('loader created:', loader)
docs = loader.load()
print('loaded', len(docs))