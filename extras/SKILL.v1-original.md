---
name: "plain-human-docs"
description: "Rewrite AI-sounding product docs (PRDs, specs, Confluence pages) into plain B2-level English that reads human and scans easily, without losing any content, IDs, links or decisions."
---

# Plain human docs

Turn a dense, AI-sounding product document into one that reads like a person wrote it, in plain CEFR B2-level English, so that a busy or easily distracted reader (including readers with ADHD and non-native English speakers) can follow it on the first read. Every fact, rule ID, link, decision, owner and open question must survive.

The target style, learned from a real before/after (Experience Definition v3 -> v4):

- Plain B2 English. Short sentences. One idea per sentence. Common words.
- A named actor in each sentence: Spec, the user, the reviewer, Product, Design, Engineering.
- Structure stays: same sections, tables, expands, panels, links.
- Short bold labels only where they name a real concept the team refers to.
- Unknowns and conflicts are said out loud, not softened.

## Hard rules

1. Never lose content. Keep every fact, number, name, rule ID (DWN-1-5, DEC-2, PRD D-3...), link, decision, owner, open question, scope note and caveat.
2. Never change meaning. If a simpler wording could shift meaning, keep the original wording or ask.
3. Write at CEFR B2 level (see below). This applies to every sentence you write, including table cells and labels.
4. Never overwrite the original. Work on a copy (new draft/page or new file) unless the user explicitly asks to edit in place.
5. Do not add new content the source does not support: no TL;DR panels, "What we need from you" boxes, status lozenges (OPEN/DONE), "Next step" lines, time estimates or summaries, unless the user asks for them.
6. Keep the document's language. This skill writes English; if the source is in another language, ask first.

## B2 plain English

B2 means a reader with good working English understands the text without a dictionary, but the text is not childish. Rules:

- Vocabulary: use words a B2 reader knows from work and daily life. Avoid C1/C2 and literary words (e.g. surface as a verb, leverage, facilitate, holistic, salient, nuance, provenance, efficacy, mitigate, articulate, disclose, delineate, commensurate). Replace them with plain words: show, use, help, complete, detail, where it came from, works, reduce, explain, tell, describe, matching.
- Keep project and domain terms the team uses (BOM, submittal, master, spec, PRD, rewrite-first, red flag, re-analysis, QA). Do not "simplify" a defined term into something vaguer.
- No idioms, metaphors or phrasal verbs with unclear meaning (circle back, move the needle, at the end of the day, boil down to, flesh out). Use the literal verb.
- Prefer common phrasal verbs only when they are clear (find out, set up, come back).
- Grammar: mostly present simple, "will", "can", "need to", "should". Avoid long stacks of subordinate clauses, inversions and nominal chains ("stale-export policy relationship definition").
- Sentence length: aim for 8 to 15 words, hard limit about 20. A table cell can hold two or three short sentences.
- Active voice with a clear actor. Passive is fine only when the actor truly does not matter.
- Contractions are fine in moderation (don't, won't, isn't). Keep the tone neutral and professional.

Quick self-test for each sentence: could a colleague with good but non-native English read it once, aloud, and explain it back? If not, rewrite it.

## Workflow

### Step 1. Read everything and build a fact inventory

Read the whole source. For Confluence, read it as HTML so panels, expands, status macros, links and table widths are visible (Markdown loses macros).

Write a private inventory before editing:

- Rule and decision IDs, with what each one says
- Links (title -> URL)
- Roles and owners (who leads what)
- Decisions, open questions, hypotheses
- Contradictions between sources (e.g. "PRD says accepted parts, catalog says recommended parts")
- Caveats and scope limits ("not validated", "not a delivery plan", "first-release scope is open")

You will check the rewrite against this list in Step 5.

### Step 2. Remove AI tells

Fix these on sight:

- Not X but Y / "rather than" contrasts that add weight but no claim. State the point.
- Stacked qualifiers and ceremonial hedges on every sentence. Keep one clear caveat where it matters.
- Inflated or abstract words: surface, leverage, ensure, robust, crucial, key (adj.), facilitate, holistic, meaningful, efficiently, artifacts, provenance, disclose progressively.
- Shallow -ing tails ("..., ensuring X", "..., highlighting Y").
- Dashes as connectors. Use a period, comma, colon or parentheses. Keep hyphens and en dashes inside IDs and ranges (ING-1-3, DWN-1-5).
- "Imagine that..." and other staged openers. Start with the content.
- One-line closers that repeat the paragraph.
- Telegraphic fragments with semicolons ("Faster entry; categories may not capture nuance."). Write a full short sentence.
- Writing about the document instead of its subject, unless it tells the reader how to use the page.

Do NOT apply these blanket rules (they damage specs): delete all adverbs, never use three items, never start with Wh- words, no passive anywhere. Keep a list of three when there are three real things.

### Step 3. Make it plain (B2)

- Apply the B2 rules above to every sentence.
- One idea per sentence. If "and" joins two separate actions or claims, split it.
- Turn abstract nouns into actions: "Recovery from failure" -> "If the export fails, help them fix it."
- Name the actor: "Manual edits trigger re-analysis" -> "If the user edits the spec, Spec runs the analysis again."
- Replace jargon the reader may not share with the plain action, unless it is a defined project term.

### Step 4. Make it easy to scan

- Keep the existing headings, tables, expands and panels. Use sentence-case headings that say what the section holds ("The two journeys", "Open decisions", "How we'll know it works").
- Keep short bold labels only when they name a concept: "Purpose.", "Evidence boundary.", principle names ("Trust before conversion."), "Hypothesis:", decision IDs ("D1 · Spec -> BOM"). Do not bold random phrases.
- Mark unknowns with the plain prefix "Open question:".
- State contradictions as separate sentences, then the needed decision: "The PRD summary says accepted parts go to the BOM. The rules catalog says recommended parts. We need to choose one."
- Put the decision or constraint before the explanation when a cell or paragraph has both.
- Make ownership explicit: "Only Product can change the requirement itself." beats "Changing the requirement itself needs Product agreement."
- Group related links into one line near the top.
- Extra bold for reading anchors is opt-in. If the user asks for it, bold 1 to 2 meaningful anchors per paragraph or table cell (the core need, action, open item or conflict), never whole sentences, and never decoration. Ask whether they want anchors for skimming ("what each block is about") or for decisions ("what is open, disputed or owned").

### Step 5. Verify before saving

1. Walk the fact inventory line by line. Every item must appear in the rewrite with the same meaning.
2. Check every link still points to the same URL.
3. Check rule IDs and ranges are unchanged.
4. Re-read for surviving AI tells: contrasts, closers, dashes, stacked hedges, semicolon fragments.
5. Re-read for B2: rare words, idioms, sentences over about 20 words, long clause stacks.
6. Note every place where wording changed enough that meaning could shift. Report these to the user.

## Before and after (from the real document)

Before: "Define how Spec should work for its users, surface experience risks and support shared decisions before delivery."
After: "It describes how Spec should work for its users, where problems can happen, and what we need to decide before delivery."

Before: "PRD summary says accepted parts; catalog says recommended parts. Agree which pending or edited proposals carry over and what the estimator does without quantities."
After: "The PRD summary says accepted parts go to the BOM. The rules catalog says recommended parts. We need to choose one. Then we need to decide what happens to pending or edited proposals, what the estimator does when quantities are missing, and when users learn that they need a project."

Before: "Manual edits trigger re-analysis; unchanged decisions are retained."
After: "If the user edits the spec, Spec runs the analysis again. It keeps the decisions for text that did not change."

Before: "Rewrite-first has an acknowledged credibility risk."
After: "The PRD already says there is a risk that users won't trust the rewrite-first approach."

Before: "Free text | Rich feedback, potentially slow."
After: "Free text | Detailed feedback, but slow."

Before: "Changing the requirement itself needs Product agreement."
After: "Only Product can change the requirement itself."

Before: "Explain output contents and recovery from failure."
After: "Before export, tell users what the file will contain. If the export fails, help them fix it."

Before: "Investigate mixed-discipline manuals."
After: "Open question: manuals that cover more than one discipline."

Before: "Review implementation with QA and evaluate outcomes after release."
After: "Review the build with QA, then check the results after release."

## Confluence specifics (Atlassian tools)

- Read with draft=true when the page is an unpublished draft. Drafts often have no published version and no parent.
- Create the copy as a new draft page in the same space (draft=true). Title: original title plus a suffix the user chooses, or the next version number (v3 -> v4).
- Use HTML, not Markdown, so panels, expands, status macros and column widths survive. Copy data-colwidth and breakout attributes.
- For small follow-up edits on an existing draft, use granular edits (replaceNode, insertNodeAfter, deleteNode) by data-local-id, and keep the local IDs. Run a dryRun first if unsure.
- An unpublished draft opens at /wiki/pages/resumedraft.action?draftId=<id>, not at /pages/<id>. Give the user that link.
- The connector cannot delete pages. Tell the user how to delete manually (••• -> Delete draft, or Profile -> Drafts).

## Report to the user

Keep it short:

1. Link to the new copy.
2. What changed, in 3 to 5 bullets (style, not a list of every sentence).
3. What was kept: content, IDs, links, structure.
4. Every wording change that could shift meaning, quoted before -> after, with an offer to restore the original.