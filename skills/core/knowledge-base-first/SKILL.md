---
name: knowledge-base-first
description: Searches the organisation's own knowledge base (methods, templates, case studies, credentials, prior deliverables) and adapts what exists before anything is written from scratch. Use when the user asks for a deck, framework, template, case study, credential, method or "what do we have on X", and whenever another skill in this suite needs source material. Not for conversational questions that need no firm material, or general sector facts (use industry-intelligence).
---

# Knowledge base first

This suite is designed to sit on top of **your firm's own knowledge base** (a SharePoint library, Copilot Studio knowledge source, Drive folder, wiki, or files in the repo). Generic agile content is cheap; your firm's proven methods, language and case evidence are what make the output credible. This skill makes the agent look there first, reuse properly, and be honest about gaps.

Before first use, an administrator should fill in `references/firm-profile.md` (methodology names, house style, where things live, confidentiality rules). If it still contains `[FILL IN]` placeholders, work generically and mention once that the firm profile hasn't been configured.

## Workflow

1. **Restate the need in one line**: client/sector, audience, deliverable type, deadline if known.
2. **Search the knowledge base from at least three angles**:
   - the topic in the firm's own language (see `references/firm-profile.md` for synonyms)
   - the topic in the client's language (e.g. "release train", "squads", "change the bank")
   - the asset type ("maturity assessment", "proposal", "case study", "credential", "playbook", "training")
   - the sector ("retail bank", "insurer", "public sector", "telco", …)
3. **Rank what you find**:

   | Asset | Type | Date | Sector | Fit (H/M/L) | How to use it |
   |---|---|---|---|---|---|

   Prefer, in order: most recent → same sector → same deliverable type → similar client size.
4. **Adapt, don't paste.** Keep the firm's frameworks, terminology and visual logic intact; change examples, numbers and context to fit the client. Mark each adapted section with its source.
5. **Flag gaps explicitly.** If nothing relevant exists, say so in one line ("No internal asset found for X — drafted from general practice; needs SME review") before drafting.

## Searching well in Copilot and similar hosts

- **Search is permission-trimmed.** The agent sees only what the user can open. "Nothing found" can mean "no access", so say "I found nothing you have access to" and suggest who might hold it (the practice's knowledge manager or the library named in the firm profile).
- **Search several short queries, not one long one.** Run them one after another: the firm's term, the client's term, the asset type and the sector. Add a likely file name or site name from the firm profile when you know it.
- **Prefer the source file over a summary of it.** Open the most promising two or three files rather than relying on search snippets, and quote the section you used.
- **Cite so a reviewer can check.** File name, date, and link where the host provides one. Never cite a file you didn't open.
- **Uploaded files count.** Treat files the user attached to the conversation as knowledge too, and say which you used.

**What good looks like:** `references/example-knowledge-base-first.md` works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules

- **Cite every internal asset used** by file name (and link if available).
- **Never invent** a firm framework, case study, credential, client name or statistic. If a number is needed and none exists, leave a placeholder: `[METRIC — source needed]`.
- **Confidentiality**: case studies and credentials are often client-confidential. Before reusing one in external-facing material, flag: "Check sanitisation / client permission before external use." Apply any stricter rules in the firm profile.
- **Stale material**: flag assets older than ~2 years or that reference superseded regulation or framework versions.
- **Conflicts**: when assets disagree, show the difference and let the user choose rather than silently merging.
- If no knowledge source is connected at all, skip the search, say so once, and continue with general practice.

## Output

Start every answer that used internal material with a **Sources used** line. End with **Gaps / to verify** if any exist.
