import csv

def get_books(path):
    data = []
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter='|')
        next(reader)
        for row in reader:
            isbn = row[0]
            title = row[1]
            author = row[2]
            quantity = int(row[3])
            price = float(row[4])
            data.append([isbn, title, author, quantity, price])
    return data
#print(get_books('books.csv'))

def filtered_books(data, word):
    result = []
    for isbn, title, author, qty, price in data:
        if word.lower() in title.lower():
            result.append([isbn, title + ", " + author, qty, price])
    return result
#print(filtered_books(get_books('books.csv'), 'python'))

def calculate_total_price(data):
    result = []   
    for book in data:      
        isbn = book[0]
        quantity = book[3]
        price = book[4]
        total = quantity * price
        result.append((isbn, total))
    return result

#print(calculate_total_price(get_books('books.csv')))
