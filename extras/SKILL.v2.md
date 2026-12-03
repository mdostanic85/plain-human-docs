---
name: "plain-human-docs"
description: "Rewrite any AI-sounding or dense document (Confluence PRDs and specs above all, but also Google Docs, Notion pages, Jira tickets, Word, PDF, Markdown files or pasted text) into plain B2-level English that reads human and scans easily, without losing any content, IDs, links, requirements or decisions. Use when the user asks to rewrite, simplify, humanize, clean up or make readable a PRD, spec, Confluence page or other document, or pastes a Confluence or document link and asks to make it plain."
---

# Plain human docs

Turn a dense, AI-sounding document into one that reads like a person wrote it, in plain CEFR B2-level English, so that a busy or easily distracted reader (including readers with ADHD and non-native English speakers) can follow it on the first read. Every fact, rule ID, requirement, link, decision, owner and open question must survive.

The skill works with any document. Confluence PRDs are the main case, so they get their own section below.

The target style, learned from a real before/after (Experience Definition v3 -> v4):

- Plain B2 English. Short sentences. One idea per sentence. Common words.
- A named actor in each sentence: Spec, the user, the reviewer, Product, Design, Engineering.
- Structure stays: same sections, tables, expands, panels, links.
- Short bold labels only where they name a real concept the team refers to.
- Unknowns and conflicts are said out loud, not softened.

## Hard rules

1. Never lose content. Keep every fact, number, unit, date, name, rule or requirement ID (DWN-1-5, DEC-2, PRD D-3, FR-12, UATL-560...), link, mention, decision, owner, open question, scope note and caveat.
2. Never change meaning. If a simpler wording could shift meaning, keep the original wording or ask.
3. Never change requirement strength. MUST stays must, SHOULD stays should, MAY stays may. "Required", "optional", "out of scope", "not in v1" and priorities (P0, P1, Must have, Nice to have) stay exactly as they are.
4. Write at CEFR B2 level (see below). This applies to every sentence you write, including table cells, labels and captions.
5. Never overwrite the original. Work on a copy (new draft page, new doc or new file) unless the user explicitly asks to edit in place.
6. Never publish. On Confluence, create a draft. Publishing is the user's step.
7. Do not add new content the source does not support: no TL;DR panels, "What we need from you" boxes, status lozenges (OPEN/DONE), "Next step" lines, time estimates or summaries, unless the user asks for them.
8. Keep the document's language. This skill writes English. If the source is in another language, ask first whether to translate or to simplify in that language. The language the user chats in does not change the document's language.

## B2 plain English

B2 means a reader with good working English understands the text without a dictionary, but the text is not childish. Rules:

- Vocabulary: use words a B2 reader knows from work and daily life. Avoid C1/C2 and literary words (e.g. surface as a verb, leverage, facilitate, holistic, salient, nuance, provenance, efficacy, mitigate, articulate, disclose, delineate, commensurate). Replace them with plain words: show, use, help, complete, detail, where it came from, works, reduce, explain, tell, describe, matching.
- Keep project and domain terms the team uses (BOM, submittal, master, spec, PRD, rewrite-first, red flag, re-analysis, QA, SKU, MVP). Do not "simplify" a defined term into something vaguer. If the document has a glossary, its terms are always kept.
- No idioms, metaphors or phrasal verbs with unclear meaning (circle back, move the needle, at the end of the day, boil down to, flesh out). Use the literal verb.
- Prefer common phrasal verbs only when they are clear (find out, set up, come back).
- Grammar: mostly present simple, "will", "can", "need to", "should". Avoid long stacks of subordinate clauses, inversions and nominal chains ("stale-export policy relationship definition").
- Sentence length: aim for 8 to 15 words, hard limit about 20. A table cell can hold two or three short sentences.
- Active voice with a clear actor. Passive is fine only when the actor truly does not matter.
- Contractions are fine in moderation (don't, won't, isn't). Keep the tone neutral and professional.

Quick self-test for each sentence: could a colleague with good but non-native English read it once, aloud, and explain it back? If not, rewrite it.

## Step 0. Find the source and pick the output

Work out what the source is, how to read it with full fidelity, and where the copy goes.

| Source | Read it with | Write the copy as |
|---|---|---|
| Confluence page or draft (link, page ID or title) | Atlassian tools, body as HTML / storage format | New draft page in the same space (see Confluence section) |
| Confluence short link (/wiki/x/...), access link or external link | Resolve it first with the Atlassian tools, then read as above | Same as above |
| Google Doc | Google Drive / Docs connector | New Google Doc next to the original, or a file if the connector cannot create docs |
| Notion page | Notion connector | New page next to the original (or a private draft) |
| Jira issue description | Atlassian tools (getJiraIssue) | Draft text in the reply. Edit the issue only if the user asks |
| Word (.docx) | docx skill | New .docx next to the original, named "<name> (plain).docx" |
| PDF | pdf skill (text and tables) | A .docx or .md copy. Say that PDF layout cannot be kept exactly |
| Markdown, text, HTML file | Read the file | New file next to it, named "<name>.plain.<ext>" |
| Pasted text | The message itself | The rewrite in the reply, in the same format (Markdown, table, plain) |

If the link or file cannot be read (no access, connector not connected, login needed), say so and stop. Do not rewrite from memory or from a partial read.

If the user did not say where the copy should go and the table gives a clear default, use the default and tell them.

## Step 1. Read everything and build a fact inventory

Read the whole source. Long pages may come back in parts: read every part before you start. For Confluence, read it as HTML so panels, expands, status macros, links and table widths are visible (Markdown loses macros).

Write a private inventory before editing. For long documents (roughly over 1,500 words), save it to a scratch file so nothing is lost:

- Rule, requirement and decision IDs, with what each one says
- Requirement strength words (must, should, may, required, optional) and priorities
- Numbers, units, dates, percentages, limits, versions
- Links (title -> URL), Jira keys, @mentions, page links, anchors
- Roles and owners (who leads what), approvers, status of the page
- Decisions, open questions, hypotheses, assumptions, risks, dependencies
- Contradictions between sections or sources (e.g. "PRD says accepted parts, catalog says recommended parts")
- Caveats and scope limits ("not validated", "not a delivery plan", "out of scope for v1")
- Non-text content that must stay: images, attachments, diagrams, embedded Jira tables, code blocks, TOC, page properties

You will check the rewrite against this list in Step 5.

## Step 2. Remove AI tells

Fix these on sight:

- Not X but Y / "rather than" contrasts that add weight but no claim. State the point.
- Stacked qualifiers and ceremonial hedges on every sentence. Keep one clear caveat where it matters.
- Inflated or abstract words: surface, leverage, ensure, robust, crucial, key (adj.), facilitate, holistic, meaningful, efficiently, artifacts, provenance, disclose progressively, seamless, streamline, empower.
- Shallow -ing tails ("..., ensuring X", "..., highlighting Y").
- Dashes as connectors. Use a period, comma, colon or parentheses. Keep hyphens and en dashes inside IDs and ranges (ING-1-3, DWN-1-5).
- "Imagine that..." and other staged openers. Start with the content.
- One-line closers that repeat the paragraph.
- Telegraphic fragments with semicolons ("Faster entry; categories may not capture nuance."). Write a full short sentence.
- Writing about the document instead of its subject, unless it tells the reader how to use the page.

Do NOT apply these blanket rules (they damage specs): delete all adverbs, never use three items, never start with Wh- words, no passive anywhere. Keep a list of three when there are three real things.

## Step 3. Make it plain (B2)

- Apply the B2 rules above to every sentence.
- One idea per sentence. If "and" joins two separate actions or claims, split it.
- Turn abstract nouns into actions: "Recovery from failure" -> "If the export fails, help them fix it."
- Name the actor: "Manual edits trigger re-analysis" -> "If the user edits the spec, Spec runs the analysis again."
- Replace jargon the reader may not share with the plain action, unless it is a defined project term.

## Step 4. Make it easy to scan

- Keep the existing headings, tables, expands and panels. Use sentence-case headings that say what the section holds ("The two journeys", "Open decisions", "How we'll know it works"). Keep heading levels and anchors, because other pages may link to them.
- Keep short bold labels only when they name a concept: "Purpose.", "Evidence boundary.", principle names ("Trust before conversion."), "Hypothesis:", decision IDs ("D1 · Spec -> BOM"). Do not bold random phrases.
- Mark unknowns with the plain prefix "Open question:".
- State contradictions as separate sentences, then the needed decision: "The PRD summary says accepted parts go to the BOM. The rules catalog says recommended parts. We need to choose one."
- Put the decision or constraint before the explanation when a cell or paragraph has both.
- Make ownership explicit: "Only Product can change the requirement itself." beats "Changing the requirement itself needs Product agreement."
- Group related links into one line near the top, only if they were already grouped or scattered in the intro. Do not move links out of requirement rows.
- Extra bold for reading anchors is opt-in. If the user asks for it, bold 1 to 2 meaningful anchors per paragraph or table cell (the core need, action, open item or conflict), never whole sentences, and never decoration. Ask whether they want anchors for skimming ("what each block is about") or for decisions ("what is open, disputed or owned").

## Step 5. Verify before saving

1. Walk the fact inventory line by line. Every item must appear in the rewrite with the same meaning.
2. Run the fact check script on the before and after text (see below). Every missing ID, link, number or strength word must be explained or fixed.
3. Check rule IDs, ranges and requirement order are unchanged.
4. Re-read for surviving AI tells: contrasts, closers, dashes, stacked hedges, semicolon fragments.
5. Re-read for B2: rare words, idioms, sentences over about 20 words, long clause stacks.
6. Note every place where wording changed enough that meaning could shift. Report these to the user.

### Fact check script

`scripts/check_facts.py` compares the original and the rewrite and lists IDs, Jira keys, URLs, numbers, @mentions and must/should/may words that are missing or added. It reads plain text, Markdown or Confluence HTML.

```bash
python3 scripts/check_facts.py original.html rewrite.html
```

Save both versions to scratch files first (for Confluence, the HTML bodies). The script is a safety net, not a replacement for step 1. Numbers that changed only because you wrote "two" instead of "2" are fine; say so in the report.

## PRDs and specs

PRDs are read by Product, Design, Engineering and QA, and they link to Jira and to each other. Extra rules:

- Keep the section order and names a PRD template uses (Background, Problem, Goals, Non-goals, Users, Requirements, User stories, Acceptance criteria, Success metrics, Assumptions, Risks, Dependencies, Open questions, Release scope, Appendix). Rename a heading only to make it plain, and keep its anchor.
- Requirements: one requirement per row or bullet, same ID, same order, same priority. Never merge two requirements into one, and never split one into two IDs.
- Acceptance criteria: keep Given / When / Then structure and keywords. Simplify the words inside each line only.
- User stories: keep "As a ..., I want ..., so that ..." if the source uses it.
- Metrics and targets: keep every number, unit, baseline, target and time window exactly.
- Goals vs non-goals, in scope vs out of scope: never move an item from one list to the other.
- Status, owner, approvers, version, last-updated and decision log tables: keep them as they are. Only simplify free-text notes inside them.
- Embedded Jira issues, Jira tables and page links: keep the macro or link. Do not replace a live Jira macro with plain text.
- If the PRD contradicts itself, do not fix it silently. State both sides and add "Open question:" (see Step 4).

## Confluence specifics (Atlassian tools)

Reading:

- Resolve the page first: from a full URL take the page ID; resolve short links (/wiki/x/...), access links and external links with the Atlassian tools; search by title only if the user gave a title.
- Read the body as HTML / storage format, not Markdown, so macros survive. Check the tool schema for the body format option.
- Read with draft=true when the page is an unpublished draft. Drafts often have no published version and no parent.
- Note the space, parent page, labels and page properties so the copy can match them.

Macros and elements that must survive unchanged (only the text inside them may change): info, note, warning, tip and custom panels; expand; status lozenges; Jira issue and Jira table macros; page include and excerpt; table of contents and children; page properties; code blocks; anchors; @mentions; dates; emoji; images and attachments; layouts and columns; table column widths (data-colwidth) and breakout settings. Never rewrite text inside code blocks, Jira macros or page includes.

Writing:

- Create the copy as a new draft page in the same space and under the same parent (draft=true). Title: original title plus a suffix the user chooses, or the next version number (v3 -> v4), or " (plain)" if neither is given.
- Use HTML, not Markdown, so panels, expands, status macros and column widths survive. Copy data-colwidth and breakout attributes.
- Very long pages: build the full body in a scratch file section by section, check it, then create the page in one call. If the tool limits body size, create the page with the first sections and add the rest with granular edits.
- For small follow-up edits on an existing draft, use granular edits (replaceNode, insertNodeAfter, deleteNode) by data-local-id, and keep the local IDs. Run a dryRun first if unsure.
- Edit the original page in place only when the user asks for it in words. Then still save the original HTML to a scratch file first, so it can be restored.
- An unpublished draft opens at /wiki/pages/resumedraft.action?draftId=<id>, not at /pages/<id>. Give the user that link.
- The connector cannot delete pages. Tell the user how to delete manually (••• -> Delete draft, or Profile -> Drafts).

## Other document types

- Google Docs and Notion: keep headings, tables, callouts, toggles, comment anchors and links. Create the copy next to the original; do not edit the original.
- Word: use the docx skill so styles, tables, tracked changes and comments are handled. Keep heading styles and numbering.
- PDF: read text and tables with the pdf skill. Write the copy as .docx or .md. Tell the user that page layout, images and form fields are not copied.
- Jira issues: keep the template headings (Description, Acceptance criteria, Notes), checklists and linked issues. Draft the rewrite in the reply and edit the issue only on request.
- Pasted text: reply with the rewrite in the same format. Then give the meaning-shift list.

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

Before: "FR-7 (P0): The system must seamlessly surface stale exports to users, ensuring they are aware prior to submission."
After: "FR-7 (P0): Before the user submits, the system must show which exports are out of date."

## Report to the user

Keep it short:

1. Link to the new copy (or the file path, or the rewrite itself for pasted text).
2. What changed, in 3 to 5 bullets (style, not a list of every sentence).
3. What was kept: content, IDs, links, requirement strength, structure, macros.
4. The fact check result: "All IDs, links and numbers match", or the list of differences and why.
5. Every wording change that could shift meaning, quoted before -> after, with an offer to restore the original.
