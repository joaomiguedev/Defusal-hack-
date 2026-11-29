def on(wires):
    n = len(wires)

    if n < 3 or n > 6: return "Invalid number of wires!"

    if n == 3:
        if any(wires.count(c) == 2 for c in set(wires)): return [2]
        elif "yellow" in wires: return [1]
        elif "black" in wires: return [1, 2]
        else: return [3]

    elif n in (4, 5):
        if wires.count("black") == 2: return [1, n]
        elif wires[-1] == "white": return [n - 1]
        elif "green" in wires: return [i + 1 for i, c in enumerate(wires)if c == "green"]
        else: return [3]

    elif n == 6:
        if any(wires.count(c) == 3 for c in set(wires)): return [1, 2]
        elif wires[2] in ("blue", "red"): return [3]
        elif wires[4] != "white": return [6]
        elif "yellow" in wires: return [3, 5]
        else: return [4]

#print(on(['red', 'blue', 'yellow']))