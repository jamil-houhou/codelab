def set_mark(mark):
    if mark < 0 or mark > 20:
        raise ValueError("Mark must be between 0 and 20")
    return mark

for m in [15, 25]:
    try:
        print("Saved:", set_mark(m))
    except ValueError as e:
        print("Error:", e)
