def get_word_count(text):
     split_text = text.split()
     word_count = len(split_text)
     return word_count

def count_characters(text):
     characters = {}
     for ch in text:
          l_character = ch.lower()
          if l_character not in characters:
               characters[l_character] = 1
          else:
               characters[l_character] += 1
     return characters

def sort_on_char_count(item):
     return item["num"]

def sort_characters(counts):
     result = []
     for letter, count in counts.items():
          result.append({"char": letter, "num": count})
     result.sort(key=sort_on_char_count, reverse=True)
     return result
