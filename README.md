# Translating remapped symbols in Qwen3

**Adam Latrous · Technical report 2.0.0 · 12 December 2026**

Read the [report](study.pdf) or [text edition](manuscript.md). This correction to [Beyond Single-Layer Alignment](https://doi.org/10.5281/zenodo.25039108) separates an audit of the old keyword grader from a new test of ordered translation. Pages 2–3 give the corrections. Pages 6–9 show the six new runs.

## Check the numbers

Save [reproduce.py](reproduce.py) and [outcomes.json](outcomes.json) together. With Python 3.10 or newer, run

```sh
python -I -B reproduce.py > results.txt
```

The last line must be `ALL_CHECKS_PASSED`. The preceding JSON contains `summary`, `runs` and `legacy`. The script checks the data digest, distinct commands, mapping changes, assignments, mask totals, array coverage, legal codes, dictionary controls and paired counts. It recalculates the ordered translation tables and original withheld translation totals and checks their digest. It uses only the standard library. Editing or omitting the outcome file makes the check fail.

## Read the data

The file contains aligned, anonymous classifications and environment metadata. The order of `items` is the same as every prediction array. An item records a three-bit mask followed by the expected command under A and B. The bits indicate withheld operation, entity and modifier, respectively. The 120 controls have mask 000. The other 696 change meaning. A one in any position indicates that the definition for that position was withheld from the projector loss and restricted methods.

A code from 0 through 1199 identifies an ordered triple. Starting at zero, multiply the operation index by 120, add ten times the entity index, then add the modifier index. Negative codes mean invalid format (-1), a length stop (-2) or explicit dictionary abstention (-3). The three outcomes always count as failures. A wrong valid command matching the alternate key also counts as a wrong command, so do not add that subset again.

Run names combine pair a (0.6B to 1.7B) or b (1.7B to 4B) with the seed. Each array name gives the method and the dictionary it could use. The restricted output is reused for both keys. Lookup arrays repeat for convenience. Repeated uses of one item provide no new independent samples. The primary table compares paired successes of the full projection and its own full donor. A positive gap favors projection.

The separate `legacy` field contains archived lexical pass flags, grouped by model pair, method and seed. Within a pair, every list follows the same order of 40 translation items with at least one target-withheld symbol. Values of 1 and 0 indicate credit or no credit under the earlier rule. The two instruments have different instructions, exposure rules and item sets. Keep their totals separate.

In the checker output, `withheld` combines the seven nonzero masks. The `000` group covers unchanged controls. The `other_key` count is part of `wrong_valid`.

## Limits of the check

The script recalculates all new paired and single-key counts, the gaps, their means and the archived 40-prompt lexical decision totals. Earlier retention corrections, layer counts and the refusal test use separate private evidence. This folder omits input prompts, raw text, model weights and training checkpoints. It cannot rerun training or regrade raw answers.

See [CITATION.cff](CITATION.cff) for attribution and [LICENSE](LICENSE) for the terms that apply to the report, data and checker.
