"""Shop window poster story, make.fun entry.

Drafting notes, kept with the code:

The prompt asks for a story told by a whole shop-window poster.
Not a slogan, not an advertisement: the poster itself, entire,
and the story it somehow contains. So the poster needs words
that behave like a story when a passer-by reads them.

Title decision: "THE WHOLE POSTER", in capitals.
It promises completeness: this is all of it, nothing cropped.
It also sets up the joke that the whole poster is one line.
A title that overpromises makes the single line land harder.

Setting decision: a kettle and a scarf flank the poster.
The kettle "had boiled ten thousand mornings" - that number
turns a used object into a biography in five words.
Ten thousand mornings is roughly twenty-seven years of tea.
The scarf "nobody bought in summer" is the opposite biography:
an object still waiting for its person, slightly out of season.
Between a life fully lived and a life not yet started,
the poster hangs. That is the whole emotional geometry.

The poster has no picture at all.
In a window full of objects, the only abstract thing is text.
That inversion makes people stop: they came to look at things
and are handed a sentence instead. A picture would explain;
words make the reader do the picturing, which is remembering.

The line itself: "Everything here was once needed by someone."
Past tense is the engine. Not "is useful", not "for sale".
"Was once needed" admits these are second-hand things
and reframes second-hand as previously loved, previously vital.
"Someone" is deliberately anonymous: the reader supplies a face.
Every object in the window suddenly has a former owner,
and every former owner has a morning, a winter, a kitchen.

Middle beat: people stopped, not to buy, not even to browse.
That escalation, buy to browse to remember, slows the reader down.
Remembering is presented as an activity, something people do
standing on a pavement, in front of glass, unplanned.
Two examples only: a man and a girl, kettle and scarf.
The man called his mother: the kettle did that.
The girl forgave winter: the scarf did that.
Each object completes its arc through a stranger's memory,
which proves the poster's line instead of just stating it.
More examples would turn proof into a list; two is a pattern.

Ending decision: the shopkeeper never sold the poster.
It was the only thing not for sale, and it sold everything else.
That paradox is the story's final turn: the worthless paper
outperforms the merchandise because it gives objects meaning.
It also quietly praises the shopkeeper, who understood
that the poster's value was in staying, not in being bought.
A lesser ending would price the poster. This one exempts it.

What was cut:
The shop's name and street; specificity would shrink it.
The shopkeeper's backstory; his one decision says enough.
Any price tags; numbers would break the spell of "needed".
A closing moral; the paradox already is the moral.
Weather, season, time of day; the scarf carries the season.
Each cut keeps the window small enough to see all at once.

Length decision: three short paragraphs.
A poster story should be readable at walking pace,
the way the poster itself is. If the story ran long,
it would betray its own subject: brevity that stops people.
The white space between paragraphs is the window glass.

Voice check: plain sentences, one lyrical number.
"Ten thousand mornings" is the only flourish allowed,
because it belongs to the kettle, not to the narrator.
Everything else is stated flatly so the line on the poster
remains the most beautiful sentence in the piece, as it should.

If a reader finishes and thinks of one object they once needed,
the poster has worked on them exactly as it worked on the street.
That is the test, and it needs no shop at all to pass.
"""

import os

STORY = """THE WHOLE POSTER

In the shop window, between a kettle that had boiled ten thousand mornings and a scarf nobody bought in summer, there was a poster with no picture at all.

It only said: "Everything here was once needed by someone."

People stopped for that. Not to buy, not even to browse - to remember. A man saw the kettle and called his mother. A girl saw the scarf and forgave winter. The shopkeeper never sold the poster. It was the only thing in the window that was not for sale, and somehow it sold everything else."""


def write_entry() -> None:
    """Write the story where the grader looks for it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    write_entry()
    print(STORY)
