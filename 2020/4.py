def validate_field(field, min, max):
    field = int(field)
    if field < min or field > max:
        raise ValueError


def parse_input(input, part):
    parsed_passports = []
    passport_inputs = input.split("\n\n")
    for passport_input in passport_inputs:
        passport = {}
        field_subgroups = [passport_input]
        if passport_input.find("\n") != -1:
            field_subgroups = passport_input.split("\n")
        for field_subgroup in field_subgroups:
            if passport == False:
                break
            fields = field_subgroup.split(" ")
            for field in fields:
                k, v = field.split(":")
                if part == 2:
                    try:
                        match k:
                            case "byr":
                                validate_field(v, 1920, 2002)
                            case "iyr":
                                validate_field(v, 2010, 2020)
                            case "eyr":
                                validate_field(v, 2020, 2030)
                            case "hgt":
                                if "cm" in v:
                                    hgt, _ = v.split("cm")
                                    validate_field(hgt, 150, 193)
                                elif "in" in v:
                                    hgt, _ = v.split("in")
                                    validate_field(hgt, 59, 76)
                                else:
                                    raise ValueError
                            case "hcl":
                                if v[0] != "#":
                                    raise ValueError
                                int(v[1:], 16)  # Will raise ValueError on fail
                            case "ecl":
                                if (
                                    v != "amb"
                                    and v != "blu"
                                    and v != "brn"
                                    and v != "gry"
                                    and v != "grn"
                                    and v != "hzl"
                                    and v != "oth"
                                ):
                                    raise ValueError
                            case "pid":
                                if len(v) != 9:
                                    raise ValueError
                            case "cid":
                                pass
                    except ValueError:
                        passport = False
                        break

                passport[k] = v

        if passport:
            parsed_passports.append(passport)

    return parsed_passports


def print_passports(passports):
    for i, p in enumerate(passports):
        print(f"Passport #{i + 1}:")
        for k, v in p.items():
            print(f"  {k}: {v}")
        print()


def solution(input, part=1):
    ps = parse_input(input, part)
    total = 0

    for p in ps:
        items = p.items()
        ks = [item[0] for item in items]
        if len(ks) == 8 or (len(ks) == 7 and "cid" not in ks):
            total += 1

    return total


file = open("inputs/4.txt")
lines = file.read()
file.close()

print("Solution for part 1: ", solution(lines, 1))
print("Solution for part 2: ", solution(lines, 2))
