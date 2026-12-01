import os

RECIPE = """One Pack, One Seriously Upgraded Bowl

Broth boost: 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chili crisp, 1 tsp peanut butter, mixed in.
Protein: 100 g thin-sliced pork or tofu.
Vegetables: 1 spring onion, sliced; 30 g spinach.
Egg: 1 soft-boiled egg, 6.5 minutes.
Toppings: 1 tsp toasted sesame seeds, 1/2 sheet nori.

Cook: boil 500 ml water on high heat. Add noodles, cook 2 minutes, stirring once. Add pork and spinach, cook 1 minute more on medium-high. Stir in the broth boost, simmer 30 seconds. Bowl it up; top with the halved egg, spring onion, sesame and nori.

Variations: (1) Spicy miso - use 1 tbsp miso instead of peanut butter, extra chili crisp. (2) Lemongrass chicken - swap pork for 100 g shredded chicken, squeeze of lime.

Tips: (1) Cook noodles slightly under - they firm up in the hot broth. (2) Stir the boost in off the boil to keep the sesame aroma. (3) Eat within 5 minutes so the broth stays rich and noodles stay firm.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
