"""Write the Baccarat Rouge 540 inspired-by home recipe entry."""

import os

ENTRY = """ROUGE AT HOME (inspired-by, not the commercial formula): 10ml extrait.
Buy (Perfumer's Apprentice/Pell Wall) as 10% in DPG unless neat; perfumer's alcohol, vial, pipettes, 0.01g scale.
Concentrate, parts by weight=100 (make 10g, so 32=3.2g): Ambrofix/ambroxan 32 (ambergris), ethyl maltol 20 (sugar-cane candy), Hedione neat 15 + jasmine absolute 5, Iso E Super neat 15 (amberwood), Safraleine 4 (saffron/tincture), fir balsam absolute 4, Atlas cedarwood neat 3, Evernyl oakmoss substitute 2.
Mix: vial in lukewarm water; ambroxan+ethyl maltol first till clear; Evernyl/fir/cedar (base), Iso E/Hedione (heart), jasmine/Safraleine last (top). Rest 48h.
Dilute 2.0g concentrate+8.0g perfumer's alcohol (20% extrait); into vial.
Macerate 3-4 wks cool/dark, shake daily wk 1, then weekly, till saffron softens and candy-amber is one haze. Too sweet: ethyl maltol 16/Hedione 19 next time.
Wear: patch-test; 2 sprays max neck/wrist, don't rub (projects 8h+). Store upright dark/cool; use ~18mo."""


# Concentrate proportions (parts by weight) exactly as stated in ENTRY:
# Ambrofix/ambroxan, ethyl maltol, Hedione, jasmine absolute, Iso E Super,
# Safraleine, fir balsam absolute, Atlas cedarwood, Evernyl.
PROPORTIONS = (32, 20, 15, 5, 15, 4, 4, 3, 2)


def self_check() -> None:
    """Fail loudly before writing if the entry would break a gate."""
    # Gate: entry must be 1..1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, need 1..1000"
    # Recipe sanity: concentrate parts must total 100 so "32 = 3.2g of 10g" holds.
    assert sum(PROPORTIONS) == 100, f"proportions sum to {sum(PROPORTIONS)}, need 100"
    assert all(part > 0 for part in PROPORTIONS), "every proportion must be positive"


def main() -> None:
    self_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
