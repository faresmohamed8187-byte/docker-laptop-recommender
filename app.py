NAME = "Fares Mohamed Hussein"
STUDENT_ID = "220250046"
DOCKER_HUB_USERNAME = "faresmohamedhussein"

LAPTOPS = [
    {"id": 1, "name": "Laptop A", "price": 500, "ram": 8, "storage": 256, "weight": 1.5, "type": "Office"},
    {"id": 2, "name": "Laptop B", "price": 800, "ram": 16, "storage": 512, "weight": 2.0, "type": "Gaming"},
    {"id": 3, "name": "Laptop C", "price": 1200, "ram": 32, "storage": 1024, "weight": 2.5, "type": "Gaming"},
    {"id": 4, "name": "Laptop D", "price": 650, "ram": 16, "storage": 512, "weight": 1.3, "type": "Office"},
    {"id": 5, "name": "Laptop E", "price": 400, "ram": 8, "storage": 128, "weight": 1.8, "type": "Student"},
    {"id": 6, "name": "Laptop F", "price": 950, "ram": 16, "storage": 1024, "weight": 1.4, "type": "Office"},
]

WEIGHTS = {"budget": 0.19106645, "ram": 0.03773312, "storage": 0.25308616,
           "weight": 0.19764286, "type": 0.32047142}

def numeric_similarity(value, requirement):
    if max(value, requirement) == 0:
        return 1.0
    return min(value, requirement) / max(value, requirement)

def calculate_similarity(laptop, requirements):
    scores = {
        "budget": numeric_similarity(laptop["price"], requirements["budget"]),
        "ram": numeric_similarity(laptop["ram"], requirements["ram"]),
        "storage": numeric_similarity(laptop["storage"], requirements["storage"]),
        "weight": numeric_similarity(laptop["weight"], requirements["weight"]),
        "type": 1.0 if laptop["type"].lower() == requirements["type"].lower() else 0.0,
    }
    return sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)

def main():
    print(f"Name: {NAME}")
    print(f"ID: {STUDENT_ID}")
    print(f"Docker Hub: {DOCKER_HUB_USERNAME}")
    budget = float(input("Budget (USD): "))
    ram = float(input("RAM (GB): "))
    storage = float(input("Storage (GB): "))
    max_weight = float(input("Max weight (kg): "))
    laptop_type = input("Type (Gaming/Office/Student): ").strip()
    requirements = {"budget": budget, "ram": ram, "storage": storage,
                    "weight": max_weight, "type": laptop_type}
    ranked = [(calculate_similarity(l, requirements), l) for l in LAPTOPS]
    ranked.sort(key=lambda x: x[0], reverse=True)
    print("\nTop 3 recommendations:")
    for rank, (score, laptop) in enumerate(ranked[:3], 1):
        print(f"{rank}. {laptop['name']} - similarity {score:.2f}")

if __name__ == "__main__":
    main()
