
def get_cats_info(path):
    try:
        cats = []
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cat_line = line.strip().split(",")
                if len(cat_line) == 3:
                    cats.append({
                        "id": cat_line[0],
                        "name": cat_line[1],
                        "age": cat_line[2]
                    })
    except FileNotFoundError:
        return []
    
    return cats

cats_info = get_cats_info("cats_file.txt")
print(cats_info)
