def profile(name, course="BCA"):
    print(f"{name} studies {course}.")


profile("Asha", "BCA")                   # Positional
profile(course="BSc", name="Dev")        # Keyword
profile("Mira")                          # Default course
