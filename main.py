import os

ENTRY = "Sauvage at Home (inspired-by, not Dior's formula). Weigh 10g (0.01g scale): Top 34% - Calabrian bergamot FCF oil 3.4g. Heart 37.5% - lavender oil 2.4g, Sichuan pepper oil 1.2g, star anise oil 0.15g (~3 drops). Base 28.5% - ambroxan 2.2g, vanilla absolute 0.65g. Wear: bergamot 0min, pepper-lavender 15m, ambroxan-vanilla 60m-6h+. Warm 20g perfumer's alcohol in water bath; dissolve ambroxan, stir in vanilla, then heart oils, bergamot last. Rest sealed 7d dark. Add other 20g (40 in all): 50g at 20% EDP. Macerate 28 days dark, shake daily the first week, then each 3 days; day 7 blotter-check: too sharp, add 0.3g lavender + 1.2g alcohol (still 20%), rest 3 days, finish macerating; too sweet, halve anise next batch. Chill overnight, coffee-filter, rest 48h. Safety: patch-test elbow 24h; alcohol is flammable - no flames or direct heat, work ventilated; FCF bergamot avoids sun-reactive furocoumarins; anise 0.3%, under IFRA cat-4; store in amber, dark, from kids; keep off eyes and broken skin."


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
