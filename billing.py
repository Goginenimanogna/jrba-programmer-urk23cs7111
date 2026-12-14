# AI-assisted (ChatGPT), checked by me.
def round_up_kg(weight_kg):
    kg = int(weight_kg)
    if weight_kg > kg:
        kg += 1
    return max(kg, 1)