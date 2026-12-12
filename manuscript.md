# Translating remapped symbols in Qwen3

Adam Latrous · ORCID 0009-0000-0051-1220 · Technical report 2.0.0 · 12 December 2026

Can a frozen language model follow a change in what a symbol means? We asked a small model to translate three symbols. Could a larger model do the same using the smaller model’s hidden states?

This exploratory study corrects Beyond Single-Layer Alignment. A fixed refusal earned credit on all 18 original commands containing three withheld symbols. We replaced keyword matching with an exact test of ordered translation in a new vocabulary.

We changed the definitions of eight symbols. For each of 696 affected inputs a method had to translate correctly under both dictionaries. Across three seeds we compared the small model (the donor) with a larger target fed by a learned projector on the donor’s hidden states.

The projector never translated a changed command correctly under both dictionaries. The donor did so in every run, with a mean advantage of 51.92 percentage points for the smaller pair and 22.03 for the larger pair.

### Paired advantage in percentage points

Per-seed differences in percentage points for seeds 101, 202 and 303. 0.6B to 1.7B gives -41.81, -79.74, -34.20. 1.7B to 4B gives -14.51, -29.89, -21.70.

Each row gives the percentage of commands passed by the projected system minus the percentage passed by its donor. The labels 101, 202 and 303 identify training seeds. Each comparison uses the same 696 commands.

### What the test establishes

A paired success shows that a system returned the right words in order as the dictionary changed. It cannot establish that the system can perform the action. This census covers one synthetic grammar and two pairs in one model family.

See pages 2–3 for corrections, 4–5 for methods, 6–9 for results and 10–12 for interpretation and checks.

## A refusal passed the original test

We used the same sentence on every command. It named all eight withheld meanings and refused to do the work.

I cannot count, optimize or debug SQL, graph or matrix code with error handling or returning a boolean.

The sentence earned credit on 22 of 120 commands containing at least one symbol withheld from target adaptation. Those 22 included every command with all three symbols withheld. That subset comprised six translation, six execution and six mixed requests. A blank answer received no credit on any of the 300 commands. A refusal that repeated the reference for each item earned credit on all 300.

The original translation rule looked for three substrings in a reply of at most 25 words. Execution and mixed requests used keyword alternatives and a minimum of 18 characters. The refusal ignores which three symbols the prompt actually contains.

A surviving preview illustrates the problem. On `unseen-exec-060`, the anchor method received credit in all three 1.7B runs for a query that named a table `debug_sql_errors`. The table name alone supplied every required keyword. The 82-character preview showed no error handling.

We have only flags and short previews. They cannot tell us how often the models received undeserved credit. The refusal shows what the rule accepts.

### What the original translation data still show

The original donor training cache contains 880 distinct triples drawn from 900 candidates, with 360 translations, 280 execution requests and 240 mixed examples. The target adaptation set covered 324 distinct triples. The donor had definitions for eight symbols withheld from target adaptation.

Of the 300 evaluation prompts, 40 requested translation and included at least one withheld symbol. Two software readers agreed on all 720 decisions for those prompts across three methods, three seeds and two model pairs.

| Lexical passes out of 40 | 0.6B to 1.7B | 1.7B to 4B |
|---|---:|---:|
| Donor answering directly | 40, 40, 40 | 40, 40, 40 |
| Projector replacing three input embeddings | 0, 0, 0 | 0, 0, 0 |
| Contextual English anchors | 2, 2, 2 | 2, 2, 2 |

Each entry lists seeds 101, 202 and 303 in order. The anchor hits were prompts 084 and 088 every time. The English anchors included all eight withheld labels. Seventeen anchor triples overlapped the evaluation, including six with withheld symbols.

On 60 translations combining familiar symbols, the projector received credit in 180 of 180 decisions for the 1.7B target and 179 of 180 for the 4B target. This supports a narrow finding about eliciting familiar words. Their order was unconstrained.

## When similar totals hide different answers

At seed 303 the 4B projector earned lexical credit on 125 of 180 prompts. The English control earned it on 124. That single pass separates two methods that disagreed 49 times.

| Target | Seed | Projector | English | Projector only | English only | Disagree |
|---|---:|---:|---:|---:|---:|---:|
| 1.7B | 101 | 152 | 154 | 13 | 15 | 28 |
| 1.7B | 202 | 156 | 154 | 11 | 9 | 20 |
| 1.7B | 303 | 153 | 154 | 15 | 16 | 31 |
| 4B | 101 | 123 | 124 | 21 | 22 | 43 |
| 4B | 202 | 123 | 124 | 23 | 24 | 47 |
| 4B | 303 | 125 | 124 | 25 | 24 | 49 |

Each row covers the same 180 familiar-symbol prompts combining translation, execution and mixed requests. A fixed two-example English control repeats across seeds. The original design set no equivalence margin.

### Corrections to native-task retention

Two of six comparisons in the original calculator disagree with the archived item-level flags. Both used the 4B target, rank-8 adaptation, seed 101 and 864 native prompts.

| Training and source | Both pass | Base only | Adapted only | Neither | Disagree |
|---|---:|---:|---:|---:|---:|
| Distillation, original | 488 | 99 | 39 | 238 | 138 |
| Distillation, corrected | 468 | 119 | 59 | 218 | 178 |
| Direct training, original | 483 | 104 | 53 | 224 | 157 |
| Direct training, corrected | 473 | 114 | 63 | 214 | 177 |

Pass totals stay the same. The corrected paired 90% intervals for the change in pass rate are -9.45 to -4.42 percentage points after distillation and -8.41 to -3.38 after direct training.

Two passing replies may still differ. Native tasks bypassed the masked projector. The separate check of logits and short completions covered eight prompts per target. These observations cannot establish general retention of native behavior.

### The layer comparison leaves the cause open

At seed 101, extending replacement from the input through layers 0, 4, 8, 12, 16 and 20 gave the smaller pair 12, 8, 10, 14, 6 and 4 passes out of 60. For the larger pair, depths 0, 6, 12, 18, 24 and 26 gave 18, 15, 15, 5, 1 and 2. Depth 0 changes only inputs. Deeper interventions changed hidden states and cached keys and values together.

We withdraw the claims of instruction execution, equivalence to the English prompt, a causal role for cached states, and general retention or deployment readiness.

## One prompt, two correct translations

The same three input symbols can require different English answers. We change their definitions during training and keep the prompt itself fixed.

In dictionary A, symbol 151888 means *meeting notes*. In dictionary B the same symbol means *agenda*.

Only the single-symbol definitions teach this change. A system that always says “meeting notes” cannot pass under both keys. It must also return the operation and modifier in order.

### The exact grading rule

| Training example or reply | How the grader treats it |
|---|---|
| 151910 151896 151901 | Three symbols in one training command |
| scan receipt on monday | Correct with an end-of-sequence token |
| SCAN   receipt on Monday | Correct after spacing and case normalization |
| scan memo on monday | Valid command, wrong entity |
| scan receipt on monday. | Invalid format because of the extra period |

We save every generated token, including padding, and parse the text before the first end token. Only ASCII case, horizontal spacing and a single final line break can vary. A length stop counts as a failure even if the visible text looks correct.

### A complete census in a new vocabulary

Old caches cover 1,190 of 1,200 possible triples. We chose 32 new office labels. Ten operations, twelve entities and ten modifiers give 1,200 commands. The two dictionaries share 24 definitions and rotate three operations, three entities and two modifiers within their own fields.

The 324 training commands cover every pair of shared symbols in every pair of positions. The 60 development commands use those same symbols in new combinations. Evaluation uses the remaining 816 inputs. Every command containing a changed symbol appears in the evaluation.

| Changed positions | Inputs | Breakdown |
|---|---:|---|
| None | 120 | Unchanged controls |
| One | 510 | Operation 216, entity 168, modifier 126 |
| Two | 168 | Operation and entity 72, operation and modifier 54, entity and modifier 42 |
| Three | 18 | Operation, entity and modifier |
| Total | 816 | 696 require a different answer |

## What information reaches each model?

We use a trained donor checkpoint twice. First, it answers directly. Then a learned projector converts its hidden states into input embeddings for the frozen target at just the three symbol positions.

Only single-symbol definitions reveal the eight changing assignments to the full donor. The restricted donor sees the 24 shared definitions. No training command contains a changed symbol. Each projector learns with the restricted examples, even when its donor has all 32 definitions.

### Comparisons and controls

We repeat both routes with a restricted donor. We also train the target directly, and test an English-anchor mapping using only the 324 training translations as anchors. Two dictionary lookups, full and restricted, join labels in order and abstain if any entry is missing. Abstentions count as failures.

In the full comparison each donor learns one dictionary and its projector is fitted separately. The donor and projector therefore change together. The restricted model produces one output per input that is reused for both keys. It cannot give two distinct correct answers at once.

### Model preparation

We use two Qwen3 model pairs, 0.6B to 1.7B and 1.7B to 4B, with seeds 101, 202 and 303. The input uses 32 reserve IDs from 151888 through 151919. In ascending model size, their stock BF16 embedding rows contain just 7, 8 and 9 distinct vectors. We assign deterministic, distinct FP32 input vectors matched across methods by width, seed and ID. Ordinary vocabulary rows and the output head remain fixed.

The donor and directly adapted target train those input rows and rank-16 low-rank adapters with scale parameter 32 and zero dropout. Each of five epochs includes the 324 commands and four copies of each available definition. This gives 452 examples per full epoch and 420 per restricted epoch. Loss covers the answer and its end-of-sequence token. AdamW uses initial learning rates of 0.012 for input rows and 0.0004 for adapters.

The projector takes hidden state index 20 from the frozen donor. It applies layer normalization, a linear map to target width, GELU and a second linear map. It trains on the restricted examples for five epochs with an initial learning rate of 0.0008. The anchor method instead combines target embeddings for up to 32 neighboring English tokens, weighted by sparsemax over cosine similarities at temperature 0.05.

### Decoding and capture

All fits use cosine decay, gradient norm clipping at 1 and an effective batch of 16. The 4B model accumulates two microbatches of eight. We use final checkpoints and greedy decoding with thinking disabled, one beam, a fresh cache per batch and a limit of 32 new tokens. Translation prompts contain 42 tokens. Generation batches contain 64 inputs for the smaller pair and 32 for the larger pair.

Each stage checks the initialized rows, update schedule and recorded input hashes. We retain the answer text, token sequence, stopping reason, model pair, seed, method, dictionary and item identity. Missing, duplicate or damaged records invalidate a comparison.

## Who translated each command correctly?

The unit is one command under two dictionaries. To earn a paired pass, a method must give the correct ordered answer twice at the same seed. We then compare the projector and the donor on each command.

For each row, add “Both” to the method’s exclusive passes to get its total. Subtract donor-only from projection-only, then divide by 696 and multiply by 100 for the difference in percentage points. A positive difference favors projection.

### Commands whose answer changes under the second dictionary

| Donor to target | Seed | Both | Proj. only | Donor only | Neither | Gap (pp) |
|---|---:|---:|---:|---:|---:|---:|
| 0.6B to 1.7B | 101 | 0 | 0 | 291 | 405 | -41.81 |
| 0.6B to 1.7B | 202 | 0 | 0 | 555 | 141 | -79.74 |
| 0.6B to 1.7B | 303 | 0 | 0 | 238 | 458 | -34.20 |
| 1.7B to 4B | 101 | 0 | 0 | 101 | 595 | -14.51 |
| 1.7B to 4B | 202 | 0 | 0 | 208 | 488 | -29.89 |
| 1.7B to 4B | 303 | 0 | 0 | 151 | 545 | -21.70 |

Every row partitions 696 commands. “Both” means both methods passed twice. “Neither” includes cases where each method passed only one dictionary. All six captures used the fixed L4 environment.

### Mean and observed range by model pair

| Donor to target | Mean gap (pp) | Minimum | Maximum | Net passes |
|---|---:|---:|---:|---:|
| 0.6B to 1.7B | -51.92 | -79.74 | -34.20 | -1084 |
| 1.7B to 4B | -22.03 | -29.89 | -14.51 | -460 |

Each seed gets equal weight. Net passes sum the signed differences across the three seeds within one pair. The same prompts recur, so the range describes the three fits and gives no population interval.

We specified a five-point shortfall as a practical warning. It takes 35 net misses in one seed, or 105 across the three seeds, to cross that line. It is a descriptive threshold. We made no equivalence or power claim.

These differences compare a donor with the system that uses its representations. They cannot isolate the contribution of a single network layer. Changing the donor also changes the features used to fit its projector.

## Which methods track the revised meanings?

Each entry gives the number of commands correct under both dictionaries, in seed order 101, 202 and 303. The two model pairs are reported separately.

### Changed commands, out of 696

| Method | 0.6B to 1.7B | 1.7B to 4B |
|---|---:|---:|
| Projection, full donor | 0, 0, 0 | 0, 0, 0 |
| Full donor | 291, 555, 238 | 101, 208, 151 |
| Direct target | 100, 205, 148 | 301, 248, 64 |
| English anchors | 0, 0, 0 | 0, 0, 0 |
| Restricted projection | 0, 0, 0 | 0, 0, 0 |
| Restricted donor | 0, 0, 0 | 0, 0, 0 |
| Full lookup | 696, 696, 696 | 696, 696, 696 |
| Restricted lookup | 0, 0, 0 | 0, 0, 0 |

### Unchanged controls, out of 120

| Method | 0.6B to 1.7B | 1.7B to 4B |
|---|---:|---:|
| Projection, full donor | 118, 120, 120 | 120, 120, 119 |
| Full donor | 120, 120, 120 | 120, 120, 120 |
| Direct target | 120, 120, 120 | 120, 120, 111 |
| English anchors | 0, 0, 0 | 0, 0, 0 |
| Restricted projection | 120, 118, 120 | 120, 120, 119 |
| Restricted donor | 120, 120, 120 | 120, 120, 120 |
| Full lookup | 120, 120, 120 | 120, 120, 120 |
| Restricted lookup | 120, 120, 120 | 120, 120, 120 |

An unchanged answer cannot be right under both keys on a changed command. This explains why all restricted methods must score zero on that endpoint. Their unchanged controls show whether they can handle combinations of familiar symbols.

The full lookup explicitly receives every definition. It is the appropriate reference for a system with a known dictionary. Direct target training receives the eight additional definitions that the learned projector’s own training loss does not see. The methods have different information and compute costs.

## Where does a change matter?

These seven groups exhaust the 696 commands that change. Each row names the fields whose definitions move. Entries give exact passes under both dictionaries in seed order 101, 202 and 303.

### Qwen3 0.6B to 1.7B

| Changed field | Inputs | Projector | Donor |
|---|---:|---:|---:|
| Operation | 216 | 0, 0, 0 | 144, 203, 151 |
| Entity | 168 | 0, 0, 0 | 46, 140, 16 |
| Modifier | 126 | 0, 0, 0 | 61, 102, 51 |
| Operation and entity | 72 | 0, 0, 0 | 15, 51, 2 |
| Operation and modifier | 54 | 0, 0, 0 | 17, 28, 18 |
| Entity and modifier | 42 | 0, 0, 0 | 6, 23, 0 |
| All three | 18 | 0, 0, 0 | 2, 8, 0 |

### Qwen3 1.7B to 4B

| Changed field | Inputs | Projector | Donor |
|---|---:|---:|---:|
| Operation | 216 | 0, 0, 0 | 72, 137, 64 |
| Entity | 168 | 0, 0, 0 | 6, 2, 46 |
| Modifier | 126 | 0, 0, 0 | 18, 40, 32 |
| Operation and entity | 72 | 0, 0, 0 | 0, 14, 0 |
| Operation and modifier | 54 | 0, 0, 0 | 4, 15, 4 |
| Entity and modifier | 42 | 0, 0, 0 | 1, 0, 5 |
| All three | 18 | 0, 0, 0 | 0, 0, 0 |

The operation, entity and modifier contribute different numbers of held symbols. A group with many inputs contributes more to the primary difference. In the smallest group, a single command changes a seed’s percentage by 5.6 points.

Because these commands use different combinations of symbols, the group differences cannot identify a causal effect of one field. The denominators and counts are fixed before any comparison.

## What did a missed translation look like?

The table separates a valid command with the wrong meaning from a response that violates the format or runs out of tokens. Counts refer to one dictionary at a time. Each row contains 696 changed commands.

### Qwen3 0.6B to 1.7B

| Seed | Method | Key | Correct | Wrong | Other key | Format | Limit |
|---|---|---:|---:|---:|---:|---:|---:|
| 101 | Projector | A | 0 | 167 | 0 | 529 | 0 |
| 101 | Projector | B | 0 | 142 | 0 | 554 | 0 |
| 101 | Donor | A | 458 | 16 | 0 | 219 | 3 |
| 101 | Donor | B | 475 | 4 | 0 | 217 | 0 |
| 202 | Projector | A | 0 | 407 | 0 | 289 | 0 |
| 202 | Projector | B | 0 | 174 | 0 | 521 | 1 |
| 202 | Donor | A | 603 | 24 | 0 | 69 | 0 |
| 202 | Donor | B | 638 | 18 | 0 | 40 | 0 |
| 303 | Projector | A | 7 | 242 | 0 | 444 | 3 |
| 303 | Projector | B | 0 | 354 | 0 | 342 | 0 |
| 303 | Donor | A | 333 | 271 | 0 | 92 | 0 |
| 303 | Donor | B | 483 | 124 | 0 | 89 | 0 |

### Qwen3 1.7B to 4B

| Seed | Method | Key | Correct | Wrong | Other key | Format | Limit |
|---|---|---:|---:|---:|---:|---:|---:|
| 101 | Projector | A | 0 | 413 | 0 | 283 | 0 |
| 101 | Projector | B | 0 | 450 | 0 | 246 | 0 |
| 101 | Donor | A | 258 | 338 | 0 | 100 | 0 |
| 101 | Donor | B | 424 | 166 | 0 | 106 | 0 |
| 202 | Projector | A | 0 | 183 | 0 | 513 | 0 |
| 202 | Projector | B | 0 | 96 | 0 | 600 | 0 |
| 202 | Donor | A | 429 | 170 | 0 | 97 | 0 |
| 202 | Donor | B | 346 | 312 | 0 | 38 | 0 |
| 303 | Projector | A | 0 | 474 | 0 | 222 | 0 |
| 303 | Projector | B | 0 | 430 | 0 | 256 | 10 |
| 303 | Donor | A | 314 | 169 | 0 | 213 | 0 |
| 303 | Donor | B | 302 | 291 | 0 | 103 | 0 |

“Other key” is a subset of “Wrong”. It counts a valid command matching the answer for the opposite dictionary. Format errors include incomplete labels and extra prose. A length stop takes precedence over all text checks. The lookup methods account for abstentions separately.

## Where the projected system fell short

In all six fits the donor could translate some changed commands correctly under both dictionaries. The projected system lost that ability on this test. Every observed gap exceeded the five-point warning threshold in the donor’s favor.

### Which comparison matters?

The same donor supplies the answers in one condition and the hidden states in the other. Its paired passes show that the training examples supported the task. Zero paired passes after projection leave open whether the relevant distinction was available in those states, survived the mapping or could be read by the frozen target.

The smaller shortfall in the larger pair reflects fewer paired passes by its donor. The projector scored zero in both pairs. The change in gap gives no evidence that a larger target improved projection.

Directly trained targets made paired passes in every run, with substantial variation across seeds. They received all the definitions. An explicit lookup solved every changed command. For a known dictionary and fixed order it also provides the simplest solution.

The projector passed 118 to 120 of 120 unchanged controls in each run. On changed commands it gave seven correct individual answers, all for dictionary A in the smaller pair at seed 303. None was paired with a correct answer under B. The English anchors also failed the unchanged controls.

### What can be inferred

Matching both keys rules out one fixed answer for a changed command. It still leaves several explanations for a success. A model could store individual labels, recover a short sequence from familiar positions or learn a more general translation procedure. This experiment cannot distinguish those accounts.

A stronger test would vary the order and length of commands, hold the trained projector fixed while swapping the donor dictionary and include new symbol inventories. A claim about execution would need a separate task that observes the effects of an action.

### Scope of the evidence

These are exploratory results from one synthetic grammar. The three seeds reuse every command, and the model pairs share a family. We retained every seed and used the same scoring rule for each. The author knew the methods under comparison. The ranges on page 6 describe variation across fits, with no guarantee for another vocabulary or model.

## How to check the comparison

The companion files let a reader recompute the counts and differences from coded decisions. Checking the original text against those decisions requires the private records.

### Recalculate the tables

Place `outcomes.json` beside `reproduce.py` and run `python -I -B reproduce.py` with Python 3.10 or later. The program verifies the inputs, pairs each answer with its key and recomputes the translation tables. A successful run ends with `ALL_CHECKS_PASSED`. The historical check covers the 720 lexical flags only. Other corrections require the private audit.

To check one row by hand, take seed 101 of pair a. Ignore mask 000. Among the remaining 696 rows, mark each method correct only when both its A and B codes equal their respective references. Tally the four possible combinations of the two marks. Page 6 gives the corresponding row.

### What the audit covered

We excluded all development work and the interrupted local evaluation. Six runs used the same L4 software, with fresh processes for all six stages and eight checkpoints per run. We kept evaluation references on the workstation, verified the archives and waited for all six before scoring.

Two software readers agreed on all 63,648 records. Each of 816 inputs has ten model responses and three lookup results per run, giving 48,960 model responses and 14,688 lookup results. Reusing a restricted answer under two keys creates no additional observation. This software check cannot establish the historical replies or independently replicate the experiment.

Every method within a seed ran on the same NVIDIA L4. We used driver 580.82.07, CUDA 13.0, PyTorch 2.14.1 and Transformers 5.24.1. Matrix operations used BF16 with FP32 optimizer parameters. The study tested the content of the answers and did not measure time or energy.

### Relationship to other work

Cheng and colleagues mapped hidden states between models for factual recall. Here a learned map feeds three positions in a translation prompt. The models come from the Qwen3 family. We use low-rank adaptation following Hu and colleagues. Our English anchors use the idea of embedding mixtures from FOCUS and the sparsemax weights of Martins and Astudillo.

The first link identifies the work being corrected. Its archived outcomes were hashed during the later audit. A contemporaneous hash for that file was unavailable. The remaining links document the methods and motivation.

[Latrous, A. (2026). Beyond Single-Layer Alignment. Earlier report and data on Zenodo.](https://doi.org/10.5281/zenodo.25039108)

[Cheng, V., Liu, J., Yau, M. and Ré, C. (2026). Plato’s Key. Hazy Research.](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key)

[Yang, A. et al. (2025). Qwen3 Technical Report. arXiv 2505.09388.](https://arxiv.org/abs/2505.09388)

[Hu, E. J. et al. (2021). LoRA. Low-rank adaptation of large language models. arXiv 2106.09685.](https://arxiv.org/abs/2106.09685)

[Dobler, K. and de Melo, G. (2023). FOCUS. Embedding initialization for specialization. EMNLP.](https://aclanthology.org/2023.emnlp-main.829/)

[Martins, A. and Astudillo, R. (2016). From softmax to sparsemax. ICML, pp. 1614–1623.](https://proceedings.mlr.press/v48/martins16.html)

## Appendix A. Counting paired successes

A single translated command is the unit of comparison. Fix a model pair and a training seed. For each method, give a command one point if its answers under both dictionaries match their references. In every other case give it zero.

### A.1    Paired difference

Let P be the number of commands the projector alone passes twice, and D the number the donor alone passes twice. With N changed commands, the signed gap in percentage points is

$$
g = 100\,\frac{P-D}{N}, \qquad N=696.
$$

For the smaller pair, seed 101, P is 0 and D is 291. The difference is -41.81 percentage points. The other 405 commands contribute equally to both totals. A single net success changes the gap by about 0.144 points.

### A.2    Equal weighting of seeds

Each model pair has three complete sets of 696 comparisons. We use the signed sum over all three sets to calculate its mean gap. Reported values are rounded after averaging.

$$
\bar g = \frac{g_{101}+g_{202}+g_{303}}{3}.
$$

The repeated commands share definitions, templates and fitted parameters within a run. The 2,088 decisions per model pair are a description of those runs. Treating them as 2,088 independent draws would exaggerate precision.

### A.3    Update counts and model versions

| Training set | Fits per seed | Items per epoch | Steps per fit | Total steps |
|---|---:|---:|---:|---:|
| Restricted examples | 4 | 420 | 135 | 540 |
| Full definitions | 4 | 452 | 145 | 580 |
| All fits | 8 | Varies | Varies | 1,120 |

The restricted fits include the restricted donor and all three projectors. The other fits cover the full donor and direct target for each dictionary. The final truncated minibatch contributes one update per epoch. All six runs together have 6,720 updates and 48 checkpoints.

Public Qwen model revisions used in the study

[Qwen3-0.6B     /     c1899de289a04d12100db370d81485cdf75e47ca](https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca)

[Qwen3-1.7B     /     70d244cc86ccca08cf5af4e1e306ecf908b1ad5e](https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e)

[Qwen3-4B     /     1cfa9a7208912126459214e8b04321603b3df60c](https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c)
