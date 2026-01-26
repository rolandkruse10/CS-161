compressed_text_size = int(input("Enter compressed text size: "))
dictionary_size = int(input("Enter dictionary size: "))
original_size = int(input("Enter original text size: "))
precent_of_compression = 1 - (compressed_text_size + dictionary_size) / original_size
print(f"Percent of compression: {precent_of_compression}")