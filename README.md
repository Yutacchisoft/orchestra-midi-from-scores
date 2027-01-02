# Orchestra MIDI from scores

[日本語](README.ja.md)

115 classical MIDI files made from full scores: every part, complete pieces or movements. All of them together are about 7 MB, so they fit where recordings don't.

- **Listen in your browser**: [https://yutacchisoft.github.io/orchestra-midi-from-scores/](https://yutacchisoft.github.io/orchestra-midi-from-scores/)
- **Use the MIDI files**: play the files in [`midi/`](midi) with any General MIDI SoundFont (for example FluidR3 GM).
- **Sources and licenses**: [CREDITS.md](CREDITS.md). **The license differs per piece.** The Radetzky March, Pachelbel's Canon and The Nutcracker Suite are non-commercial only.
- **How each piece was made**: [docs/HOW_IT_WAS_MADE.md](docs/HOW_IT_WAS_MADE.md) (in Japanese) lists the editions used, the corrections made, what we decided ourselves, and what was not checked.

## How they were made

An AI read or transcribed public scores from IMSLP. Pieces made up to 2027-01-01 are by Claude, Anthropic's AI; pieces added from 2027-01-02 on are by Muse, Meta's AI. The maker of each piece is listed in the "Made by" column of [CREDITS.md](CREDITS.md). Problems a human listener noticed were fixed too. These are not transcribed by ear, and not reworked from other people's MIDI files.

1. Read the notes out of a typeset score, or transcribe a printed one by eye
2. Check by program that every bar has the right number of beats
3. For most pieces, compare with another edition and settle differences by looking at the print (how much was compared varies by piece)
4. Add tempo, dynamics and articulation. Where the score says nothing, these are our choices

**Mistakes may remain.** Some pieces were only spot-checked, and the notes for each piece say so.

## Found a mistake?

Open an issue with the file name and roughly when it happens (minutes and seconds). You don't need to read music. A bar number or a link to a correct score helps.

## Editing

`source/*.score` files are zlib-compressed JSON. Notes are `[start, length, part, pitch, velocity]`, with 1920 ticks per quarter note. Rebuild the MIDI files with plain Python 3:

```
python3 tools/make_midi.py
```

`tools/reader/` holds the scripts used to turn scores into `source/`. They are here as a record, and won't run as is because the score PDFs are not included.
