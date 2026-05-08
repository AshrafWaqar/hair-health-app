class HairRecommender:
    def generate(self, analysis: dict) -> dict:
        diet = [
            "Eat protein-rich foods such as eggs, lentils, beans, fish, or chicken.",
            "Drink enough water daily to support scalp hydration.",
            "Add nuts, fruits, vegetables, and whole grains to your daily diet.",
            "Increase omega-3 foods such as flaxseed, walnuts, chia seeds, or salmon.",
            "Add zinc-rich foods such as pumpkin seeds, chickpeas, and lentils."
        ]

        lifestyle = [
            "Avoid excessive heat styling such as straighteners and blow dryers.",
            "Massage your scalp gently for 5 minutes daily.",
            "Use a silk pillowcase to reduce hair friction.",
            "Wash pillowcases twice weekly.",
            "Avoid tight hairstyles that pull on the scalp."
        ]

        products = [
            "Use a mild sulfate-free shampoo.",
            "Use conditioner after every wash.",
            "Apply a nourishing hair mask once weekly.",
            "Use anti-dandruff shampoo with zinc pyrithione or ketoconazole if flakes are visible.",
            "Use a deep conditioning mask with shea butter or argan oil for dry hair."
        ]

        return {
            "diet": diet,
            "lifestyle": lifestyle,
            "products": products
        }