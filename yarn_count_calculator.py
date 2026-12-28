POUND = 453.59237
YARD = 0.9144


def tex_of_hank(yards):
    return POUND / (yards * YARD / 1000)


DIRECT = {
    "Tex": 1.0,
    "Denier (Den)": 1 / 9,
    "Jute (lb/spindle)": tex_of_hank(14400),
    "Mic (ug/inch)": 1 / 25.4,
}

INDIRECT = {
    "English cotton count (Ne)": tex_of_hank(840),
    "Metric count (Nm)": 1000.0,
    "Worsted count (Nw)": tex_of_hank(560),
    "Woolen count (Yorkshire)": tex_of_hank(256),
}

SYSTEMS = list(DIRECT) + list(INDIRECT)

LENGTH = {"mm": 0.001, "inch": 0.0254, "m": 1.0, "yd": 0.9144, "km": 1000.0}
WEIGHT = {"mg": 0.001, "grain": 0.06479891, "g": 1.0,
          "oz": 28.349523, "lb": 453.59237, "kg": 1000.0}


def to_tex(system, count):
    if system in DIRECT:
        return DIRECT[system] * count
    else:
        return INDIRECT[system] / count


def from_tex(system, tex):
    if system in DIRECT:
        return tex / DIRECT[system]
    else:
        return INDIRECT[system] / tex


def find_count(system, length_m, weight_g):
    tex = weight_g / (length_m / 1000)
    return from_tex(system, tex)


def find_weight(system, count, length_m):
    tex = to_tex(system, count)
    return tex * length_m / 1000


def find_length(system, count, weight_g):
    tex = to_tex(system, count)
    return weight_g / tex * 1000


def choose(title, names):
    for number, name in enumerate(names, start=1):
        print(f"  {number}. {name}")
    return names[int(input(f"{title}: ")) - 1]


def ask_number(prompt):
    text = input(prompt).strip()
    if text == "":
        return None
    return float(text)


def main():
    try:
        system = choose("Count system", SYSTEMS)
        length_unit = choose("Length unit", list(LENGTH))
        weight_unit = choose("Weight unit", list(WEIGHT))

        print("\nFill two values and leave one blank.")
        count = ask_number(f"Count ({system}): ")
        length = ask_number(f"Length ({length_unit}): ")
        weight = ask_number(f"Weight ({weight_unit}): ")
    except (ValueError, IndexError):
        print("Invalid input.")
        return

    filled = 0
    for value in (count, length, weight):
        if value is not None:
            filled += 1
            if value <= 0:
                print("Values must be greater than zero.")
                return
    if filled != 2:
        print("Please fill exactly two values.")
        return

    if count is None:
        result = find_count(system, length * LENGTH[length_unit],
                            weight * WEIGHT[weight_unit])
        print(f"\nCount = {result:.4f} {system}")
    elif weight is None:
        grams = find_weight(system, count, length * LENGTH[length_unit])
        print(f"\nWeight = {grams / WEIGHT[weight_unit]:.4f} {weight_unit}")
    else:
        metres = find_length(system, count, weight * WEIGHT[weight_unit])
        print(f"\nLength = {metres / LENGTH[length_unit]:.4f} {length_unit}")


if __name__ == "__main__":
    main()
