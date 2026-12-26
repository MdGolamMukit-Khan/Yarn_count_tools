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


def to_tex(system, count):
    if count <= 0:
        raise ValueError("Count must be greater than zero.")
    if system in DIRECT:
        return DIRECT[system] * count
    else:
        return INDIRECT[system] / count


def from_tex(system, tex):
    if system in DIRECT:
        return tex / DIRECT[system]
    else:
        return INDIRECT[system] / tex


def convert(count, from_system, to_system):
    tex = to_tex(from_system, count)
    return from_tex(to_system, tex)


def show_menu():
    number = 1
    print("\nDirect")
    for name in DIRECT:
        print(f"  {number}. {name}")
        number += 1
    print("\nIndirect")
    for name in INDIRECT:
        print(f"  {number}. {name}")
        number += 1


def show_group(title, group, tex, skip):
    print("\n" + title)
    for name in group:
        if name != skip:
            value = from_tex(name, tex)
            print(f"  {name:<28}{value:>12.3f}")


def main():
    while True:
        show_menu()
        choice = input("\nChoice: ").strip()
        if choice == "":
            break
        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(SYSTEMS):
            print("Invalid choice.")
            continue

        system = SYSTEMS[int(choice) - 1]
        try:
            count = float(input(f"Count in {system}: "))
            tex = to_tex(system, count)
        except ValueError:
            print("Enter a positive number.")
            continue

        print(f"\n{count:g} {system} =")
        show_group("Direct", DIRECT, tex, system)
        show_group("Indirect", INDIRECT, tex, system)


if __name__ == "__main__":
    main()
