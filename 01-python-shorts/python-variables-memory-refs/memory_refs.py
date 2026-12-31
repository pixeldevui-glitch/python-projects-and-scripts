"""Variables & Memory References (Labels vs Boxes) - PixelDev UI (Jan 3 Morning)."""

a = [1, 2, 3]
print(f"a = {a}, id(a) = {id(a)}")

# Alias: b points to the exact same heap list object
b = a
print(f"a is b -> {a is b} (id(b) = {id(b)})")

b.append(99)
print(f"After b.append(99): a = {a}, b = {b}")

# Shallow copy allocates a brand-new list object in memory
c = a.copy()
print(f"a is c -> {a is c} (id(c) = {id(c)})")

c.append(7)
print(f"After c.append(7): a = {a} (stayed safe!), c = {c}")
