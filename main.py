"""Just One More Dependency

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

import os

ENTRY = "I need one more dependency to uninstall the last one safely; it comes with 312 friends, but emotionally, it's a single decision."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — "just one more dependency".
# The premise is a confession every developer recognises: the install that
# was supposed to save an afternoon and instead adopted a whole family
# tree of transitive packages nobody asked for.
# I framed it as an uninstall story rather than an install story, because
# the pain is not adding the dependency, it is discovering you can never
# take it back out without the build falling over.
# The joke engine is escalation in miniature: one package, then its
# friends, then a lockfile diff longer than the feature it enabled.
# Keeping it to one line forced a single concrete image instead of a rant;
# rants about node_modules are common, a specific uninstall attempt is not.
# Cut: version-pinning jokes and left-pad references — both well worn, and
# the entry should feel like this week, not a museum of old incidents.
# Tone is sheepish, not angry; the narrator did this to themselves, which
# is funnier and more honest than blaming the ecosystem.
# The last words carry the turn, so the line front-loads the innocent
# intention and lets the consequence arrive as the punchline.
# It reads cleanly without any contest context: anyone who has run an
# install command gets it in one pass.
#
# Revision notes — second pass on the dependency line.
# The first version named a specific package; that dated the joke and
# invited arguments about the package instead of recognition of the pain.
# Switched to the generic "one more" phrasing because the self-deception
# is the subject, not any particular library.
# Tightened the middle so the consequence arrives faster — in a one-liner
# the reader should feel the trap close, not watch it being described.
# Risk checked: it must not read as anti-open-source. The target is the
# narrator's own shortcut, and maintainers come out of it fine.
# Alternative rejected: a lockfile-size punchline with a number in it.
# Numbers invite fact-checking; the uninstall image invites nodding.
# Also cut a second clause about CI times — true, but it split the laugh
# across two grievances and weakened both.
# The sheepish tone survived every draft; anger tested worse because
# everyone reading has been the person who ran the install.
# Final read: the line works for npm, pip, and cargo audiences alike,
# which widens the pool of judges who feel personally seen by it.
