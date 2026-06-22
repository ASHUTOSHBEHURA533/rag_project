import importlib.util
import sys
names=['langchain','langchain.document_loaders','langchain.text_splitters','langchain.vectorstores']
print('venv python:', sys.executable)
for n in names:
    print(n+':', importlib.util.find_spec(n))
