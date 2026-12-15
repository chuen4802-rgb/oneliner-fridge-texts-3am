"""The Fridge Texts at 3AM - one-line entry.

Judge brief, in order: (1) a text from the fridge to its owner at 3am,
(2) genuinely funny, (3) relatable, (4) fresh angle, (5) tight.

Candidates drafted and scored (funny / relatable / fresh / tight, /5):
 1. "u up? your leftover chicken asked if you're ever coming back."
    3/3/2/4 - leftover-pleading is the obvious angle everyone will send.
 2. "you opened me, stared, closed me. foreplay, or are we just friends?"
    4/4/2/5 - stare-into-fridge is well-trodden; still a real laugh.
 3. "3am shredded cheese straight from the bag again. not judging. documenting."
    4/5/3/4 - very recognisable ritual, 'documenting' twist helps.
 4. "am I a fridge or a cold closet for condiments from 2019?"
    3/4/3/5 - relatable, but condiment-door jokes will flood the field.
 5. "you said 'just water.' the pie is missing. respect the lie, commit less."
    4/4/3/3 - funny, slightly wordy.
 6. "the light does turn off when you close me. stop checking. we're both pretending."
    3/3/2/3 - fridge-light gag, explicitly the stale one to avoid.
 7. "your yogurt expired Tuesday. it's Friday. it's not food now, it's a tenant."
    4/4/4/5 - fresh personification, tight.
 8. "you keep buying kale like we're people who eat kale. be serious."
    4/5/3/5 - aspirational-grocery truth, very relatable.
 9. "I contain three sauces, half a lemon, and your optimism about cooking."
    3/4/3/4 - list joke, polite smile more than laugh.
10. "someone ate the last dumpling and put the empty container back. I know who. sleep well."
    5/5/4/5 - fridge as silent witness to a household crime; the empty
    container put back is a betrayal everyone has discovered, and the
    dry menace of 'sleep well' is the laugh. No explaining itself.
11. "you ate cold pizza in my light like a raccoon with a mortgage."
    5/4/4/5 - strong image, but more narrator than needy appliance.
12. "the baking soda has absorbed smells since 2016. it's full. it has seen things."
    4/3/4/3 - fresh, but niche and a beat long.
13. "you whispered 'nothing to eat' in front of $80 of groceries. bold."
    4/5/3/5 - tight and true; 'nothing to eat' is a common premise though.
14. "I hum all night so you can sleep and you thank me by storing fish. FISH."
    4/3/4/4 - needy-appliance voice is right, relatability narrower.
15. "tomorrow you'll smell the milk, gag, and put it back anyway. our little tradition."
    4/5/4/5 - the smell-and-return ritual is universal; close runner-up.
16. "please stop opening me just to look. I'm not a dating app."
    3/4/2/5 - dating-app simile feels borrowed.

Winner: #10. It is unmistakably the fridge texting its owner (only the
fridge saw it happen), the crime is instantly recognisable, the witness /
blackmail angle is fresher than leftovers begging, and it lands in four
short beats without explaining the joke.
"""

import os

# Final polish: "back inside me" makes the sender unmistakably the fridge
# itself (criterion 1) and adds a faintly wounded, needy note.
ENTRY = (
    "hey. someone ate the last dumpling and put the empty container "
    "back inside me. I know who it was. sleep well."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
