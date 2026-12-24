# Every riwāyah from Ḥafṣ, by rules

The twenty riwāyāt written as what they change in Ḥafṣ, in the way
[qiraat-ayah-map](https://github.com/quran-ws/qiraat-ayah-map) writes the āyah
counts: one reference, and only the disputed points.

| file | what it holds |
|---|---|
| `rules.json` | the general rules (uṣūl and repeated words), written by hand: who reads by the rule, the pattern, and the verses of the Shāṭibiyyah and the Durrah that state it, with its exceptions and its khilaf where the verses have them |
| `points.json` | every word the rules do not give (farsh, and exceptions to a rule), generated: the word in Ḥafṣ, its word-index numbers, and who reads it how |
| `point-verses.json` | the verses of the two poems behind each point, reader by reader, with what each verse does for the reading |

A point wins over the rules. A qirāʾah's name stands for both of its rāwīs, and
`qiraahs` in `rules.json` says which. What Ḥafṣ reads is never repeated.

    python3 pipeline/tools/riwayah_rules.py show ruways 1     # a surah in a riwāyah
    python3 pipeline/tools/riwayah_rules.py why warsh 2 4     # which rule or verse is behind each word
    python3 pipeline/tools/riwayah_rules.py build             # after editing rules.json
    python3 pipeline/tools/riwayah_rules.py check             # rebuild all and compare

## What is checked, and what is not

The tests rebuild all twenty texts from Ḥafṣ, the rules and the points, and
compare every word. They match exactly. The rules alone give 81% of the
differences.

- The texts are the decoded islamweb documents, because they share one notation.
  The KFGQPC releases spell and mark some words differently and are not rebuilt.
- The tests show that the files reproduce our texts. They do not show that a
  text is right.
- The patterns and the choice of verses are AI work. No scholar has confirmed them.
- A pattern describes the written word, so it can be narrower or wider than the
  scholars' rule. Where the two part, a point corrects the word.
- In `rules.json`, `exceptions` are words the poem takes out of the rule, and
  `khilaf` is a place where the poem gives a reader both ways or leaves the
  choice open. Neither changes the pattern: the points hold those words.

What a link in `point-verses.json` says:

- `states` means that the verses, taken together, name the reader, the word or
  its class, and the change. A verse can name the other readers and leave this
  reading for the rest. A `note` says where the poem gives the reader both ways
  and the text does not have here the way it has elsewhere, or where a verse only
  says that he reads like another reader.
- `follows_asl` means that the Durrah does not give the reading itself. It is
  silent (Durrah 7–8), or it only says that he reads like a rāwī of his asl
  (Durrah 52, Abū Jaʿfar like Qālūn). The verse given is the one for the asl.
- `exception` means that the reader leaves a rule at this word. `verses` name
  the exception, and `rule_verses` give the rule.
- `text_check` means that our text and the poem do not agree at this word, so the
  text can have a slip. The `note` says what is wrong. The texts were not changed.
- `writing` means that only the spelling or the marks differ.
- `numbers` limits a link to some of the words of its point.
- `known_from_practice`, at the head of the file, says once what no verse says.
  Shāṭibiyyah 116 gives al-idghām al-kabīr to Abū ʿAmr. That al-Sūsī alone reads
  by it is known from the practice of the readers.
- One verse is often given for a whole chapter's rule, not for the word itself.
  Where a whole chapter is about one change, such as imālah, the change can be
  known from the chapter, not from the verse.
