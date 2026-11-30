# Support these units: "packets" (packets available), "grams" (grams
# total), "area" (covers X square meters). For any other unit, print
# only "Unknown unit type" with no other information on the line.

def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    unit = unit.lower()
    seed_type = seed_type.capitalize()
    
    if unit == "packets":
        print(f"{seed_type} seeds: {quantity} packets available")

    elif unit == "grams":
        print(f"{seed_type} seeds: {quantity} grams total")

    elif unit == "area":
        print(f"{seed_type} seeds: covers {quantity} square meters")

    else:
        print("Unknown unit type")

if __name__ == "__main__":
    ft_seed_inventory("tomato", 15, "packets")
    ft_seed_inventory("carrot", 8, "grams")
    ft_seed_inventory("lettuce", 12, "area")
