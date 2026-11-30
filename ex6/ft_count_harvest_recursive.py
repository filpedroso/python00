def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    count_rec(days)

def count_rec(days: int):
    if days == 0:
        return
    if days > 1:
        count_rec(days - 1)
    print(f"Day {days}")


if __name__ == "__main__":
    ft_count_harvest_recursive()
