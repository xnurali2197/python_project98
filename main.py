class SearchEngine:
    def __init__(self):
        self.index = {}

    def add_document(self, id, text):
        self.index[id] = text

    def remove_document(self, id):
        if id in self.index:
            del self.index[id]

    def search(self, query):
        results = []
        for id, text in self.index.items():
            if query in text:
                results.append((id, text))
        return results

    def get_index(self):
        return self.index

    def update_index(self, new_index):
        self.index = new_index

    def save_index(self, filename):
        with open(filename, 'w') as f:
            for id, text in self.index.items():
                f.write(f'{id}:{text}\n')

    def load_index(self, filename):
        self.index = {}
        with open(filename, 'r') as f:
            for line in f:
                id, text = line.strip().split(':')
                self.index[id] = text

    def get_document(self, id):
        return self.index.get(id)

    def update_document(self, id, new_text):
        if id in self.index:
            self.index[id] = new_text

class Document:
    def __init__(self, id, text):
        self.id = id
        self.text = text

class Query:
    def __init__(self, text):
        self.text = text

def main():
    search_engine = SearchEngine()
    document1 = Document('1', 'This is a sample document')
    document2 = Document('2', 'This is another sample document')
    search_engine.add_document(document1.id, document1.text)
    search_engine.add_document(document2.id, document2.text)
    query = Query('sample')
    results = search_engine.search(query.text)
    for id, text in results:
        print(f'Document {id}: {text}')
    search_engine.save_index('index.txt')
    search_engine.load_index('index.txt')
    print(search_engine.get_index())

if __name__ == '__main__':
    main()