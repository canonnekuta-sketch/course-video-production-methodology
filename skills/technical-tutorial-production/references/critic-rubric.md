# Teaching critic rubric

Review after narration and visual timing have been drafted. The critic is a separate pass whose job is to reject weak teaching, not polish wording prematurely.

## Hard gates

Every beat must pass:

| Gate | Reject when |
|---|---|
| Screen truth | A claim is unsupported, premature, contradicted, or grounded in stale visible state. |
| Objective alignment | The beat teaches an adjacent topic that does not serve the declared outcome. |
| Complementarity | Narration mainly reads code, actions, labels, commands, or output already visible. |
| Discourse coherence | The script sounds assembled from isolated beat captions rather than one connected lesson. |
| Performance fit | The prose cannot be delivered naturally without rushing, an excessive freeze, or a visually meaningless hold. |
| Silence policy | A gap exceeds a deterministic limit, lacks a compiled bridge, or is renamed to manufacture an exception. |

One failed hard gate makes the beat `revise`; do not average it away with other scores.

The critic may not override `compile_tutorial.py`, `narration_audit.py`, the renderer report,
or `production_gate.py`. “Required wait,” “scripted wait,” and similar labels do not create an
exception to a hard limit. If a deterministic gate fails, the critic must report `revise`.

## Scored criteria

Score each from 1 to 4:

| Criterion | 4 means |
|---|---|
| Conceptual clarity | The learner receives a precise, transferable mental model. |
| Learner fit | Vocabulary and assumptions match the declared learner state. |
| Temporal alignment | Explanation, cue, and evidence occur at the right visual moment. |
| Cognitive load | Speech density fits visual density and includes reading time. |
| Natural speech | It sounds like an experienced instructor, not documentation. |
| Evidence closure | Tests and demonstrations are interpreted without overstating proof. |

A score below 3 requires revision. A score of 3 is acceptable; 4 is exemplary.

## Review prompts

- If the visual disappeared, would the narration still tell the learner what to look at?
- If the narration disappeared, would the visual already communicate the same words?
- Is the cited evidence active and causally connected to the claim?
- Is the key decision explained before implementation detail?
- Is a deliberate failure framed as a hypothesis test?
- Does a successful compile or command get interpreted at the correct level?
- Is silence used where reading is the learning activity?
- Does the final beat connect coherently to the next lesson?
- Does each teacher turn continue or deliberately redirect the learner's active thought?
- Are long silences primed and resumed rather than left as abandoned gaps?
- Would generating one audio file per turn preserve natural prosody?
- Does any learner-facing sentence discuss missing capture metadata, planned evidence, or another production defect?
- Is a proposed freeze repairing a small timing mismatch, or hiding a recording-plan failure?
- Did the writer fit the approved master before TTS, or did alignment push a lecture onto a frozen proof frame?
- Has any gap or hold been reclassified solely to avoid a numeric limit?

## Automated checks

The compiler and narration audit supplement—not replace—the semantic critic. They detect
unsupported IDs, timing overruns, excessive automatic holds, banned filler, production notes
inside learner speech, staccato or overly dense sentence patterns, one-sentence micro-turns,
fast speech bursts, and unbridged silence. The semantic critic still owns screen truth,
objective relevance, visual load, evidence closure, and whether a hold is pedagogically useful.
