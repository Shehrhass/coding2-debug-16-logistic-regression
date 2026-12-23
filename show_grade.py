"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "e1deb1c25166bb837c3bb3b6eee7f58d"
GRADE_HASH = "d0c83767700d6b7baed10a774fc306e7869e6c8dc82aa5ea7e6a8efb87677ae4"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
