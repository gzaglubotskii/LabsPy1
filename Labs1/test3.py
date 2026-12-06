# TODO Найдите количество книг, которое можно разместить на дискете

disk_volume = 1.44 *( 1024 ** 2 )# bytes

book = {
    'pages':100,
    'str_on_page':50,
    'symbol_per_str':25,
    'symbol_weight':4,
}

book_volume = book['pages'] * book['str_on_page'] * book['symbol_per_str'] * book['symbol_weight'] # вес одной книги

disk_book = disk_volume // book_volume

print("Количество книг, помещающихся на дискету:", round(disk_book))


