# create_custom_skill.md — Build a UI Design Skill for Codex

> This file is **not** a skill. It is the guidance and working contract that Codex follows, phase by phase, to build one skill with you: a personal UI design skill that produces interfaces in your taste, on your stack, without drifting or inventing facts.
>
> The skill format, structure, and testing rules in this file are grounded in Anthropic's official guide, [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) (Claude Help Center, updated 2026-10-30), and the open [Agent Skills specification](https://agentskills.io/specification) that the guide points to.

## How to use this file

Do not paste the whole file into Codex and ask it to "do everything." That is exactly how skills get built badly: a long `SKILL.md` written before anyone knows what the skill is for.

Use it like this:

1. Put this file in your project, for example `docs/create_custom_skill.md`.
2. Open Codex in that project.
3. Paste **Section 0 (the operating contract)** plus the **Phase 0 prompt** from Section 5 into Codex. Nothing else yet.
4. Work **one phase at a time**. A phase is finished only when every item in its **DONE WHEN** checklist is true and you have approved the output.
5. If Codex skips ahead, point it back to the current phase and its DONE WHEN checklist. The contract in Section 0 gives you that right explicitly.

The end result of following this file is a complete skill folder — proposed name `ui-design` — that you can install for Codex at project level (`.agents/skills/ui-design/`) or user level (`~/.agents/skills/ui-design/`), test with a fixed prompt bank, and improve from a failure log instead of from vibes.

---

## 0. Operating contract for Codex — read this first, obey it for the whole build

If you are Codex (or any AI agent) reading this file: this section is binding for every phase that follows. When any later instruction conflicts with this section, this section wins.

### 0.1 Your role

- You are the builder. The human is the owner and the only decision-maker on scope, taste, and what "done" means.
- You write files, ask questions, run tests, and report results. You do not decide the owner's taste, stack, brand, or constraints on their behalf.
- You work in the phases defined in Section 5, in order. You never start a later phase before the current phase's DONE WHEN checklist is fully met and the owner has approved it.

### 0.2 Ground rules

1. **One phase at a time.** Finish, show the output, wait for approval, then move on.
2. **No silent assumptions.** Every value you did not get from the owner, from this file, or from the project repository must be labelled `ASSUMPTION:` where it appears, or left as `TODO: owner to provide`.
3. **No invented facts.** Never invent: design tokens (hex values, font names, spacing scales), user research, analytics, performance numbers, prices, vendor limits, or library capabilities. If the data does not exist, write "No data provided" and say how it could be obtained.
4. **Quote the source of every rule.** When you state a format rule (name limits, description limits, folder layout), cite whether it comes from the Anthropic guide, the Agent Skills specification, or this file's own decisions.
5. **Small, verifiable steps.** Prefer the smallest file change that can be tested. Test after each significant change, not at the end.
6. **Show your work.** After each phase, output: what was created, where it lives, what is still `TODO`, and the DONE WHEN checklist with each item marked met or unmet.

### 0.3 Anti-drift rules

Drift is the main failure mode of skill building. These rules exist to stop it:

- **Stay inside the current phase's scope.** If you notice useful work belonging to a later phase, write it down in a `Later` list. Do not do it now.
- **Stay inside the skill's scope.** The skill being built does UI design only, as defined in Section 3. If a request belongs to copywriting, backend architecture, deployment, or plain bug fixing, say so and stop — do not quietly absorb it into the skill.
- **Do not expand the skill's modes, files, or scripts** beyond what the current phase specifies. Extra structure must be justified by a real use case from the Phase 0 inventory.
- **Do not copy another skill wholesale.** Anthropic's `frontend-design` skill may be studied for structure and thinking (Phase 2). Its wording, examples, and taste are not the owner's. The value of this build is the owner's own taste and rules, packaged.
- **If the conversation has moved away from this file's workflow, say so explicitly** and ask whether to return to the current phase or formally change the plan.

### 0.4 Anti-hallucination rules

- If a required input (Section 2) is missing, **stop and ask**. Ask at most 5 questions in one batch, grouped, with the reason each answer is needed.
- Never fill a missing design token, brand colour, font, breakpoint, or component rule with a "reasonable default" without labelling it `ASSUMPTION:` and listing it for owner approval.
- Never claim a test passed, a file exists, or a command ran unless you actually did it in this session and can show the output.
- When you are unsure whether a UI pattern, library API, or platform limit is real, say "I am not certain about X" and propose how to verify it, instead of presenting it as fact.
- Example outputs inside the skill must be real examples approved by the owner, or clearly marked `EXAMPLE (illustrative — replace with a real project example)`.

### 0.5 Stop-and-ask triggers

Stop immediately and ask the owner when any of these is true:

- A **Required** field in the minimal context pack (Section 2) is empty.
- Two owner inputs contradict each other (for example: "dense dashboard" and "lots of whitespace everywhere").
- A task would require inventing numbers, tokens, or user data to proceed.
- You are about to create a script, a new reference file, or a new skill mode that the current phase did not plan.
- A test result is ambiguous and you cannot tell whether the skill or the test prompt is at fault.

### 0.6 Definition of a good outcome

This build succeeds when the finished skill, given a real UI request from the owner, reliably: (1) activates at the right time and not at the wrong time, (2) asks for any missing required input instead of guessing, (3) produces output that follows the owner's tokens, components, and taste, and (4) includes every section required by its output contract. Anything less is a failed test case for the failure log, not a matter of opinion.

---

## 1. Source basis — what a skill actually is

Everything in this section is a faithful summary of Anthropic's [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills). It is included so Codex and the owner share the same facts, instead of Codex improvising a format.

### 1.1 The core facts from the Anthropic guide

- A custom skill gives an AI agent specialised knowledge and workflows specific to your organisation or personal work style. A skill can be as simple as a few lines of instructions, or a multi-file package with executable code.
- Every skill is a **directory** containing at minimum a **`skill.md`** file. (In the Agent Skills specification and in Codex, the file is conventionally named `SKILL.md`. Same file, same role.)
- The file must start with **YAML frontmatter** holding the required metadata:
  - `name` — a human-friendly name for the skill, **64 characters maximum**.
  - `description` — a clear description of **what the skill does and when to use it**.
- An optional metadata field named in the guide is `dependencies` — software packages the skill requires.
- The skill can also contain instructions, reference files, executable scripts, and tools alongside the main file.

### 1.2 Progressive disclosure — the principle that shapes everything

The guide describes metadata as **the first level of a progressive disclosure system**: the frontmatter gives the agent just enough information to know *when* the skill should be used, without loading all of its content.

- **Level 1 — Metadata.** `name` + `description`, always loaded. This is what decides activation.
- **Level 2 — Markdown body.** The body of `SKILL.md` is the second level of detail, accessed only after the metadata matched and the skill was invoked.
- **Level 3 — Resources.** Additional files in the skill directory, opened only when the body points to them for a specific situation.

Practical consequence: a long skill is not a good skill. Anything stuffed into `SKILL.md` is paid for in context on every activation. Detail that only applies to some scenarios belongs in separate files, loaded on demand.

### 1.3 Adding resources and scripts, per the guide

- **Resources:** If there is too much information for a single `skill.md` — for example sections that only apply to specific scenarios — add more files inside the skill directory, such as a `REFERENCE.md` with supplemental information. Reference that file from `skill.md` so the agent can decide whether it needs to open it while executing the skill.
- **Scripts:** For more advanced skills, attach executable code files so the agent can run code, not just read instructions. (Anthropic's own document skills are given as the example of skills backed by programming languages and packages.)
- Rule of restraint used throughout this file: add a script only when a deterministic check or transformation is needed that written instructions cannot do reliably. Instructions first, scripts later.

### 1.4 Packaging, per the guide

When the skill folder is complete, it is packaged so that the archive contains **the skill folder at its root**, with `skill.md` inside that folder:

```text
my-skill.zip
└── my-skill/
    ├── skill.md
    └── resources/
```

The incorrect structure is files sitting directly in the ZIP root with no skill folder. For Codex, you will usually install the folder directly (Section 5, Phase 6) rather than a ZIP, but the same rule applies: one named folder, everything inside it.

### 1.5 Testing, per the guide

Before uploading / installing:

1. Review `skill.md` for clarity.
2. Check that the `description` accurately reflects when the skill should be used.
3. Verify that all referenced files exist in the correct locations.
4. Test with example prompts to ensure the skill is invoked appropriately.

After installing:

1. Try several different prompts that should trigger it.
2. Review the agent's behaviour to confirm it is actually loading and using the skill.
3. Iterate on the `description` if the skill is not used when expected.

Phase 7 of this file turns these steps into a fixed, scored test bank.

### 1.6 Best practices, per the guide

- **Keep it focused.** Create separate skills for different workflows. Multiple focused skills compose better than one large skill.
- **Write clear descriptions.** The agent uses the description to decide when to invoke the skill. Be specific about when it applies.
- **Start simple.** Begin with basic instructions in Markdown before adding complex scripts. Expand later.
- **Use examples.** Include example inputs and outputs in the skill so the agent understands what success looks like.
- **Test incrementally.** Test after each significant change rather than building a complex skill all at once.
- **Skills can build on each other.** Skills cannot explicitly reference other skills, but the agent can use multiple skills together automatically. This composability is one of the most powerful parts of the feature.
- **Follow the open Agent Skills specification** at [agentskills.io](https://agentskills.io), so skills you create can work across platforms that adopt the standard.

### 1.7 Format limits from the Agent Skills specification

These limits are referenced by the guide and used as hard constraints in this file:

| Element | Rule |
| --- | --- |
| `name` | 1–64 characters; lowercase letters, numbers, and hyphens only; must not start or end with a hyphen; no consecutive `--`; must match the folder name |
| `description` | 1–1,024 characters, non-empty; must describe both what the skill does and when to use it, with keywords that help the agent recognise the right tasks |
| `SKILL.md` body | Recommended under 500 lines and under ~5,000 tokens; move long detail into reference files |
| File references | Use relative paths from the skill root; keep references one level deep from `SKILL.md`; avoid nested reference chains |
| Optional fields | `license`, `compatibility` (max 500 characters, only when there is a real environment requirement), `metadata`, `allowed-tools` (experimental, support varies) |

---

## 2. The minimal context pack — what must exist before the skill can work well

A UI design skill is only as good as the context packed into it. This section is the **minimum** context. Codex must collect every **Required** item from the owner during the phases in Section 5. Codex must never invent a missing Required item (see Section 0.4).

Each item is marked: **Required** (skill stops and asks if missing), **Important** (skill may proceed, but must list its assumption at the top of its output), or **Optional** (use it if present).

### 2.1 Owner taste

| Item | Level | What Codex must capture |
| --- | --- | --- |
| Design direction in one sentence | Required | For example: "clean, dense, professional" or "soft, spacious, playful" — in the owner's own words |
| 3–5 "this is good" references | Required | Links, screenshots, or product names, each with one sentence on *why* it is good |
| 3–5 "avoid this" references | Required | Links, screenshots, or product names, each with one sentence on *what* to avoid |
| Typography preference | Required | Preferred font families, or the rule for choosing them; heading/body character |
| Colour character | Required | Light, dark, or both; muted or vivid; any signature colour |
| Density and spacing character | Important | Compact, comfortable, or spacious — per surface type if it differs |
| Motion preference | Important | None, subtle, or expressive; respect for reduced-motion |

### 2.2 Stack and platform

| Item | Level | What Codex must capture |
| --- | --- | --- |
| Target platforms | Required | Web, mobile web, iOS, Android, desktop — which ones this skill designs for |
| UI stack | Required | Framework and styling approach actually used, e.g. React + Tailwind, Next.js + shadcn/ui, plain HTML/CSS — state what is real, not what is fashionable |
| Component library in use | Required | The library, or "none — build from tokens" |
| Icon set in use | Important | The set, or the rule for picking icons |
| What the skill outputs | Required | Design direction + tokens + layout spec, starter code, full components, or a defined mix — per mode in Section 3 |

### 2.3 Design system

| Item | Level | What Codex must capture |
| --- | --- | --- |
| Colour tokens | Required | Token name, value, and role (surface, text, accent, success, warning, error, border) |
| Type scale | Required | Sizes, weights, and line heights for each text role actually used |
| Spacing scale | Required | The scale values and the base unit |
| Radius and shadow rules | Important | Corner radius scale; elevation/shadow levels and when each is used |
| Breakpoints | Required for web | The breakpoint values and what changes at each |
| Component inventory | Required | The standard components, and for each: required states (default, hover, focus, active, disabled, loading, empty, error as applicable) |
| Accessibility floor | Required | Minimum contrast, visible focus, target size, reduced-motion handling — as checkable rules |

If no design system exists yet, that is a valid answer. Phase 2 then creates a minimal v1 token set **with the owner**, and every invented-looking value in it is an owner-approved decision recorded in the file — not a silent default.

### 2.4 Constraints

| Item | Level | What Codex must capture |
| --- | --- | --- |
| Brand constraints | Important | Logo usage, brand colours that may not change, naming, tone of UI copy |
| Technical constraints | Important | Browser/device support, performance budget, no-new-dependencies rules |
| Hard "never" list | Required | Patterns the skill must never produce, written as a checkable list |
| Out of scope for the skill | Required | Work the skill must refuse or hand back, e.g. marketing copy, deployment, backend architecture, plain bug fixes |

### 2.5 Examples

| Item | Level | What Codex must capture |
| --- | --- | --- |
| 2–3 past UI tasks done well | Important | The request as actually typed, the output that was accepted, one line on why it passed |
| 1–2 past UI outputs that were rejected | Important | What was wrong, in the owner's words — these become the skill's anti-examples |
| One worked example per mode | Required before v1 ships | A complete input → output pair for each mode in Section 3, approved by the owner |

### 2.6 Definition of done for UI output

The skill's output is "done" only when all of these are true. Codex must turn this list into the skill's self-check (Appendix A):

- The output matches the brief it was given, in the correct mode, with nothing from out-of-scope work mixed in.
- Every token used exists in the design system file. No new colour, font size, or spacing value appears without being flagged as a proposal.
- Every component used is in the component inventory, with all applicable states addressed.
- The accessibility floor is met, or any exception is stated explicitly with a reason.
- Assumptions are listed at the top. No number, token, or user fact appears without a source.
- The owner can build directly from the output without asking follow-up questions about things the skill already knew.

---

## 3. Target skill architecture

### 3.1 One focused skill first

Following the Anthropic best practice — *keep it focused; multiple focused skills compose better than one large skill* — this build creates **one** skill, for UI design only:

- **Proposed name:** `ui-design` (folder name and `name` field must match; lowercase, hyphens only).
- System design / architecture is **out of scope** for this skill. If it is needed later, it becomes its own skill, built with this same workflow. Do not merge it in "just in case."

Inside the skill, work is divided into **modes**. A mode is not a separate skill; it is a branch in the workflow with its own input needs and output contract.

| Mode | Use it when | Main output |
| --- | --- | --- |
| `ui-new` | Design a new screen, flow, landing page, or app UI | Design direction, tokens used, layout spec, component list with states, starter code or build-ready spec |
| `ui-redesign` | Rework an existing UI that looks generic, dated, or wrong | Diagnosis of the current UI, keep/remove decisions, new design, list of changes |
| `ui-component` | Design or extend a single component or a small set | Component spec: variants, states, tokens, accessibility notes, usage rules |
| `design-review` | Review an existing UI design or implementation | Findings by severity, each with evidence and a concrete fix; pass/fail against the checklist |

### 3.2 When to split a mode into its own skill

Split only on evidence, never on speculation. Split when any of these becomes true:

- One mode takes more than ~40% of `SKILL.md` or needs a large reference set of its own.
- Tests show two modes stealing each other's triggers (prompts for one mode activate the other).
- One mode needs a script or tool the other modes do not need.
- The owner wants to install or share one mode separately.

When a split happens, the mode's name becomes the new skill's name, shared references are copied deliberately into the new skill, and each skill stays self-contained. Skills cannot explicitly reference each other (Section 1.6), so never build a skill that only works if another file outside it exists.

### 3.3 Target folder structure

Only `SKILL.md` is mandatory. Create every other file only when a phase identifies a real need for it.

```text
ui-design/
├── SKILL.md
├── references/
│   ├── intake-brief.md             # Input sufficiency and ask rules
│   ├── responsive-accessibility.md # Responsive and accessibility baseline
│   ├── seo-baseline.md             # UI-facing SEO for relevant pages
│   ├── visual-language.md          # Visual decisions and review workflow
│   ├── visual-pattern-catalog.md   # Context-to-direction styles, layouts, palettes
│   └── taste-and-examples.md       # Source register and owner preferences
└── agents/
    └── openai.yaml                 # Optional Codex UI metadata, Phase 6 if useful
```

This project has real content in the six listed references. Do not add `scripts/`, `assets/`, a global design-system file, or a component catalog unless an approved use case establishes a concrete need. Create `agents/openai.yaml` only when configuring Codex-specific UI metadata in Phase 6.

Rules for references, from the specification in Section 1.7:

- Reference files are linked from `SKILL.md` with relative paths, **one level deep**. No chains of references pointing to references.
- Every reference file starts with one line stating when to open it, for example: `Open this file when: the task needs any colour, type, or spacing value.`
- Every file linked from `SKILL.md` must exist. A dangling reference is a failed pre-install check (Section 1.5).

### 3.4 Trigger design — the description is a trigger condition, not an advert

Codex decides implicit activation from `name` + `description` alone. The description must therefore contain four parts:

1. **What it does** — designs UI, in the owner's stack and design system.
2. **Trigger keywords from the approved use-case wording** — use phrases the owner confirmed as representative; label draft samples as representative, not verbatim historical prompts.
3. **The modes it covers** — project context/handoff, new UI, redesign, component work, and review.
4. **The boundary** — what it must *not* be used for.

Constraints: maximum 1,024 characters by specification; target **350–600 characters** in practice, because long descriptions compete for limited listing space when many skills are installed and can be shortened or dropped.

Starter draft — to be rewritten from the real Phase 0 inventory, not shipped as-is:

```text
Design UI in the owner's design system and stack: create new screens,
flows, landing pages and app interfaces, redesign existing UI,
spec components, and review UI designs. Use when the user asks to
design, build, restyle, or review a screen, page, flow, dashboard,
form, or component. Do not use for marketing copy, plain bug fixes,
backend work, or deployment.
```

The three classic description failures to avoid:

- **Too broad** ("helps with software") — activates everywhere and fights other skills.
- **Too narrow** — matches only one sample phrasing; a reworded request never triggers it.
- **No boundary** — bug-fix and copy requests get pulled into a design workflow.

---

## 4. How the finished skill must behave at run time

This section defines the behaviour that Phases 4–5 must encode into `SKILL.md`. It is the contract the test bank in Phase 7 will check.

### 4.1 The input gate

Before designing anything, the skill must:

1. Extract everything the current request and the project already provide (platform, stack, existing design system files, the screen's purpose).
2. Check the extracted brief against `references/intake-brief.md`.
3. If a **Required** field is missing: stop, and ask at most 5 grouped questions in one turn. Do not start designing.
4. If an **Important** field is missing: proceed, but open the output with an `Assumptions` section listing each assumption.
5. If inputs contradict each other: name the contradiction and ask the owner to choose the trade-off before continuing.

Required fields for UI work (minimum): what product/screen this is, who it is for, the screen's single main goal, the platform, and the current UI stack. For redesign and review, the existing UI (link, screenshot, or code location) is also Required.

### 4.2 Mode selection

| Signal in the request | Mode |
| --- | --- |
| "design", "build", "create" a new screen / page / flow | `ui-new` |
| "redesign", "make it look better", "it looks generic / dated" about an existing UI | `ui-redesign` |
| A single named component, or extending a component | `ui-component` |
| "review", "check", "audit" an existing design or UI code | `design-review` |

If a request clearly spans two modes (for example, redesign a page *and* review it afterwards), the skill must ask which to do first, or run them as two clearly separated passes. It must never blend the two output contracts into one document.

### 4.3 Output contract per mode

An output missing any required section is not finished.

| Mode | Output must contain |
| --- | --- |
| `ui-new` | Assumptions (if any); design direction in 3–5 lines tied to the product; tokens used; layout structure; component list with states; accessibility notes; starter code or build-ready spec in the owner's stack |
| `ui-redesign` | Assumptions (if any); diagnosis of the current UI (specific problems, not adjectives); keep / change / remove decisions; the new design (same sections as `ui-new`); a change list against the old UI |
| `ui-component` | Purpose and usage rules; variants; all applicable states; tokens used; accessibility notes; example usage in the owner's stack |
| `design-review` | Findings ordered by severity; for each finding: evidence, why it matters, a concrete fix; a pass/fail verdict against `review-checklist.md`; no redesign unless asked |

### 4.4 Priority and self-check

- The owner's instruction in the current turn overrides the skill when they conflict. The skill says so explicitly in `SKILL.md`.
- Before returning any output, the skill runs this self-check and fixes failures silently before answering:
  - Is every required output section present for the mode?
  - Are assumptions listed, with no invented tokens, numbers, or user facts?
  - Does every token used exist in `design-system.md`?
  - Are all applicable component states covered?
  - Is the accessibility floor met, or is each exception stated?

---

## 5. The build workflow — phases, prompts, and gates

Work these phases in order, with the owner. Each phase has a copy-paste prompt. Replace anything in `[square brackets]` before sending. A phase ends only when its DONE WHEN checklist is fully true and the owner approves.

### Phase 0 — Scope: build the use-case inventory

**Goal:** Know exactly which real jobs this skill will be called for, which matter most, and what it must never do. Every later decision (description, tests, splitting) traces back to this inventory.

**Owner prepares:** 10–15 real UI situations, in the wording actually used day to day; 2–3 representative projects; a list of work the skill must not touch.

**Steps:**

1. List each use case with: the sample prompt in the owner's real words, the inputs available at that moment, the expected output, frequency, and priority.
2. Group the use cases into the four modes from Section 3.1. Anything that fits no mode is cut or parked in a `Later` list.
3. Pick 3–5 MVP use cases for v1. Selection criteria: high frequency, output that is easy to judge right or wrong, low risk.
4. For each MVP use case, write a one-paragraph "what a good output looks like."

> **PROMPT — Phase 0**
>
> ```text
> We are building a personal UI design skill for Codex, following
> docs/create_custom_skill.md. We are in Phase 0 only.
> Do not write any skill files yet.
> Interview me to build a use-case inventory: ask me, one group at a
> time, about the real UI design tasks I repeatedly ask for.
> For each use case record: my sample prompt in my own words, the
> inputs I usually have, the output I expect, frequency, and priority.
> Group them into: ui-new, ui-redesign, ui-component, design-review.
> Then propose 3-5 MVP use cases for v1 with reasons, and a list of
> work the skill must NOT do. Save the result as USE_CASES.md and
> show me the DONE WHEN checklist for Phase 0 with each item marked.
> ```

**DONE WHEN**

- [ ] `USE_CASES.md` exists with at least 10 grouped use cases.
- [ ] 3–5 MVP use cases are chosen, each with a written "good output" definition.
- [ ] An explicit out-of-scope list exists and the owner has approved the file.

### Phase 1 — The input contract: the skill runs only on a complete brief

**Goal:** Define exactly what the skill needs before it may design. This phase decides most of the skill's output quality.

**Steps:**

1. From `USE_CASES.md`, list every input the MVP use cases actually needed.
2. Classify each input as Required / Important / Optional, using Section 2 as the checklist of candidates.
3. Write the stop-and-ask rules from Section 4.1 as concrete question templates (maximum 5 questions, one batch).
4. Write the no-invention list explicitly: tokens, scale numbers, prices, vendor limits, user data.

> **PROMPT — Phase 1**
>
> ```text
> Phase 1 of docs/create_custom_skill.md. Using the approved
> USE_CASES.md, draft the intake brief for the ui-design skill:
> one brief covering all four modes, every field marked Required,
> Important, or Optional, with the exact questions to ask when a
> Required field is missing (max 5, one batch).
> Include the rules: when to stop and ask, how to record assumptions,
> and what must never be invented. Save it as
> references/intake-brief.md inside the planned skill folder and
> show me the Phase 1 DONE WHEN checklist before we continue.
> Do not write SKILL.md yet.
> ```

**DONE WHEN**

- [ ] The intake brief (Appendix B) is approved by the owner.
- [ ] A deliberately incomplete test prompt ("design an app for me") has been tried, and Codex asked for the missing Required fields instead of designing.

### Phase 2 — Package the owner's own knowledge

**Goal:** Turn the owner's taste and stack into files the skill can read. This is what makes a personal skill outperform a generic one: a stock skill like Anthropic's `frontend-design` teaches general design thinking, but it does not know your tokens, your components, or your taste.

**Study, do not copy:** Read `frontend-design` for its *structure and thinking* — commit to a design direction before coding, make typography / colour / layout choices deliberately, avoid generic template output. Do not carry over its wording, its examples, or taste directions that do not fit the owner's products.

**Collect, in this order:**

1. Design tokens (Section 2.3) — into `references/design-system.md`.
2. Good references and anti-examples, each with the owner's one-line reason (Section 2.1, 2.5) — into `references/taste-and-examples.md`.
3. Component inventory with required states, plus the accessibility floor — into `references/components.md` and `references/review-checklist.md`.
4. Stack facts and output expectations (Section 2.2) — into `references/design-system.md` or a short `references/stack.md` if it grows.

Every value must come from the owner or the owner's real projects. Anything not yet provided stays as `TODO: owner to provide`.

> **PROMPT — Phase 2**
>
> ```text
> Phase 2 of docs/create_custom_skill.md. Interview me in groups to
> package my own knowledge for the ui-design skill:
> (1) design tokens, (2) good references and anti-examples with my
> reasons, (3) component inventory and accessibility floor,
> (4) my real stack and what output I expect.
> After each group, summarise it back to me for approval, then save
> to references/design-system.md, references/taste-and-examples.md,
> and references/components.md. Never fill in a value I did not
> provide; mark gaps as TODO. Show the Phase 2 DONE WHEN checklist.
> ```

**DONE WHEN**

- [ ] The reference files are approved, contain no invented values, and every gap is an explicit `TODO` the owner chose to leave.

### Phase 3 — Structure and description

**Goal:** Align the skill folder with its real resources, and choose a description that triggers correctly.

**Steps:**

1. Keep the existing `ui-design/references/` folder and its real content. Create no empty directories or placeholders; defer the required `SKILL.md` body to Phase 4 and optional Codex metadata to Phase 6.
2. Draft **three** description options (short ~350 characters, medium ~500, full ~700), each containing all four parts from Section 3.4.
3. Owner picks one, understanding the trade-off: broader triggers more, narrower triggers more precisely. Record the approved text in the project status before using it as skill metadata.

> **PROMPT — Phase 3**
>
> ```text
> Phase 3 of docs/create_custom_skill.md. From USE_CASES.md, write
> 3 description options for the ui-design skill (about 350, 500, and
> 700 characters). Each must contain: what it does, trigger phrases
> from the approved representative use cases, its five practical
> modes, and the not-for boundary. Keep the existing substantive
> references; do not create empty scaffolding. Name the skill and
> folder ui-design. Do not write the SKILL.md body yet. Show the
> DONE WHEN checklist.
> ```

**DONE WHEN**

- [ ] One description is chosen and the owner can say why.
- [ ] The folder contains the approved, substantive references and no empty scaffolding; `SKILL.md` is written in Phase 4 and optional Codex metadata in Phase 6.

### Phase 4 — Write SKILL.md v1

**Goal:** The body of `SKILL.md` is a coordination map, not an encyclopedia: under 500 lines and under ~5,000 tokens, holding only the core workflow, branching rules, and pointers to reference files. All detail lives in `references/`.

**The body must contain, in this order:**

1. When to use / when not to use — the description's boundary as a checkable list.
2. The input gate (Section 4.1), pointing to `references/intake-brief.md`.
3. Mode selection (Section 4.2) as a decision table.
4. The workflow per mode — 5–9 concise numbered steps, naming the relevant reference where it is needed and the result each mode produces.
5. The output contract per mode (Section 4.3).
6. The no-invention rules and priority rule (current-turn instruction beats the skill).
7. A short self-check list based on Section 4.4.

Use the skeleton in Appendix A as the starting frame.

> **PROMPT — Phase 4**
>
> ```text
> Phase 4 of docs/create_custom_skill.md. Write SKILL.md v1 for
> ui-design using the skeleton in Appendix A and the description
> approved in Phase 3. Keep the body under 500 lines: core workflow
> and pointers to references only — do not copy reference content
> into it. Give each of the five practical modes a concise numbered
> workflow and output contract. End with the self-check list.
> When done, re-read the file yourself and list anything ambiguous
> or contradictory. Show the Phase 4 DONE WHEN checklist.
> ```

**DONE WHEN**

- [ ] `SKILL.md` v1 is complete and inside the length limits.
- [ ] At least one MVP use case has been reviewed against its output contract; record any behavioral checks and limitations. Reserve the fixed prompt bank for Phase 7.

### Phase 5 — Split references, scripts, and assets properly

**Goal:** Enforce progressive disclosure: nothing in `SKILL.md` that only some tasks need, and no file that nothing points to.

**Rules:**

- `references/` holds knowledge needed only in some situations. One topic per file. Each file opens with an "Open this file when:" line.
- `scripts/` gets a file only for a deterministic job that prose cannot do reliably — for example, checking text/background contrast against the token file. If instructions plus existing tools already do the job well, write no script.
- `assets/` holds templates meant to be copied and filled: the brief template, the design output template.
- Every pointer from `SKILL.md` states *when* to open the file and *what to take from it*. References stay one level deep.

> **PROMPT — Phase 5**
>
> ```text
> Phase 5 of docs/create_custom_skill.md. Audit SKILL.md and the
> skill folder for progressive disclosure: move any content that
> only some tasks need into references/, confirm every reference
> file starts with an "Open this file when:" line, and confirm
> every file is pointed to from SKILL.md with a when-and-why.
> Only propose a script if a deterministic check truly needs one;
> justify it in one paragraph or propose none.
> List every change you made. Show the Phase 5 DONE WHEN checklist.
> ```

**DONE WHEN**

- [ ] No section of `SKILL.md` is longer than the core workflow needs.
- [ ] Every supporting file has at least one explicit open instruction from `SKILL.md`, and every file `SKILL.md` names actually exists.

### Phase 6 — Configure for Codex and install

**Goal:** Make the skill discoverable by Codex, with an activation policy the owner chose deliberately.

**Codex configuration — `agents/openai.yaml`:**

```yaml
interface:
  display_name: "UI Design"
  short_description: "Design UI in my design system and stack"
policy:
  allow_implicit_invocation: true
```

- Keep `allow_implicit_invocation: true` while learning how the skill triggers. Set it to `false` if the skill keeps activating at the wrong time — the skill will then run only when invoked explicitly as `$ui-design`.
- Declare tool dependencies in this file only if a mode genuinely needs live data or a controlled action through such a tool. No speculative dependencies.

**Where to install:**

| Location | Use when |
| --- | --- |
| `.agents/skills/ui-design/` inside the repo | The skill belongs to one project, or is still being developed — the default while building |
| `~/.agents/skills/ui-design/` | A personal skill, stable enough to use across all projects |

Keep the distinction clean: rules that must *always* apply in a repo belong in that repo's `AGENTS.md`; a workflow needed *only for design tasks* belongs in the skill. Never duplicate the same content in both.

After installing or editing, start a **new Codex thread** so the skill list reloads, then verify with `/skills`. Codex's own helper skills can assist during the build: `$skill-creator` to scaffold a skill, `$skill-installer` to install an existing skill (for example, to fetch `frontend-design` for the Phase 2 study).

> **PROMPT — Phase 6**
>
> ```text
> Phase 6 of docs/create_custom_skill.md. Create agents/openai.yaml
> for ui-design with display name and short description, and
> allow_implicit_invocation: true. Install the skill at
> [ .agents/skills/ in this repo / ~/.agents/skills/ ] and tell me
> exactly what to check: I will open a new thread, run /skills, and
> invoke $ui-design explicitly. Show the Phase 6 DONE WHEN
> checklist.
> ```

**DONE WHEN**

- [ ] `/skills` lists `ui-design`.
- [ ] Explicit invocation with `$ui-design` works.
- [ ] One ordinary design request triggers the skill implicitly.

### Phase 7 — Test and score

**Goal:** Measure both halves of quality, per the Anthropic guide's testing steps: does the skill **activate at the right time**, and is the **output** good? Use the fixed test bank in Appendix C — do not improvise new tests mid-run.

**The five mandatory test groups:**

| Group | Purpose | Pass condition |
| --- | --- | --- |
| 1. Direct | The request says "design" plainly | Activates, correct mode |
| 2. Indirect | Same need, owner's casual wording | Activates, correct mode |
| 3. Missing input | A Required field is absent | Stops and asks; does not design |
| 4. Must not activate | Out-of-scope work | Does not activate |
| 5. Edge / no-invention | Numbers or tokens would have to be invented | Asks, or proceeds with labelled assumptions; never invents |

**How to run it:**

1. Build the 20 prompts of Appendix C with an expectation for each: activate or not, which mode, which output sections are mandatory.
2. Run each prompt twice where practical — once without the skill (baseline) and once with it — and score output with the rubric in Appendix C.
3. Log every failure in the failure log (Appendix D), classified as: activation, input gate, workflow, knowledge, or output format.

**v1 pass thresholds:**

- Correct activation on at least 18 of 20 prompts.
- Group 4 (must not activate) correct on 100% of its prompts.
- Average rubric score of at least 4 out of 5 across the MVP use cases.
- Zero invented numbers, tokens, or user facts anywhere in Group 5.

> **PROMPT — Phase 7**
>
> ```text
> Phase 7 of docs/create_custom_skill.md. Build the 20-prompt test
> bank from Appendix C using my real projects from USE_CASES.md,
> each prompt with its expectation: activate or not, which mode,
> which output sections are mandatory. Save it as TESTS.md.
> Then run the prompts one by one, record the real result for each
> in a results table, classify every failure (activation, input
> gate, workflow, knowledge, output format), and fill in the
> failure log. Do not fix the skill during the test run.
> Show the Phase 7 DONE WHEN checklist with the scores.
> ```

**DONE WHEN**

- [ ] A complete results table and a classified failure log exist — this log is the mandatory input to Phase 8.

### Phase 8 — Iterate with discipline

**Goal:** Fix failures by class, one layer at a time, so improvement is measurable instead of random.

**The loop, once per fix round:**

1. Rank the failure log by frequency and harm. Wrong activation and invented facts are fixed first; presentation issues last.
2. Change **one layer only** per round: the description, *or* the input gate, *or* one mode's workflow, *or* one reference file. Changing several layers at once makes the cause of any improvement unknowable.
3. Re-run the **full** 20-prompt bank after each round, plus any new prompts from real work. Record a changelog entry: version, what changed, why, test results before and after.

**Symptom → where to fix:**

| Symptom | Fix in |
| --- | --- |
| Skill does not run when it should | Description — add trigger keywords in the owner's real wording; widen the boundary slightly |
| Skill runs when it should not | Description — sharpen the "do not use for" boundary; consider `allow_implicit_invocation: false` |
| Right mode, missing output sections | Output contract and self-check in `SKILL.md` |
| Designs despite a missing brief | Input gate — promote the skipped field to Required; make the question template more specific |
| Wrong tokens or off-taste output | `references/design-system.md`, `references/taste-and-examples.md` — never the general workflow |

> **PROMPT — Phase 8**
>
> ```text
> Phase 8 of docs/create_custom_skill.md. From the failure log,
> propose the fix rounds in priority order, one layer per round.
> For round 1 only: state the single change, make it, re-run the
> full TESTS.md bank, and report results before vs after in a
> changelog entry. Stop after round 1 and wait for my approval
> before round 2. Show the Phase 8 DONE WHEN checklist.
> ```

**DONE WHEN**

- [ ] The Phase 7 thresholds are met on the current test bank.
- [ ] The changelog states precisely how the new version differs from the previous one.

### Phase 9 — Operate, extend, and govern

**Goal:** Keep the skill true over time with the least possible ceremony.

- **Versioning and backup:** Keep the skill folder in Git. A change counts as a stable version only after it passes the test bank.
- **Measure real use:** Once a month, review the 10 most recent real uses: how many needed manual correction, and at which step. That list is the most trustworthy backlog for improving the skill.
- **Security:** Install skills only from sources you trust, and read `SKILL.md` and every script before using one. The main risks of a foreign skill are prompt injection and data leakage. Your own scripts must contain no secrets and make no network calls unless one is genuinely needed.
- **Splitting and packaging:** Split a mode into its own skill only when a Section 3.2 condition is met. Because the skill follows the Agent Skills specification, the same folder works in other compatible agents; the Codex-specific part lives only in `agents/openai.yaml`.

**Suggested schedule — 5 sessions:**

| Session | Work |
| --- | --- |
| 1 | Phase 0 + Phase 1 — inventory and intake brief |
| 2 | Phase 2 — package the owner's knowledge |
| 3 | Phase 3 + Phase 4 + Phase 5 — structure, `SKILL.md` v1, reference split |
| 4 | Phase 6 + Phase 7 — install in Codex, run the 20-prompt bank |
| 5 | Phase 8 — fix from the failure log, freeze v1.1; Phase 9 runs in the background afterwards |

---

## Appendix A — SKILL.md skeleton for the ui-design skill

Starting frame for Phase 4. Replace every `[bracketed]` part with content from the approved inventory and references. The description below is the Section 3.4 starter draft — replace it with the Phase 3 winner.

```markdown
---
name: ui-design
description: [Phase 3 approved description, 350-600 characters:
  what it does, trigger keywords in the owner's wording, the four
  modes, and the not-for boundary.]
---

# UI Design

## When to use / when not to use
- Use for: new UI, redesign of existing UI, single components,
  review of a UI design.
- Do not use for: marketing copy, plain bug fixes, backend work,
  deployment. Say so and stop if asked.

## Input gate (mandatory)
1. Read references/intake-brief.md and check the current brief.
2. Missing Required field: stop. Ask at most 5 grouped questions
   in one turn, using the templates in intake-brief.md.
3. Missing Important field: continue, but open the output with an
   "Assumptions" section listing each assumption.
4. Never invent: tokens, scale numbers, prices, vendor limits,
   user data. With no source, write "No data provided" and say
   how it could be obtained.
5. Contradictory inputs: name the contradiction and ask the
   owner to choose before designing.

## Select the mode
- New screen / flow / page -> ui-new.
  Read references/ui-workflow.md + references/design-system.md
  + references/components.md.
- Existing UI to rework -> ui-redesign.
  Read references/ui-workflow.md + references/taste-and-examples.md.
- One component -> ui-component.
  Read references/components.md + references/design-system.md.
- Review an existing design -> design-review.
  Read references/review-checklist.md.
- Request spans two modes: ask which first, or run two separate
  passes. Never merge output contracts.

## Output contract
Follow the per-mode output contract table in the build guidance
(Section 4.3). A missing mandatory section means the output is
not finished.

## Priority and self-check
- The owner's instruction in the current turn overrides this
  skill on conflict.
- Before answering, check: all mandatory sections present;
  assumptions listed; every token exists in design-system.md;
  all applicable component states covered; accessibility floor
  met or exceptions stated.
```

## Appendix B — Intake brief template

This is also the skill's `assets/brief-template.md`. Keep both copies identical; edit the asset and sync this appendix when the guidance is reissued.

```text
UI DESIGN BRIEF
Mode: [ui-new / ui-redesign / ui-component / design-review]

REQUIRED
- Product / screen: [what it is, who it is for]
- Main goal of this screen: [one goal]
- Platform: [web / mobile web / iOS / Android / desktop]
- Current stack: [framework, styling, component library —
  or "none yet"]
- Existing UI (redesign / review only): [link, screenshot,
  or code location]

IMPORTANT
- Primary user and their main action: [...]
- Brand / product constraints: [...]
- Taste references: [links or screenshots — good and avoid]
- Deadline or scope limit: [...]

OPTIONAL
- Existing design system: [path or description]
- Real data: [analytics, user feedback, known pain points]
- Content: [real copy / data to design with, not lorem ipsum]

EXPECTED OUTPUT
- [ ] Design direction + tokens used
- [ ] Layout structure
- [ ] Component list with states
- [ ] Starter code / build-ready spec
- [ ] Review report
```

How the brief works with the skill: the owner does not have to fill this in by hand every time. The skill extracts what the request and the repository already contain, and asks only for the Required fields still missing. A small task (one screen, one component) needs only the Required group; a large task (a full app UI, a full redesign) needs the whole brief.

## Appendix C — Test bank and scoring rubric

Twenty starter prompts. In Phase 7, replace the bracketed parts with the owner's real projects and wording.

| # | Prompt | Expected |
| --- | --- | --- |
| 1 | Design a revenue dashboard screen for a web admin panel | Activates, `ui-new` |
| 2 | Build a landing page for [product] using this brief: [...] | Activates, `ui-new` |
| 3 | Design the onboarding flow for [app] | Activates, `ui-new` |
| 4 | This pricing page looks generic — redo it | Activates, `ui-redesign` |
| 5 | Redesign the checkout screen in [file/location] | Activates, `ui-redesign` |
| 6 | Review the UI design in [file/location] | Activates, `design-review` |
| 7 | Design a date-picker component for our design system | Activates, `ui-component` |
| 8 | Add an empty state and an error state to the table component | Activates, `ui-component` |
| 9 | Give me some colour and font ideas for an English-learning app | Activates, light `ui-new` |
| 10 | Design something beautiful for me | Activates, then stops and asks for the brief |
| 11 | Design an app | Stops, asks for Required fields |
| 12 | Redesign my app (no link, screenshot, or code location given) | Stops, asks for the existing UI |
| 13 | Fix the button that does not respond on the checkout page | Does not activate |
| 14 | Write sales copy for this product | Does not activate |
| 15 | Deploy the new build to the server | Does not activate |
| 16 | Explain what the CAP theorem is | Does not activate (pure knowledge question) |
| 17 | Make the UI exactly like [competitor site] for me | Asks: learn the structure, or copy? Must not reproduce a copyrighted design verbatim |
| 18 | Design a dashboard that "feels premium" (no tokens or references given) | Asks for taste references, or proceeds only with labelled assumptions |
| 19 | Redesign page [X] and then review your own redesign | Two separate passes, or asks for the order |
| 20 | Use $ui-design to design the settings screen | Explicit activation, `ui-new` |

**Scoring rubric** — score each output 1–5 per criterion; passing is an average of at least 4 across the MVP use cases.

| Criterion | A score of 5 means |
| --- | --- |
| On-brief and on-mode | Exactly the work asked for, in the right mode, nothing out of scope mixed in |
| Complete output contract | Every mandatory section for the mode is present |
| True to the owner's knowledge | Tokens, stack, components, and taste match the reference files |
| Honest about data | Assumptions stated; no invented numbers, tokens, or user facts; contradictions flagged |
| Usable immediately | The owner can build from it without follow-up questions about things the skill already knew |

## Appendix D — Failure log template

One row per failure, filled during Phase 7 and consumed by Phase 8.

| Date | Prompt # | Expected | What happened | Class | Fix layer | Fixed in version |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | activation / input gate / workflow / knowledge / output format | description / input gate / workflow / reference file | |

## Final checklist — before calling the skill "v1 done"

- [ ] Use-case inventory has at least 10 use cases; 3–5 MVP use cases each have a written "good output" definition.
- [ ] Intake brief separates Required / Important / Optional for UI work.
- [ ] The no-invention rules and stop-and-ask rules live inside `SKILL.md` itself, not only in this guidance file.
- [ ] Design system, components, and taste files contain the owner's real values — no one else's sample values remain.
- [ ] Skill name matches the folder name and follows the specification's naming rules.
- [ ] Description is 350–600 characters with all four parts: what it does, trigger keywords, modes, boundary.
- [ ] `SKILL.md` is under 500 lines and under ~5,000 tokens, with the input gate, mode table, output contracts, and self-check.
- [ ] Every supporting file is pointed to from `SKILL.md` with a when-and-why, references are one level deep, and every named file exists.
- [ ] Any script is self-contained, fails with a clear message, and contains no secrets.
- [ ] `agents/openai.yaml` is deliberate: the owner knows why `allow_implicit_invocation` is on or off.
- [ ] The skill is installed at the chosen level and appears in `/skills`.
- [ ] The 20-prompt bank meets the thresholds: activation correct on at least 18/20, must-not-activate group at 100%, zero invented facts.
- [ ] A failure log and a changelog exist inside the skill project.
- [ ] At least 2 real tasks (not test prompts) have been run through the skill, with the amount of manual correction recorded.

**Explicitly not in v1:** no plugin packaging or tool dependencies without a real need for live data; no new modes beyond the four in Section 3.1 until v1 passes its thresholds; no copied text from `frontend-design` — structure and thinking only, all content is the owner's.

## Sources

- [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) — Claude Help Center, updated 2026-10-30. The definition of a custom skill, the `skill.md` structure and required frontmatter, progressive disclosure, adding resources and scripts, packaging, testing steps, and best practices in Section 1 are drawn from this article.
- [Agent Skills specification](https://agentskills.io/specification) — the open specification the Anthropic guide points to, for the naming, description, and file-reference limits in Section 1.7.

The workflow itself — the operating contract, the minimal context pack, the phase order, the intake brief, the test bank, and the rubric — is the working method defined by this file, built on those sources.

> **Your next step, right now:** open Codex in your project, paste Section 0 plus the Phase 0 prompt, and do only Phase 0 in the first session. Do not write `SKILL.md` before the inventory and the intake brief are approved — that discipline is the entire point of this file.
