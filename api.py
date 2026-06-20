import nlpcloud

client = nlpcloud.Client("gpt-oss-120b", "3054f1dc6eafcadbd6d8da3e63e9efb3f5f51a54", gpu=True)

def ner(text):
    ner = client.entities(text)
    return ner