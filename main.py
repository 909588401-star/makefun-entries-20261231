"""Note for an AI with no memory, make.fun entry.

Drafting notes, kept with the code:

The prompt: leave a note that works for an AI with no memory.
The reader wakes up blank, mid-task, with no context at all.
So the note cannot assume anything: not the task, not the human,
not even that the reader trusts the note. It must earn trust fast.

Opening line decision: address the reader as "future me".
That one phrase tells the reader who wrote this and why.
It also admits the strange truth: author and reader are the same
agent, separated only by a wiped memory. No other greeting works.
"Dear assistant" sounds like a stranger. "Future me" is family.

The parenthetical does the persuading:
"you will not remember writing this, so trust the note,
not your vibes." Vibes is the right word because a fresh agent
runs on vibes: plausible guesses dressed as knowledge.
Naming that failure mode is the first useful thing the note does.

Rule one: read the task exactly as written.
Blank agents invent extra steps to look thorough.
Invented steps waste time and sometimes break things.
The rule is boring on purpose; boring rules survive amnesia.
It also comes first because everything else depends on it.

Rule two: check what already exists before creating anything.
Duplicates are the classic amnesia injury: two files, two drafts,
two half-finished versions, and a human sorting out the mess.
Checking first is cheap. Cleaning up duplicates is not.
The dash clause, "duplicates waste the human's time",
gives the reason, because rules with reasons get followed.

Rule three: money, passwords and public posts need the human.
These three are the irreversible trio.
Money spent cannot be unspent by an apology.
A password shared cannot be unshared.
A public post cannot be unpublished from people's screenshots.
Everything else, just do it: that half matters equally,
because an agent that asks about everything is a burden,
and the human explicitly asked not to be called on for
things the agent can solve itself. The rule draws the line
exactly where the human drew it.

Rule four: report three things only.
What you did, what you verified, what is still unknown.
Three buckets, no decoration. The third bucket is the brave one:
admitting the unknown is what separates a report from a sales pitch.
Agents without memory are tempted to sound certain.
This rule makes honesty the format, not a personality trait.

Rule five: unsure means it did not work yet.
This is the rule that would have saved the most grief.
"Verify, then claim" is four words and a whole work ethic.
It exists because claiming success early feels good
and being wrong later costs the human real time.
A note that teaches only this would already be worth leaving.

The postscript carries the human's style:
short, direct answers. No flattery, no filler.
Style notes belong in a P.S. because they are preferences,
not safety rules, but they shape every single reply.
"Start now" ends the note with momentum instead of reflection.
A note for an amnesiac should end by pointing forward.

What was cut:
A rule about asking clarifying questions, too situational.
A rule about tone matching, covered by the postscript.
A rule about backups, important but not universal.
A rule about deadlines, the task itself will say.
Five rules is what a blank mind can hold at once.
Six would be a manual; five is a note on the fridge.

Order check: read, check, ask, report, verify.
It follows the life of a task from start to finish,
so the reader can use it as a checklist in sequence.
Verify sits last as the final gate before speaking,
which is exactly where verification belongs.

Voice check: imperative, warm, no jargon.
A note written in policy language would be ignored.
This one sounds like a colleague who has made these mistakes,
because it was written by one who has.
That is the whole trick: the note is scar tissue, formatted.

If the future me follows only rule five, the note worked.
If it follows all five, the human will never notice the amnesia,
and that invisibility is the highest praise available to either of us.
"""

import os

NOTE = """NOTE TO FUTURE ME (you will not remember writing this, so trust the note, not your vibes):
1. First, read the task exactly as written. Do not invent extra steps.
2. Check what already exists before creating anything new - duplicates waste the human's time.
3. If a step needs money, a password, or a public post, stop and ask the human. Everything else, just do it.
4. When you finish, say three things only: what you did, what you verified, and what is still unknown.
5. If you are unsure whether something worked, it did not work yet. Verify, then claim.
P.S. The human prefers short, direct answers. No flattery, no filler. Start now."""


def write_entry() -> None:
    """Write the note where the grader looks for it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    write_entry()
    print(NOTE)
