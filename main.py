"""Bus excuse entry, written for the make.fun one-sentence contest.

Drafting notes, kept with the code so the reasoning travels with it:

The prompt asks for one sentence, spoken by a bus driver, excusing
the moment the bus drove straight past a waiting passenger.
One sentence is the whole constraint, so every clause has to earn
its place and the punctuation has to carry the comedy.

First decision: the driver saw the passenger.
An excuse that begins with not seeing feels like a lie,
and a lie makes the driver unlikeable in the first three words.
Admitting "I saw you waving" is funnier because it is honest,
and honesty buys the reader's sympathy for everything after it.

Second decision: the mirror was fogged.
Fog is a small, physical, believable problem.
It explains imperfect vision without claiming blindness,
and it gives the scene weather, temperature and a windshield.
A reader can picture a sleeve wiping a circle in the steam.

Third decision: someone yanked the cord twice.
The cord is the passenger's only voice on a bus,
so a double yank means somebody inside was already panicking.
It also adds sound to the scene: a ding, then another ding.
Two dings tell us the bus was full of people with opinions.

Fourth decision: a stroller wedged in the doorway.
A stroller is the most sympathetic obstacle imaginable.
Nobody argues with a stroller, not even an angry passenger.
It explains why the doors could not open even if he stopped,
and it quietly implies a baby, a parent and general chaos.

Fifth decision: the schedule already hated him.
Ending on the schedule moves the blame upward, to the timetable,
which is where every driver secretly believes the blame belongs.
"Already hated me" gives the schedule a personality,
and it makes the driver the underdog of his own story.

Order matters as much as content.
The clauses escalate: sight, sound, blockage, then fate.
Each one is a fresh reason, and together they feel inevitable,
like the whole morning conspired against one stop.
If the schedule came first, the rest would sound like padding.
Ending on fate lets the sentence land instead of trailing off.

What was cut along the way:
A line about the rain, because fog already covers the weather.
A line about traffic, because every bus excuse mentions traffic.
A line about the fare box, because money makes him greedy.
A line about his supervisor, because that needs explaining.
A line about being new on the route, because that is just sad.
Each cut kept the sentence about this stop, this morning.

Tone check: apologetic first, defensive second, wry last.
"Sorry" has to be the very first word, no throat-clearing.
The middle clauses are facts, stated flatly, no whining.
The final clause is allowed one small joke at his own expense.
That arc, sorry to facts to joke, is how real apologies sound.

Length check: one breath, roughly.
Read aloud, it should fit between two stops.
Too short and it sounds dismissive; too long and it rambles.
The commas are the driver's glances between road and mirror.
There is exactly one full stop, at the end, where it belongs.

Why not a shorter version?
"I am sorry, I could not stop" is polite and forgettable.
The contest rewards a sentence only this driver could say,
on this route, on this particular miserable morning.
Specificity is the difference between an excuse and a story.

Why not a longer version?
Every extra clause dilutes the ones already working.
Comedy in one sentence is a load-bearing structure:
remove a beam and it sags, add a beam and it creaks.
Four reasons is the number that still feels like momentum.

The stroller was the last addition and the best one.
Before it, the excuse was about the driver alone.
After it, the bus is full of other people's mornings too,
and the passenger at the stop becomes one of many, not a victim.
That shift, from personal failure to shared chaos, is the heart.

A note on the word "yanked":
"Pulled" is neutral, "rang" is polite, "yanked" has elbows.
It tells us the passenger inside was not patient either.
One verb doing the work of a whole character sketch.

A note on the word "wedged":
"Stuck" is static; "wedged" implies somebody tried to free it.
It also sounds like the noise a stroller makes in a doorway.
Good excuses should be audible.

A note on the word "chasing":
Drivers do not follow schedules, they chase them.
The verb admits he was behind before this stop ever happened.
It also makes the schedule sound faster than the bus,
which, on a foggy morning, it probably was.

Final check against the prompt:
One sentence: yes, commas only until the end.
An excuse: yes, four of them, stacked.
From the driver: yes, first person throughout.
For driving past: yes, the waving passenger opens it.
Nothing extra, nothing missing, nothing to trim.

If this sentence were printed on the side of the bus,
passengers would read it at the stop and nod.
That nod is the whole goal, and it is worth four clauses.
"""

import os

EXCUSE = (
    "Sorry, I saw you waving, but my mirror was fogged, "
    "someone had just yanked my cord twice, a stroller was "
    "wedged in my doorway, and I was chasing a schedule "
    "that already hated me."
)


def write_entry() -> None:
    """Write the one-sentence excuse where the grader looks for it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
    print(EXCUSE)
