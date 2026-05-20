
def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            salaries = [float(line.strip().split(",")[1]) for line in file]
    except FileNotFoundError:
        return (0, 0)
    
    if not salaries:
        return (0, 0)

    total = sum(salaries)
    average = total / len(salaries)

    return (total, average)

total, average = total_salary("salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
