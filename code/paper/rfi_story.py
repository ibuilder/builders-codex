# rfi_story.py - does this RFI tell the whole story? If not, it says what to go find out
NEEDS = {"who": "who's asking, and whose work stops", "what": "what you see, and what the drawing says",
         "where": "sheet, detail, grid line and floor", "when": "the day you need the answer",
         "why": "what it holds up if nobody answers", "given": "what you measured or read, and where",
         "assumed": "what you're taking for granted", "ask": "one question", "suggest": "how you'd fix it"}
def check(rfi):
    gaps = [f"{part}: {hint}" for part, hint in NEEDS.items() if not rfi.get(part)]
    if rfi.get("ask", "").count("?") > 1:
        gaps.append("ask: that's more than one question. Send two RFIs")
    return gaps
def story(r):
    return (f"{r['who']} At {r['where']}, {r['what']} We know: {r['given']} We're assuming: {r['assumed']} "
            f"{r['ask']} We suggest: {r['suggest']} We need to hear by {r['when']}, because {r['why']}")
first_try = {"what": "Duct hits beam.", "ask": "Please advise?"}
better = {"who": "Our sheet metal foreman is asking, and the ceiling crew is behind him.",
          "where": "floor 3, grid C-4, sheets M-301 and S-203",
          "what": "the 24 by 12 duct runs through beam B12.",
          "given": "the beam's bottom is at 9 ft 2 in, measured today. The ceiling is drawn at 9 ft.",
          "assumed": "the beam can't be cut, and the duct has to carry the same air.",
          "ask": "Can we drop the duct 14 inches and lower the corridor ceiling to 8 ft?",
          "suggest": "yes. No other trade is in the way.",
          "when": "Tuesday, March 9", "why": "the ceiling grid starts there on the 11th."}
for name, rfi in (("First try", first_try), ("Second try", better)):
    gaps = check(rfi)
    print(f"{name}: {'ready to send' if not gaps else str(len(gaps)) + ' things missing'}")
    print("\n".join("  " + g for g in gaps) if gaps else story(rfi))
