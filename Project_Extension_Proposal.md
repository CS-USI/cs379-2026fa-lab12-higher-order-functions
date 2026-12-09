# Project Extension Proposal
## CS 379: Programming Languages (Fall 2026)
### Due: submitted alongside Lab 12; confirm the exact Blackboard deadline before submission

---

### Purpose
By this point in the semester your USILang interpreter already has a lexer, parser, symbol table, static/dynamic scoping, activation records, parameter passing and closures, VTable dispatch, a garbage collector, and channels (PA 1–PA 10). Weeks 14–15 are yours to extend **your own** interpreter with one custom language feature of your choosing. This proposal is not the implementation - it is the design contract you'll be held to in the Week 14 draft review and the Week 15 capstone. Get the design right now, while changing your mind only costs a paragraph instead of a rewritten parser.

This is a short, focused document. It is graded as part of the Week 12 Virtual Lab component (see `Grading_Protocol.md`) on completeness and technical feasibility - not on ambition or polish. A small, correctly-scoped feature is a stronger proposal than a large, vague one.

---

### What You Must Submit
A single Markdown or PDF document containing all four sections below.

**1. Feature Selection**
State the one custom feature you will add. Pick something whose implementation touches at least two pipeline stages - a single-token change to the lexer with no parser or interpreter impact is too small for this track. Example feature ideas (pick one of these, or propose your own with instructor approval before the proposal deadline):
- A pipe operator (`|>`) for chaining function calls
- List comprehensions (`[x * 2 for x in list if x > 0]`)
- `const` / immutable variable declarations with compile-time reassignment errors
- Pattern matching / `match` expressions
- String interpolation (`"Hello, ${name}"`)
- Optional chaining (`obj?.field`)
- A custom operator (e.g., a null-coalescing `??` operator)

**2. BNF Grammar Diff**
Show the **current** relevant grammar rule(s) from your PA 1 grammar specification, and the **modified/new** rule(s) needed to support your feature, in diff style:
```
  <expression> ::= <term> ( ("+" | "-") <term> )*
+ <expression> ::= <pipe-expr>
+ <pipe-expr>  ::= <term> ( "|>" <call-expr> )*
```
Every new nonterminal you introduce must be fully defined - no dangling references to rules that don't exist yet.

**3. Example Programs**
Write **2–3 short USILang programs** that use your feature, each with its expected output or behavior stated explicitly. At least one example should exercise an edge case (e.g., an empty list comprehension, a pipe chain of length one, a `const` reassignment that should raise an error).

**4. Pipeline Impact Statement**
List every pipeline stage your feature touches, and one to two sentences describing the change at each stage:

| Stage | Touched? | What Changes |
| :--- | :--- | :--- |
| Lexer (PA 2) | Y/N | e.g., new token type for `\|>` |
| Parser (PA 3) | Y/N | e.g., new grammar rule and AST node |
| Symbol Table (PA 4) | Y/N | e.g., `const` bindings need a mutability flag |
| Scoping (PA 5) | Y/N | |
| Activation Records (PA 6) | Y/N | |
| Parameters/Closures (PA 7) | Y/N | |
| VTable Dispatch (PA 8) | Y/N | |
| Garbage Collector (PA 9) | Y/N | |
| Channels (PA 10) | Y/N | |

Be honest here - a feature that claims to touch nothing but the lexer usually means the design hasn't been thought through yet, and it will show in the Week 14 draft review.

---

### 🚀 Submission
1. One document (`Extension_Proposal.pdf` or `.md`) containing all four sections above.
2. Submitted alongside Lab 12's deliverables by the deadline shown in Blackboard.

This proposal is the baseline you will be reviewed against in `Extension_Draft_Review.md` (Week 14) and graded against in `Capstone_Final_Submission.md` (Week 15) - keep a copy.
