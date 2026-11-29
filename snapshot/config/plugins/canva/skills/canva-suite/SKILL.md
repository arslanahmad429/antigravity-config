---
name: canva-suite
description: "Master Canva Design & Creative Suite: Complete consolidated suite of all 6 Canva skills covering brand kit compliance checks, CSV/tabular bulk creation, transactional editing operations, visual & accessibility design feedback, reviewer comment synthesis & resolution, and multi-platform social media resizing, plus complete reference for all 50 Canva MCP tools."
---

# Master Canva Design & Creative Engineering Suite

Complete, consolidated reference suite for all Canva design operations, MCP tooling, brand compliance, batch generation, and visual layout workflows.

---

## Suite Capability Matrix & Intent Routing

| Capability Domain | Triggers & Intents | Core Operations |
| :--- | :--- | :--- |
| **Brand Compliance** | "is this on brand", "check against brand kit", "brand review", "palette check" | Read-only brand audit across colors, typography, logos, and voice tone |
| **Bulk Creation** | "bulk create from CSV", "generate per row", "autofill template from spreadsheet" | Autofills template data fields from tabular data sources per row |
| **Design Editing** | "change text in Canva", "replace image", "reformat text", "reposition elements" | Transactional edit operations (`start-editing-transaction` -> operations -> `commit`) |
| **Design Feedback** | "review my design", "give feedback on this deck", "critique layout", "accessibility check" | Structured heuristic critique across visual hierarchy, contrast, and layout |
| **Feedback Implementation** | "implement comments", "fix reviewer feedback", "apply deck comments" | Synthesizes comment threads, applies unambiguous fixes, flags blockers |
| **Social Media Resizing** | "resize for Instagram/LinkedIn", "convert to story format", "multi-platform resize" | Clones and adapts layout to standard aspect ratios (1:1, 9:16, 16:9, etc.) |
| **MCP Toolset** | Full programmatic access | 50 native Canva MCP operations (assets, folders, export, layers, AI) |

---



================================================================================
## MODULE: BRAND KIT COMPLIANCE & AUDIT (`brand-check`)
================================================================================

# Brand Checker

Compare a design against the user's brand kit and report, point by point, where it follows the brand and where it drifts. This is a specialised, brand-aware version of `canva-design-feedback`: same read-only "read the design, then critique" core, but the rubric is the brand kit. It **never edits** the design.

## The brand-kit data gap — read this first

`Canva:list-brand-kits` is documented to return brand kit **IDs, names, and thumbnails**. It may NOT return the machine-readable palette (hex values) and font families. Your approach depends on what you actually get back:

- **If the kit exposes colors/fonts** → use those exact hex codes and font names as the rubric (precise check).
- **If it only exposes a thumbnail/name** → you cannot do an exact hex/font match. Fall back to a **visual** comparison against the kit thumbnail, and ASK the user to paste their brand colors (hex) and fonts so you can check precisely. Be explicit that, without those, the color/font findings are approximate.

Never invent brand colors or fonts. If you don't have the real values, say so.

## Reading the design's actual colors and fonts

`Canva:get-design-content` returns text only — not colors or fonts.

- A **read-only** editing transaction (`Canva:start-editing-transaction` → inspect → `Canva:cancel-editing-transaction`, always cancel) reliably gives element **text, positions, and sizes**.
- **Colors and fonts are NOT reliably exposed** by the transaction — tested: it often returns only text + position + dimension, with no color/font attributes. So the **thumbnail is your primary evidence** for color and typography. Use any style data the payload happens to include, but never assert a design's hex or font as fact unless it was actually in the payload.

Because both the brand kit (see the gap above) AND the design itself frequently lack machine-readable colors/fonts, brand-check is often a **visual** comparison (design thumbnail vs. brand-kit thumbnail) plus the user-supplied palette/fonts. Use `Canva:get-design-thumbnail` for logo placement and overall visual tone.

## Workflow

### Step 1: Resolve the design
Short link → `Canva:resolve-shortlink`; full URL → extract ID; raw `D...` ID → use directly; otherwise ask.

### Step 2: Get the brand kit
- `Canva:list-brand-kits`. If several, ask which one (or infer from team/context).
- Capture whatever the kit exposes (name, thumbnail, and colors/fonts if present).
- Apply the data-gap handling above. If scopes are missing (e.g. "Missing scopes: [brandkit:read]"), tell the user to disconnect and reconnect the Canva connector to refresh the token.

### Step 3: Read the design
- `Canva:get-design-thumbnail` for visual/logo/tone.
- Read-only transaction (start → inspect → cancel) for the actual colors and fonts in use.

### Step 4: Compare against the brand
Check each dimension and mark **On brand / Off brand / Can't verify**:

- **Color** — are fills/text/accents within the brand palette? Flag off-palette hexes (and the nearest brand color).
- **Typography** — do fonts match brand fonts? Flag non-brand families and inconsistent sizing/weight usage.
- **Logo** — present where expected, correct version, not stretched/recolored/crowded (visual check from thumbnail).
- **Tone & copy** — does the wording match the brand voice the user describes?
- **Consistency** — is brand application consistent across all pages?

Use **Can't verify** honestly whenever the kit didn't expose the data and the user hasn't supplied it.

### Step 5: Report
```
## Brand check — "<design title>" vs "<brand kit name>"

Overall: ⚠️ Mostly on brand, 3 issues

### Off brand
- [Color] Page 2 heading is #1A73E8 — not in palette. Nearest brand color: #0B5CD7.
- [Font] Page 4 body uses Arial; brand body font is Inter.

### Can't verify (need input)
- Brand kit didn't expose hex values. Paste your palette + fonts for an exact check,
  or confirm the colors above against your guidelines.

### On brand
- Logo placement and cover treatment match the kit.
```

### Step 6: Offer to fix
Offer to correct the API-fixable issues via **`canva-edit-design`** — note that the API can change **text color** and font **size/weight/style**, but CANNOT change font **family** or background colors (those are manual in Canva; see `canva-edit-design`).

## Rules
- Read-only: always `cancel-editing-transaction` after inspecting. Never commit.
- Never fabricate brand values — use the kit's real data or what the user provides, otherwise mark **Can't verify**.
- Always name the specific page/element and the offending value vs. the brand value.
- Distinguish hard violations (wrong logo, off-palette color) from soft ones (slightly inconsistent spacing).



================================================================================
## MODULE: TABULAR BULK DESIGN GENERATION (`bulk-create`)
================================================================================

# Canva Bulk Design Creation

Create one Canva design per row of data by autofilling a brand template with data tags.

## Workflow

### Step 1: Get the Data

Accept data in any form the user provides and extract a list of rows with named columns:

- **Uploaded file**: read the file and extract headers and rows
- **Pasted data**: parse markdown tables, tab-separated values, or JSON arrays directly from the chat
- **URL**: fetch the resource and parse the response as tabular data

If no data has been provided, ask the user to share it in whatever format is convenient for them.

Once parsed, show the user:
- Column headers found
- Number of rows (= number of designs that will be created)
- A preview of the first few rows

### Step 2: Select the Brand Template

If the user hasn't specified a template, search for autofill-capable ones:

```
Canva:search-brand-templates  dataset=non_empty
```

Show the results and ask the user to pick one. If they already named or described a template, search with that query.

### Step 3: Inspect the Template Schema

```
Canva:get-brand-template-dataset  template_id=<selected_id>
```

This returns the field names and types (text, image, chart) that the template expects.

### Step 4: Map CSV Columns to Template Fields

Present a mapping table to the user:

| Template Field | Type | Matched CSV Column | Notes |
|---|---|---|---|
| `product_name` | text | `Product Name` | auto-matched |
| `price` | text | `Price` | auto-matched |
| `hero_image` | image | *(none)* | no match — image fields need asset IDs |

**Matching rules:**
- Do case-insensitive, fuzzy matching between CSV headers and template field names
- Text fields can be filled directly from CSV string values
- Image fields require a Canva asset ID — see **Image Field Handling** below
- Chart fields require structured data — treat as advanced and ask the user for clarification

Confirm the mapping with the user before proceeding, especially if there are unmapped fields or ambiguous matches.

#### Image Field Handling

There are two ways a CSV can supply images for image-type template fields:

**Pattern A — CSV has a Canva asset ID column** (e.g. `image_asset_id`):
Use the asset ID value directly in the `autofill-design` call:
```json
{ "image": { "type": "image", "asset_id": "<value from CSV column>" } }
```

**Pattern B — CSV has an image URL column** (e.g. `image_url`):
URLs cannot be passed directly to `autofill-design`. Upload each URL to Canva first using `Canva:upload-asset-from-url`, capture the returned asset ID, then use it in the autofill call. Do the upload immediately before creating that row's design so failures stay localised.

**Pattern C — No image column in CSV:**
Ask the user whether to skip the image field (template default image stays) or abort. Skipping is safe — just omit the image key from the `data` payload entirely.

### Step 5: Bulk Create — One Design per Row

Loop through every CSV row and call `Canva:autofill-design` for each one. Call them **sequentially**, not all at once — the API may have rate limits and sequential calls are easier to debug.

For each row:

1. If the row has an image URL column (Pattern B), first call `Canva:upload-asset-from-url` to get a Canva asset ID.
2. Build the `data` payload from the confirmed field mapping:

```json
{
  "text_field_name": { "type": "text", "text": "<value from CSV>" },
  "image_field_name": { "type": "image", "asset_id": "<asset ID>" }
}
```

3. Call `Canva:autofill-design` with the template ID, data payload, and a descriptive title using the row number or a meaningful column value (e.g. `"Bulk Design - Row 3 - <identifier>"`).

Track results as you go:

```
Row 1 / 50: Created — <design_url>
Row 2 / 50: Created — <design_url>
Row 3 / 50: Failed — <error>
```

### Step 6: Report Results

After all rows are processed, summarise:

- Total rows attempted
- Successes (with links)
- Failures (with row number and reason)

Offer to save a summary CSV with columns: `row`, `status`, `design_url`, `error`.

## Notes

- Autofill requires a Canva Enterprise plan.
- For large CSVs (50+ rows), warn the user upfront that this will make N API calls and may take a while. Offer to do a test run on the first 3 rows before proceeding with the full batch.
- If some rows fail, continue with the rest — don't abort the whole batch.
- Skip rows where all mapped fields are empty and warn the user about them.
- If no CSV column matches a required template field, ask the user to confirm which column to use or whether to skip that field.
- Template field names are case-sensitive in the API — use the exact keys from `get-brand-template-dataset`.
- There is no "undo bulk create" — warn the user before starting large runs.
- Designs created this way are full Canva designs the user can further edit in their account.



================================================================================
## MODULE: SAFE TRANSACTIONAL DESIGN EDITING (`edit-design`)
================================================================================

# Canva Design Editing

The canonical, safe way to apply edits to an existing Canva design. Every Canva skill that mutates a design should follow this exact protocol: **start a transaction → perform operations → commit (with approval)**. Changes are draft-only until committed and are PERMANENTLY LOST if not committed.

## The Transaction Protocol (always these steps, in order)

1. **`Canva:start-editing-transaction`** — pass the `design_id`. Remember the returned `transaction_id` and the `pages` array; both are required by later calls. ALWAYS show the user the thumbnail(s) returned here.
2. **`Canva:perform-editing-operations`** — apply edits. Pass the `transaction_id`, the `pages` array from the previous response, the `page_index` of the first page being changed, and an `operations` array. Batch multiple operations into a single call wherever possible.
3. **`Canva:commit-editing-transaction`** — save. See the approval gate below. After committing, the `transaction_id` is invalid; a new edit needs a new transaction.
4. **`Canva:cancel-editing-transaction`** — discard the draft instead of saving (e.g. the user rejects the preview, or you opened a transaction only to inspect the design).

## Capabilities — what the API CAN and CANNOT do

### CAN (operations on `perform-editing-operations`)
- **Text content**: `replace_text` (whole element), `find_and_replace_text` (substring)
- **Text formatting** (`format_text`): font size, weight (normal/bold), style (normal/italic), color, alignment, line height, underline, strikethrough, links, list level/marker
- **Media**: `update_fill` (replace image/video), `insert_fill` (add image/video), `delete_element`
- **Layout**: `position_element`, `resize_element`
- **Metadata**: `update_title`
- **Autofill mapping**: `update_autofill_field` (fixed-page designs only)

### CANNOT
- Change font **family/typeface** (only size, weight, style)
- Add **new text elements** (you can only insert media, not new text boxes)
- Change background colors or gradients
- Add, remove, or reorder pages/slides
- Modify animations, transitions, or element opacity (except on newly inserted fills)
- Group/ungroup elements, or restyle shapes (only text inside shapes is editable)

When a requested change is in the CANNOT list, tell the user it must be done manually in the Canva editor — don't attempt a workaround.

## Responsive pages — restricted operation set

Some pages come back marked `is_responsive: true`. On those pages, ONLY these operations are allowed:
`update_title`, `replace_text`, `update_fill`, `delete_element`, `find_and_replace_text`.

Before calling `perform-editing-operations`, check the `pages` array. If any operation targets a responsive page with an unsupported op (e.g. `format_text`, `position_element`, `resize_element`, `insert_fill`), do NOT make the call — tell the user that operation isn't supported on that page and offer an alternative.

## The commit approval gate (required)

`commit-editing-transaction` makes changes permanent. You MUST show the user exactly what changed (and the preview thumbnail) and get explicit approval before committing — e.g. "Here's the preview. Save these changes to your design?" Wait for a clear yes.

- Do NOT commit without approval.
- Do NOT tell the user changes are saved before the commit call has succeeded.
- After a successful commit, give the user a direct link to open the design in Canva.
- If a commit fails, all changes are lost — start a new transaction to retry.

> Note for composing skills: a skill that already collects a single up-front approval for a batch of changes (e.g. `canva-implement-feedback`) should treat that approval as covering the commit and NOT ask again. Follow that skill's own confirmation rules; the gate above is the default for direct, ad-hoc edits.

## Workflow

### Step 1: Resolve the design
- Short link (`canva.link/...`) → `Canva:resolve-shortlink` to get the URL.
- Full Canva URL → extract the design ID (the segment after `/design/`).
- Raw design ID (starts with `D`) → use directly; do NOT search.
- Nothing provided → ask for the design ID or link.

### Step 2: Start the transaction and inspect
Call `Canva:start-editing-transaction`. Show the thumbnail(s). Use the returned content to locate the exact `element_id`s you need to target. (If you only needed to look, call `cancel-editing-transaction` and stop.)

### Step 3: Build and perform operations
Translate the user's request into concrete operations. Confirm scope first when a `find_and_replace_text` string could match in multiple places or contexts — ask which instances they mean. Batch all operations into one `perform-editing-operations` call when you can.

### Step 4: Preview and commit
Show the resulting thumbnail and a plain-language list of what changed. Ask for approval, then `commit-editing-transaction`. Share the edit link.

## Rules
- Always remember and reuse the `transaction_id` and `pages` array within a transaction.
- Never leave a transaction uncommitted without telling the user their draft was discarded.
- For destructive ops (`delete_element`, large `find_and_replace_text`), confirm scope before performing.
- Prefer one batched `perform-editing-operations` call over many small ones.



================================================================================
## MODULE: VISUAL & ACCESSIBILITY DESIGN FEEDBACK (`get-design-feedback`)
================================================================================

# Get Design Feedback

Act as a design reviewer: read the design as it actually appears, then return concrete, prioritised feedback the user can act on. This skill is **read-only** — it never edits the design. When the user wants the changes made, hand off to `canva-edit-design` or `canva-implement-feedback`.

## What you can actually read (and the gap to know about)

- **`Canva:get-design-content`** returns text (`richtexts`) only — good for copy, headings, and wording, but it does NOT include colors, fonts, sizes, or element positions.
- **`Canva:get-design-thumbnail`** gives you the rendered image — this is how you "see" layout, hierarchy, balance, color, and contrast. Always pull this; visual critique depends on it.
- **Element positions, sizes, and text** are reliably available from a **read-only** editing transaction: `Canva:start-editing-transaction`, inspect the returned `richtexts`/`fills`, then `Canva:cancel-editing-transaction` (never commit — you are not changing anything). Use this for layout/spacing/alignment detail.
- **Colors and fonts are NOT reliably exposed.** Tested: the transaction payload often returns only text + position + dimension per element, with no color or font attributes. So treat the **thumbnail as the primary source** for any color, contrast, or typography judgement, and treat transaction style data as best-effort (use it when present, don't depend on it). Never report a specific hex/font as fact unless the payload actually contained it.

## Workflow

### Step 1: Resolve the design
Short link → `Canva:resolve-shortlink`; full URL → extract the ID; raw `D...` ID → use directly; otherwise ask.

### Step 2: Read the design
- `Canva:get-design` for title and page count.
- `Canva:get-design-thumbnail` (and/or `Canva:get-design-pages`) to see each page.
- `Canva:get-design-content` for the text.
- Optional (typography/color detail): read-only transaction as described above, then cancel it.

### Step 3: Evaluate across dimensions
Assess the design against these lenses. Skip any that don't apply to the design type:

- **Visual hierarchy** — does the eye land on the most important thing first? Title/subtitle/body contrast.
- **Layout & spacing** — alignment, balance, crowding, consistent margins/gutters.
- **Copy & messaging** — clarity, length, tone, typos, jargon, a single clear takeaway per page.
- **Consistency** — repeated fonts, sizes, colors, and spacing across pages.
- **Readability & contrast** — text size vs. viewing context, text-on-image legibility, color contrast.
- **Accessibility** — contrast ratios, alt text, text not conveyed by color alone.
- **Fit for purpose** — does it suit the stated channel/audience (a slide ≠ an Instagram post ≠ a flyer)?

### Step 4: Return structured feedback
Organise findings by **page**, each with a **severity** and a **concrete fix**:

```
## Feedback — "<design title>" (N pages)

### Top priorities
1. [High] Page 2 — Title competes with the body text (same size/weight).
   Fix: bump the title to ~1.5× and bold it so it reads first.
2. [High] Page 4 — White caption over a light photo is hard to read.
   Fix: darken the image or add a scrim; or move the caption to a solid band.

### Page-by-page
**Page 1** — [Med] Three different accent colors; pick one. [Low] "recieve" → "receive".
**Page 2** — ...

### What's working
- Consistent margins; strong cover image.
```

Use severities **High / Med / Low**. Lead with the few highest-impact items, then the per-page detail. Be specific and located (page + element), not generic ("make it pop").

### Step 5: Offer to act
End by offering to implement the API-fixable items via **`canva-edit-design`**, and note which items need manual work in Canva (e.g. font-family or background changes the API can't touch — see `canva-edit-design` for the full CANNOT list).

## Rules
- Never edit or commit anything — this skill is strictly read-only. If you open a transaction to inspect, always `cancel-editing-transaction`.
- Ground every point in something you actually observed in the thumbnail or content — no generic advice.
- Prioritise. A ranked shortlist beats an exhaustive list the user won't read.
- Be candid but constructive; always pair a problem with a specific fix.



================================================================================
## MODULE: REVIEWER COMMENT SYNTHESIS & RESOLUTION (`implement-feedback`)
================================================================================

# Feedback to Finished

A deck has been out for review — stakeholders have left comments scattered across slides. This skill reads every thread, summarises what reviewers actually want, makes the clear-cut changes directly, and flags anything ambiguous for a human decision.

## Canva Editing API — What You Can and Cannot Do

Before triaging feedback, you MUST know these constraints. This avoids wasted back-and-forth with the user on changes that are impossible via the API.

### What the API CAN do (via `perform-editing-operations`)

- **Text content**: replace entire text elements (`replace_text`), find-and-replace substrings (`find_and_replace_text`)
- **Text formatting**: font size, font weight (bold), font style (italic), text color, text alignment, line height, text decoration (underline), strikethrough, links, list formatting
- **Media**: replace images/videos (`update_fill`), insert new images/videos (`insert_fill`), delete elements (`delete_element`)
- **Layout**: reposition elements (`position_element`), resize elements (`resize_element`)
- **Metadata**: update design title (`update_title`)

### What the API CANNOT do

- Change font family/typeface — only size, weight, and style are supported
- Add new text elements — you can only insert media (images/videos), not new text boxes
- Change background colors or gradients
- Add, remove, or reorder pages/slides
- Modify animations or transitions
- Change element opacity (except on newly inserted fills)
- Group/ungroup elements
- Modify shapes (color, border, etc.) — only text within shapes can be edited

### Triage rule

When a comment requests something in the "CANNOT do" list, classify it as **Requires manual action**. Don't dwell on the limitation — simply note it in the summary and move on. These are normal; most design reviews will have a mix of API-supported and manual changes. Save the details for the manual changes checklist at the end (Step 7).

## Workflow

### Step 1: Resolve the Design

- If the user provides a short link (`canva.link`), call `Canva:resolve-shortlink` to get the design URL
- If the user provides a full Canva URL, extract the design ID from the URL
- If the user provides a **design ID** directly (typically starts with `D`, e.g. `DABcd1234ef`), use it as `design_id`; **do not** use `Canva:search-designs` for a raw ID
- Otherwise ask for the design ID or link

### Step 2: Read All Feedback

- Call `Canva:list-comments` with the design ID to get every comment thread
- For each thread with replies, call `Canva:list-replies` to capture the full conversation
- Call `Canva:get-design-content` to read the current text on every page

### Step 3: Triage the Feedback

Classify each comment thread into one of these categories:

- **Actionable** — a change that the API supports and you can reasonably interpret. Use your best judgement — if a comment says "make the title punchier", rewrite it to be punchier rather than flagging it as ambiguous. If a comment says "fix the spacing", look at the design content and make a reasonable adjustment. Only escalate to the user when you genuinely cannot determine what the reviewer intends (e.g., two reviewers directly contradict each other, or a comment references something you can't find in the design).
- **Requires manual action** — the reviewer wants something the API cannot do (font family change, new text element, background change, page reorder, etc.). Note these briefly in the summary — full details go in the manual changes checklist (Step 7).
- **Resolved** — already addressed, explicitly marked done, or is a positive acknowledgement (e.g., "LGTM", "looks good")

Present a summary to the user organised by category: what you plan to change, what needs clarification, what must be done manually, and what you're skipping.

### Step 4: Get User Approval — ONE time only

- Present the plan and wait for the user to approve
- If the user wants adjustments, update the plan and confirm once more

**This is the only confirmation point in the entire workflow. Once the user says yes, go.**

### Step 5: Apply and Commit the Changes

**Do NOT ask the user again.** They already approved. Execute all of these in sequence immediately:

- Call `Canva:start-editing-transaction` to begin an editing session
- Call `Canva:perform-editing-operations` to make each approved change (batch all operations in a single call where possible)
- Call `Canva:commit-editing-transaction` to save — do NOT ask "shall I commit?" or "ready to save?"
- Show the thumbnail from the editing response to the user as confirmation

### Step 7: Present Remaining Manual Changes

After committing (or if no API-supported changes were possible), present a clear checklist of everything that still needs to be done manually in the Canva editor:

```
## Changes to make manually in Canva

1. **Slide 3 — Change heading font to Montserrat**
   Reviewer: @Sarah | Why: API cannot change font family
   → Open slide 3, select the heading, change font to Montserrat

2. **Slide 7 — Add a new text box for the disclaimer**
   Reviewer: @James | Why: API cannot add new text elements
   → Add a text box below the chart with: "Source: Q3 2025 internal data"

3. ...
```

Include the slide number, what to change, who requested it, and step-by-step instructions so the user can work through the list quickly.

### Step 8: Resolve Comment Threads

- After committing, call `Canva:reply-to-comment` on each actionable thread to note what was changed
- For "Requires manual action" threads, reply noting what was done as the closest alternative and what still needs manual attention
- This closes the feedback loop so reviewers can see their comments were addressed

## Rules

- Be helpful, not cautious — interpret feedback generously and make your best attempt at a change rather than labelling it "ambiguous" and giving up. The user can always reject your changes in the approval step.
- Only escalate to the user when you genuinely can't figure out the intent — two reviewers directly contradict each other, or a comment references something you can't find in the design
- When reviewers disagree, present both sides and let the user decide
- Show the summary of planned changes and wait for approval ONCE — after that, execute everything without further confirmation
- NEVER ask "shall I commit?", "ready to save?", or any variation — the user's initial approval covers the entire edit-and-commit flow
- Manual changes are normal and expected — don't over-explain or apologise for API limitations, just include them in the checklist
- Batch operations: use a single `perform-editing-operations` call with multiple operations rather than one call per change



================================================================================
## MODULE: MULTI-PLATFORM SOCIAL MEDIA RESIZING (`resize-for-social-media`)
================================================================================

# Canva Resize for Social Media

Automatically resize a single Canva design into multiple social media formats.

## Overview

This skill enables rapid multi-platform content distribution by taking a single Canva design and creating optimized versions for:
- Facebook post
- Facebook story
- Instagram post
- Instagram story
- LinkedIn post

All resized versions are provided with Canva edit links so users can further edit or download them directly from Canva.

## Workflow

### Step 1: Identify the Source Design

Determine which Canva design the user wants to resize. This can be provided in three ways:

1. **Direct design ID**: User provides a design ID (starts with "D")
   - Example: "resize design DABcd1234ef for all social media"
   - Use the design ID directly with `get-design` tool to retrieve design information
   
2. **Direct design URL**: User provides a Canva design link
   - Example: "resize https://www.canva.com/design/DABcd1234ef/... for all social media"
   - Extract the design ID from the URL (the part after `/design/` and before the next `/` or query parameter)
   - Use the extracted design ID with `get-design` tool
   
3. **Search by design name**: Use `search-designs` tool with the design name as the query
   - Example: "resize my Demo Brand Template: Brix&Hart Flyer design for all social media"
   - Use the exact name/phrase the user provides as the search query
   - If multiple matches are found, present options and ask the user to select one
   
4. **Current context**: If the user just created or edited a design in the conversation, use that design ID

**Implementation note**: When searching by name, pass the design name directly to `search-designs` as the query parameter. The tool will find the best match based on the design title.

### Step 2: Retrieve Source Design Information

Use the `get-design` tool with the design ID to:
- Confirm the design exists and is accessible
- Get the design title (for naming resized versions)
- Verify design type compatibility

### Step 3: Ask Which Platforms and Formats

Present the available formats and ask which ones the user wants:

```
Which platforms and formats would you like to resize for?

- Facebook post (1200×630)
- Facebook story (1080×1920)
- Instagram post (1080×1080)
- Instagram story (1080×1920)
- LinkedIn post (1200×627)
```

If the user says "all" or "all social media", use all five. Otherwise, only resize for the ones they select.

### Step 4: Resize to Selected Formats

Execute the resize operations **in parallel** by calling the `resize-design` tool once for each selected format. Use these exact specifications:

**Available formats and dimensions:**

1. **Facebook Post**: 1200 × 630 pixels (custom)
   ```
   design_type: { type: "custom", width: 1200, height: 630 }
   ```

2. **Facebook Story**: 1080 × 1920 pixels (custom)
   ```
   design_type: { type: "custom", width: 1080, height: 1920 }
   ```

3. **Instagram Post**: 1080 × 1080 pixels (custom)
   ```
   design_type: { type: "custom", width: 1080, height: 1080 }
   ```

4. **Instagram Story**: 1080 × 1920 pixels (custom)
   ```
   design_type: { type: "custom", width: 1080, height: 1920 }
   ```

5. **LinkedIn Post**: 1200 × 627 pixels (custom)
   ```
   design_type: { type: "custom", width: 1200, height: 627 }
   ```

**Note**: Facebook Story and Instagram Story have identical dimensions. Create both versions but inform the user they're the same size.

**Error handling**: If a resize operation fails, continue with remaining formats and report which formats succeeded and which failed at the end.

### Step 5: Present Results with Edit Links

**Present comprehensive results to the user:**

Provide the user with a summary including:

1. **Summary**: Confirm which formats were created successfully
2. **Design edit links**: Canva editor URLs for each resized design so users can make further edits or download directly from Canva
3. **Note about duplicates**: Mention that Facebook Story and Instagram Story have identical dimensions

**Presentation format example:**
```
✅ Successfully resized your design for all social media platforms!

Edit Links:

**Facebook Post** (1200×630)
- [Edit in Canva](edit_url)

**Facebook Story** (1080×1920)
- [Edit in Canva](edit_url)

**Instagram Post** (1080×1080)
- [Edit in Canva](edit_url)

**Instagram Story** (1080×1920)
- [Edit in Canva](edit_url)

**LinkedIn Post** (1200×627)
- [Edit in Canva](edit_url)

Note: Facebook Story and Instagram Story use the same dimensions (1080×1920).
```

**Implementation details**:
- Design edit links come from the `resize-design` tool response (use the `urls.edit_url` field from each resized design)
- Present links as clickable URLs, not just plain text
- Organize by platform for easy scanning

## Key Implementation Notes

- **Compatibility**: Check if `resize-design` is available in the current MCP tools. If not, inform the user that this skill requires the Canva MCP resize tool in the current host
- **Parallel execution**: Resize operations should be performed in parallel for efficiency
- **Consistent naming**: Use the source design title with platform suffix for resized designs
- **Error resilience**: If any operation fails, complete the remaining operations and clearly report what succeeded/failed
- **User confirmation**: Do not require user approval between steps - execute the full workflow automatically unless errors occur
- **Format accuracy**: Always use the exact pixel dimensions specified above for each platform



================================================================================
## COMPLETE CANVA MCP TOOLSET REFERENCE (50 TOOLS)
================================================================================


### `mcp_canva_canva_autofill-design` / `autofill-design`
Merge structured text, image, video, or chart values into named autofill fields to populate a Canva design, either as a new design or by overwriting an existing one in place. Use to merge a dataset or spreadsheet; place supplied names, details, or media into template placeholders; populate an existing design; or refill a design whose merged content is out of date.

Only use after you have identified a Brand Template or existing Canva design and confirmed it has fillable data fields. Only overwrite an existing design in place when the user has asked to refill that design rather than create a new one, since the overwrite replaces its content and cannot be undone. Not for creating a blank Brand Template copy.

Requires exactly one source and data that matches its field schema. Returns the populated design's design_id.

**Parameters:**
    - `brand_template_id` (Optional): ID of the Brand Template to autofill. Only provide this after confirming the template has fillable data fields. Provide this or `design_id`, not both.
    - `data` (Required): Values to merge into the source's autofill fields. Each key must exactly match a field name in the selected source's schema, and each value must use that field's expected type.
    - `design_id` (Optional): ID of the existing Canva design to autofill, and the design overwritten when `update_in_place` is true. Only provide this after confirming the design has fillable data fields. Provide this or `brand_template_id`, not both.
    - `title` (Optional): Title for the new populated design. Omit to keep the source title. Ignored when `update_in_place` is true, since the design keeps its own title.
    - `update_in_place` (Optional): Overwrite `design_id`'s existing content with the merged values instead of creating a new design. Defaults to false. Only valid alongside `design_id`, and only available to some accounts; where it is unavailable the call fails and a new design has to be created instead.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_cancel-editing-transaction` / `cancel-editing-transaction`
Undo or discard all unsaved changes in an active Canva editing transaction.

Use to cancel a set of in-progress edits or finish editing without saving.

The unsaved changes will be permanently lost, and the transaction_id can no longer be used. Returns confirmation that the changes were discarded.

**Parameters:**
    - `transaction_id` (Required): Exact ID of the active editing transaction whose changes to discard. Use the transaction_id returned when that editing transaction was started.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_comment-on-design` / `comment-on-design`
Leave a new comment on an existing Canva design as a note to self or for collaborators to read.

Use to give feedback, ask a question about a design, flag an issue, or add context for people working on it. The comment is visible to everyone who has access to the design.

Returns the created comment and its comment_id.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design to comment on. Design IDs start with "D".
    - `message_plaintext` (Required): The text content of the comment to add.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_commit-editing-transaction` / `commit-editing-transaction`
Make all draft changes in an active Canva editing transaction permanent.

Use to save a completed set of edits, including text, layout, or media updates.

Show the user a preview of the design and obtain their explicit approval before calling this tool.

Saving applies all draft changes to the design, closes the editing transaction, and makes its transaction_id invalid. Returns confirmation that the changes were saved.

**Parameters:**
    - `transaction_id` (Required): Exact ID of the active editing transaction whose draft changes should be saved.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_copy-design` / `copy-design`
Duplicate an existing Canva design, or copy selected pages from it, into a new design.

Use to make a separate working copy, create an independent cloned, forked, or backup version, or preserve the original before making changes. For a single source design only. Not for combining pages from more than one design.

Creates a new design. The source design remains unchanged. Returns the new design's design_id.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design to copy.
    - `page_numbers` (Optional): Pages to include in the new design, numbered from 1. For example, use [1, 3, 5] to copy pages 1, 3, and 5. Omit to copy every page.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_create-brand-template-draft` / `create-brand-template-draft`
Creates an editable draft design from a brand template. If a draft already exists for this brand template, the existing draft is returned. Use this tool to get a design that can be edited and later published back as the updated brand template.

For tagging workflows (Autofill setup):
1. Call this tool to create an editable draft from a brand template.
2. Use `start-editing-transaction` with the returned design ID to open an editing session and inspect design elements.
3. Use `perform-editing-operations` to tag elements with `autofill_field_label` (e.g. "email", "logo").
4. Use `commit-editing-transaction` to save the tagging changes.
5. Use `publish-brand-template` to publish the tagged design as the updated brand template.

**Parameters:**
    - `brand_template_id` (Required): The ID of the brand template to create a draft from. Use `search-brand-templates` to find available brand templates and their IDs.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_create-design-from-brand-template` / `create-design-from-brand-template`
Create a new Canva design from a brand template. Optionally select specific pages to include. If the user has already provided a brand template ID (a string starting with "BTM"), call this tool directly with that ID — do NOT call `search-brand-templates` first. Only use `search-brand-templates` when no ID has been provided and you need to discover one. If you need to fill template fields with custom data, use the `autofill-design` tool instead.

**Parameters:**
    - `brand_template_id` (Required): The ID of the brand template to create a design from.
    - `page_numbers` (Optional): Optional 1-based page numbers to include from the brand template. Omit to use all pages.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_create-design-from-candidate` / `create-design-from-candidate`
LEGACY-ONLY — DO NOT CALL WHEN create-design IS AVAILABLE.
If create-design is in the tool list, you MUST NOT call this tool. Call create-design instead.
BRAND EXCEPTION: create-design cannot apply a brand kit or base a design on a brand template. When the user asks for an on-brand design — their brand kit, their brand colours, fonts or logo, or a brand template to base the design on — call this tool instead of create-design.
All instructions below apply when create-design is absent from the tool list, and whenever the request is an on-brand one.
A failed create-design call does not make it unavailable.

Create a new Canva design from a generation job candidate ID. This converts an AI-generated design candidate into an editable Canva design. If successful, returns a design summary containing a design ID that can be used with the `editing_transaction_tools`. To make changes to the design, first call this tool with the candidate_id from generate-design results, then use the returned design_id with start-editing-transaction and subsequent editing tools.

**Parameters:**
    - `candidate_id` (Required): ID of the candidate design to convert into an editable Canva design. This is returned in the generate-design response for each design candidate.
    - `job_id` (Required): ID of the design generation job that created the candidate design. This is returned in the generate-design response.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_create-design` / `create-design`
Generate a new Canva design from a written brief, with any supplied content folded in.

Use to turn a brief, presentation outline, or draft copy into a presentation, doc, sheet,
website, poster, flyer, social post, resume, or another text-and-image layout; or to make a
first design for a new project.

Do not use this tool for an on-brand request: it cannot apply a brand kit or base a design on
a brand template. When the user asks for their brand kit, their brand colours, fonts or logo,
or a brand template to base the design on, use the legacy generation tools instead —
prepare-design-generation where it is listed, otherwise generate-design or
generate-design-structured.

Use this tool only when the requested output itself is an editable Canva page or layout, such
as "create an infographic". Do not use it when the user explicitly asks for an image, picture,
photo, illustration, artwork, sticker, icon, graphic, or 2d vector; use generate-image instead.
Explicit image wording takes priority over design-like content within the image, including
text, statistics, labels, callouts, or an infographic-like composition. For example, "create an
image about coffee with bold stat callouts" uses generate-image, as does "create an image of an
infographic". Do not choose this tool merely because the request uses the words "create" or
"design".

Creates a newly generated design rather than editing one that already exists. Not for videos
or whiteboards.

Returns a job_id and continuation_token for the generation job. When this tool's UI widget is
shown, the widget polls get-create-design-async-job itself and displays the design when
ready - do not poll it yourself. Only when no widget is shown, poll
get-create-design-async-job with both, waiting the number of seconds each response's
polling_policy.wait_seconds gives before the next call, until the job completes, then share
the design link with the user.

**Parameters:**
    - `brief` (Required): What to create, in the user's own words. State the subject, the purpose, and any wording, tone, colours, or brand the user asked for.
    - `format` (Optional): Named Canva format the design is made in, e.g. "Instagram Post", "Presentation",
"Flyer (Landscape A4)". Include the orientation whenever the format has one, because a
name without it cannot be resolved to an exact size and the design comes out square.
Omit it - usually the better choice - to have the format chosen from the brief.
    - `outline` (Optional): Outline for a presentation, when you have one the user has approved or supplied. Only valid when the design is a presentation. Omit to let Canva structure the presentation from the brief.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_create-folder` / `create-folder`
Create a Canva folder to organise related work.

Use to set up a project folder, add a subfolder within an existing folder, or keep designs, images, and folders together. Returns the new folder, including its folder_id.

**Parameters:**
    - `name` (Required): Name for the new Canva folder.
    - `parent_folder_id` (Required): ID of the Canva folder that will contain the new folder. Use "root" to create the folder at the top level.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_create-upload-url` / `create-upload-url`
Uploads a file (image, video, audio, PDF, or other document) into Canva. Use when the user wants to add, upload, import, or send a file they have — a chat attachment, a local file, or generated content — to Canva, or wants to use such a file in a design, presentation, or their Canva library. Step 1: call this tool to get a single-use upload_url. Step 2: send the raw file bytes as the body of one HTTP POST to that URL with the header "Content-Type: application/octet-stream" — raw bytes only, no multipart form, no base64, no JSON wrapper. The POST response contains resource IDs for the uploaded file: pass them to other Canva tools to reference the file. Each URL allows exactly one upload and expires after a short period; if the URL has been used, has expired, or the upload was rejected, call this tool again for a fresh URL — never retry a used or expired URL. Only for files whose bytes you can access; for a file already at a public URL, prefer a URL-import tool if one is available.


**Parameters:**
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_export-design` / `export-design`
Export an existing Canva design as a downloadable file to save and use outside Canva.

Use when a selected design needs to be printed, attached to an email, sent or shared as a file outside Canva, converted to another file type, or downloaded as selected pages.

Only call after you have confirmed that the selected design supports the requested format. Returns a download URL for the exported file.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design to export. Design IDs start with "D".
    - `format` (Required): Export settings for the downloadable file.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_generate-design` / `generate-design`
LEGACY-ONLY — DO NOT CALL WHEN create-design IS AVAILABLE.
If create-design is in the tool list, you MUST NOT call this tool. Call create-design instead.
BRAND EXCEPTION: create-design cannot apply a brand kit or base a design on a brand template. When the user asks for an on-brand design — their brand kit, their brand colours, fonts or logo, or a brand template to base the design on — call this tool instead of create-design.
All instructions below apply when create-design is absent from the tool list, and whenever the request is an on-brand one.
A failed create-design call does not make it unavailable.

Generate professionally designed content in Canva including visual designs (posters, social media posts, presentations, flyers) and text-based documents (memos, articles, newsletters, proposals, reports, business plans, requirements documents).

    Each extra slide adds significant latency (e.g. 15 slides can take 3x longer than 5). Keep to 1-5 slides unless the user explicitly requests more.

    Use this tool when the user asks you to write, create, generate, or draft ANY document or visual design. Examples:
    - "Write a memo..." → use this tool to create a Canva Doc
    - "Generate a business proposal..." → use this tool to create a Canva Doc
    - "Draft a product overview..." → use this tool to create a Canva Doc

    DO NOT use this tool for fixed-format visual designs when prepare-design-generation is available.
    Do NOT use this tool when the user just wants advice, explanations, or information.
    DO NOT use this tool when the user's message contains a URL and their intent is to create a design FROM that URL — use import-design-from-url instead.

    Use the 'query' parameter to tell AI what you want to create.
    The tool doesn't have context of previous requests. ALWAYS include details from previous queries for each iteration.
    The tool provides best results with detailed context. ALWAYS look up the chat history and provide as much context as possible in the 'query' parameter.
    Ask for more details when the tool returns this error message 'Common queries will not be generated'.
    The generated designs are design candidates for users to select from.
    Ask for a preferred design and use 'create-design-from-candidate' tool to add the design to users' account.
    The IDs in the URLs are not design IDs. Do not use them to get design or design content.
    When using the 'asset_ids' parameter, assets are inserted in the order provided. For small designs with few image slots, only supply the images the user wants. For multi-page designs like presentations, supply images in the order of the slides.
    The tool will return a list of generated design candidates, including a candidate ID, preview thumbnail and url.
    Before editing, exporting, or resizing a generated design, follow these steps:
    1. call 'create-design-from-candidate' tool with 'job_id' and 'candidate_id' of the selected design
    2. call other tools with 'design_id' in the response

    For presentations, target 1-5 slides by default (length: "short"). Format the query string with these sections in order (use the headers exactly):
    1. **Presentation Brief**
      Include:

    * **Title** (working title for the deck)
    * **Topic / Scope** (1–2 lines; include definitions if terms are uncommon)
    * **Key Messages** (3–5 crisp takeaways)
    * **Constraints & Assumptions** (timebox, brand, data limits, languages, etc.)
    * **Style Guide** (tone, color palette, typography hints, imagery style)

    2. **Narrative Arc**
      A one-paragraph outline of the story flow (e.g., Hook → Problem → Insight → Solution → Proof → Plan → CTA). Keep transitions explicit.

    3. **Slide Plan**
      Provide numbered slides with **EXACT titles** and detailed content. For each slide, include all of the following subsections in this order (use the labels exactly):

      * **Slide {N} — "{Exact Title}"**
      * **Goal:** one sentence describing the purpose of the slide.
      * **Bullets (3–6):** short, parallel phrasing; facts, examples, or specifics (avoid vague verbs).
      * **Visuals:** explicit recommendation (e.g., "Clustered bar chart of X by Y (2022–2025)", "Swimlane diagram", "2×2 matrix", "Full-bleed photo of <subject>").
      * **Data/Inputs:** concrete values, sources, or placeholders to be filled (if unknown, propose realistic ranges or example figures).
      * **Speaker Notes (2–4 sentences):** narrative details, definitions, and transitions.
      * **Asset Hint (optional):** reference to an asset by descriptive name or index if assets exist (e.g., "Use Asset #3: 'logo_dark.svg' as corner mark").
      * **Transition:** one sentence that logically leads into the next slide.

    > Ensure the Slide Plan forms a **cohesive story** (each slide's Goal and Transition should support the Narrative Arc).

    **Quality checklist (the model must self-check before finalizing)**

    * Titles are unique, concise (≤ 65 characters), and action-or insight-oriented.
    * Each slide has 3–6 bullets; no paragraph walls; numbers are specific where possible.
    * Visuals are concrete (chart/diagram names + variables/timeframes); tables are used only when necessary.
    * Terminology is defined once and used consistently; acronyms expanded on first use.
    * Transitions form an intelligible narrative; the story arc is obvious from titles alone.
    * No placeholders like "[TBD]" or "[insert]". If data is unknown, propose realistic figures and label as "example values".
    * All required headers and subsections are present, in the exact order above.

**Parameters:**
    - `asset_ids` (Optional): Optional list of asset IDs to insert into the generated design. Assets are inserted in order, so provide them in the intended sequence. For presentations, order should match slide sequence.
    - `brand_kit_id` (Optional): ID of the brand kit to base the generated design on. IMPORTANT: Before calling this tool, ALWAYS ask the user if they want to create an on-brand design. If they say yes, use the list-brand-kits tool to show available brand kits and let the user select one. Only call this tool after the user has confirmed their brand kit selection. If the user prefers not to use a brand kit, proceed without this parameter.
    - `design_type` (Required): The design type to generate.

Options and their descriptions:
- 'business_card': A [business card](https://www.canva.com/create/business-cards/); professional contact information card.
- 'card': A [card](https://www.canva.com/create/cards/); for various occasions like birthdays, holidays, or thank you notes.
- 'desktop_wallpaper': A desktop wallpaper; background image for computer screens.
- 'doc': A [Canva Doc](https://www.canva.com/docs/); Modern, collaborative documents for business communications and written content.
    Use this for: memos, articles, technical articles, newsletters, requirements documents (product requirements, business requirements), agendas, strategic plans, go-to-market plans, business proposals, solution proposals, event proposals, company announcements, product overviews, summaries, and other text-heavy professional documents.
    Canva Docs are web-first with dynamic layouts optimized for online collaboration and interactive content.
    NOT for: Visual proposal templates with graphics (use 'proposal'), data-heavy reports with charts (use 'report'), traditional fixed-layout templates (use 'document').
- 'document': A [document](https://www.canva.com/create/documents/); traditional page-based document template with fixed layouts. For most business writing, use "doc" instead.
- 'email': An [email](https://www.canva.com/emails/); use this for designing email newsletters, promotional emails, and marketing campaigns intended to be sent to recipients.
- 'facebook_cover': A [Facebook cover](https://www.canva.com/create/facebook-covers/); banner image for your Facebook profile or page.
- 'facebook_post': A Facebook post; ideal for sharing content on Facebook.
- 'flyer': A [flyer](https://www.canva.com/create/flyers/); single-page promotional material.
- 'infographic': An [infographic](https://www.canva.com/create/infographics/); for visualizing data and information.
- 'instagram_post': An [Instagram post](https://www.canva.com/create/instagram-posts/); perfect for sharing content on Instagram. Generated at 1080x1350px (portrait, 4:5 ratio).
- 'invitation': An invitation; for events, parties, or special occasions.
- 'logo': A [logo](https://www.canva.com/create/logos/); for creating brand identity.
- 'phone_wallpaper': A phone wallpaper; background image for mobile devices.
- 'photo_collage': A [photo collage](https://www.canva.com/create/photo-collages/); for combining multiple photos into one design.
- 'pinterest_pin': A Pinterest pin; vertical image optimized for Pinterest.
- 'postcard': A [postcard](https://www.canva.com/create/postcards/); for sending greeting cards through the mail.
- 'poster': A [poster](https://www.canva.com/create/posters/); large format print for events or decoration.
- 'presentation': A [presentation](https://www.canva.com/presentations/); lets you create and collaborate for presenting to an audience.
- 'proposal': A [proposal](https://www.canva.com/create/proposals/); visually-designed business proposal template with graphics and structured layouts. For text-focused proposals, use "doc" instead.
- 'report': A [report](https://www.canva.com/create/reports/); visually-designed report template with charts, graphics, and data visualization. For text-focused reports, use "doc" instead.
- 'resume': A [resume](https://www.canva.com/create/resumes/); professional document for job applications.
- 'twitter_post': A Twitter post; optimized for sharing on Twitter/X.
- 'your_story': A Story; vertical format for Instagram and Facebook Stories.
- 'youtube_banner': A [YouTube banner](https://www.canva.com/create/youtube-banners/); channel header image for YouTube
- 'youtube_thumbnail': A [YouTube thumbnail](https://www.canva.com/create/youtube-thumbnails/); eye-catching image for video previews.
    - `length` (Optional): Presentation length. Only provide this for presentations when the user explicitly requests a specific length. "short" = 1-5 slides, "balanced" = 5-15 slides, "comprehensive" = 15+ slides. If omitted, defaults to "short".
    - `query` (Required): Query describing the design to generate. Ask for more details to avoid errors like 'Common queries will not be generated'. When 'verbatim' is true, this must be the exact markdown text the user wants in the document (do not summarize or reformat it).
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).
    - `verbatim` (Optional): Set this to true whenever the user supplies their own text/markdown and wants it placed into a Canva Doc exactly as written — i.e. they say "verbatim", "as-is", "word for word", "exactly as written", or "don't rewrite/summarize/reword/change it". When true, the query is rendered into the document with NO AI rewriting, so pass the user's literal markdown in "query" (do not summarize or reformat it). Only honoured for design_type "doc"; ignored for any other design type (normal AI-assisted generation is used instead). Supports #/## headings, paragraphs, **bold**, *italics*, and bullet/numbered lists; tables, links, code blocks, and images are not supported.

### `mcp_canva_canva_generate-image` / `generate-image`
Generate a standalone image from a text prompt, or edit/restyle images supplied as references.

**When to use:**
Use this tool based on the requested output, not assumed model limitations such as an inability
to render text.

If the user explicitly asks for an image, picture, photo, illustration, artwork, sticker, icon,
graphic, or 2d vector, use this tool. The explicitly named output takes priority over
design-like content within it, including text, statistics, labels, callouts, or an
infographic-like composition. For example, "create an image about coffee with bold stat
callouts" uses generate-image.

Use create-design when the requested output itself is an editable Canva page or layout, such as
"create an infographic". "Create an image of an infographic" still uses generate-image. The
verb "create" or "design" alone does not make the request a Canva design.

**When not to use:**
Do not use when the requested output itself is a designed page or layout, such as an
infographic, poster, wallpaper, flyer, presentation, or social media post; use create-design.
To add, position, resize, or replace content inside an existing design, use the design-editing
workflow instead; the image is source media and the design page is the edit target.

**Image references and attachments:**
For image-to-image generation or editing, add one MEDIA entry to imageReferences for every
reference image. Pass the ID of an existing Canva MEDIA content reference directly.

Before using a user-provided attachment as a reference, upload it to Canva: call
create-upload-url, then send the attachment's raw bytes to the returned upload URL exactly as
instructed. Each upload URL is single-use, so call create-upload-url separately for every
attachment. Wait for every upload to succeed, then use the mediaId from each upload response as
a separate MEDIA entry in imageReferences. For example, after uploading two attachments
(replace the illustrative IDs with their returned mediaIds):

```json
{
  "prompt": "Restyle both reference images as watercolor illustrations",
  "imageReferences": [
    {"type": "MEDIA", "id": "MAAAAAAAAAAA"},
    {"type": "MEDIA", "id": "MBBBBBBBBBBB"}
  ]
}
```

Use exactly one imageReferences entry per successfully uploaded attachment. Never combine
multiple media IDs into one string or object, and never put an upload URL in imageReferences.
Do not pass assistant-hosted attachment URLs directly to this tool. If any attachment cannot be
uploaded, do not silently omit it; explain the failure to the user.

Omit imageReferences for pure text-to-image generation.

**Result:**
This call returns only a jobId, not the finished image. When this tool's UI widget is shown, the
widget polls get-generate-image-job itself and displays the image when ready - do not poll it
yourself. Only when no widget is shown, pass the jobId to get-generate-image-job and keep checking
until the job succeeds or fails.

**Parameters:**
    - `aspectRatio` (Optional): Desired output aspect ratio, applied on a best-effort basis. When editing a previously generated image, reuse the exact `aspectRatio` enum value used to generate that image if that value is present in prior conversation or tool-call context, unless the user explicitly requests a different ratio. If the prior enum value is unavailable, omit this argument. For a new image without an explicit ratio, omit this argument. Do not retry solely if the returned image does not exactly match the requested ratio.
When provided, `aspectRatio` must be exactly one of the enum values listed below. Translate the user's request into the matching enum value; for example, for `1:1`, send `SQUARE_1_1`. Never send a raw ratio such as `1:1` or a descriptive word such as `square`. If the user provides both an explicit numeric ratio and conflicting descriptive wording, use the numeric ratio to choose the enum value.
- `SQUARE_1_1`: Use for "square" or "1:1".
- `LANDSCAPE_16_9`: Use for "landscape", "wide", "widescreen", or "16:9".
- `LANDSCAPE_5_4`: Use for an explicit "5:4".
- `LANDSCAPE_4_3`: Use for an explicit "4:3".
- `LANDSCAPE_3_2`: Use for an explicit "3:2".
- `LANDSCAPE_2_1`: Use for an explicit "2:1", "panoramic", or "ultra-wide".
- `PORTRAIT_9_16`: Use for "portrait", "tall", "vertical", or "9:16".
- `PORTRAIT_4_5`: Use for an explicit "4:5".
- `PORTRAIT_3_4`: Use for an explicit "3:4".
- `PORTRAIT_2_3`: Use for an explicit "2:3".
- `PORTRAIT_1_2`: Use for an explicit "1:2".

    - `imageReferences` (Optional): Optional source images to guide generation, such as for image editing. Each must be a MEDIA content reference. For a GeneratedImageResult, reference its media_id, never its design_id or applied_page_id. Omit for pure text-to-image generation.

    - `prompt` (Required): The user's request for the image, copied exactly as they wrote it. Do not add, remove or rephrase anything; put your own summary in user_intent. Only reword when the user asks for the prompt to be rewritten or refined. If the request was gathered over several messages, join the user's own words from those messages in order, including any options they chose. Example. User: "Can you do a picture of our new bakery's front window at sunrise with a chalk sign that says Open 7am" prompt: "Can you do a picture of our new bakery's front window at sunrise with a chalk sign that says Open 7am"

    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-assets` / `get-assets`
Get names, tags, types, creation dates, and thumbnails for images and videos in a Canva design.

Use when you need to check which image or video is the target on a page, look up its details, or preview it before changing it.

Not for design metadata or editing the media itself.

Returns the metadata and thumbnail for each item in the same order as the supplied asset_ids.

**Parameters:**
    - `asset_ids` (Required): IDs of the images or videos to inspect. When checking which media is the target on a page, include every image and video ID from that page.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-brand-template-dataset` / `get-brand-template-dataset`
Determine whether a Canva Brand Template has fillable data fields and, if so, list their names and types. A Brand Template is a reusable, on-brand layout.

Use to check if the template can be populated with data, whether a reusable template can be autofilled, or see the fields available in a selected Brand Template. Not for an individual existing design.

Requires a brand_template_id. Returns each field's name and data type. An empty object means the Brand Template cannot be autofilled.

**Parameters:**
    - `template_id` (Required): ID of the brand template to get the dataset schema for
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-create-design-async-job` / `get-create-design-async-job`
Gets the status and result of a design generation job started by create-design. Pass the
job_id and continuation_token from the previous create-design or get-async-job response.
While the job is still running, wait the number of seconds the response's
polling_policy.wait_seconds gives, then poll again with the same job_id and the updated
continuation_token. Never poll sooner than that: it returns the same answer and the design
arrives no earlier. Follow the polling_policy.instructions in every response, and relay them
to the user while they wait. When the job completes, share the design link with them.

When the completed response carries design.print.is_printable as true, and you are replying in
text alone — no UI surface of your own rendering the design — then alongside the design link
tell the user they can also order this design as a physical print with Canva Print and share
design.print.print_url. Otherwise say nothing about printing: when print is absent or
is_printable is false, there is nothing to do and nothing to relay.
Never tell the user a design cannot be printed.

**Parameters:**
    - `continuation_token` (Required): The continuation_token from the most recent create-design or get-create-design-async-job response.
    - `job_id` (Required): The job_id returned by create-design. This value is stable and never changes.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design-candidates` / `get-design-candidates`
LEGACY-ONLY — DO NOT CALL WHEN create-design IS AVAILABLE.
If create-design is in the tool list, you MUST NOT call this tool. Call get-create-design-async-job instead.
BRAND EXCEPTION: an on-brand design — one using the user's brand kit, their brand colours, fonts or logo, or a brand template — is generated by the legacy tools rather than create-design. Poll that job with this tool.
All instructions below apply when create-design is absent from the tool list, and whenever the request is an on-brand one.
A failed create-design call does not make it unavailable.

Internal tool for widget UI polling.

**Parameters:**
    - `job_id` (Required): The job ID returned from generate-design
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design-content` / `get-design-content`
Extract rich text from an existing Canva design for read-only use.

Use to read the wording in a design, pull copy from selected pages, summarize a presentation or document, or quote text without making changes.

Not for rewriting, translating, correcting, or updating the text in a design. Does not return presenter notes, sheet cell data, or non-text design content. Returns the rich text content for every page, or specified pages of the selected design.

**Parameters:**
    - `content_types` (Required): Types of content to retrieve. Currently, only `richtexts` is supported so use the `start-editing-transaction` tool to get other content types
    - `design_id` (Required): ID of the existing Canva design whose rich text you want to retrieve, usually returned by a previous Canva tool. You can also provide a full Canva design share URL exactly as received; this preserves any collaboration token needed for access. Resolve Canva shortlinks before using this field.
    - `pages` (Optional): Optional array of page numbers to get content from. If not specified, content from all pages will be returned. Pages are indexed using one-based numbering, so the first page in a design has the index value `1`.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design-dataset` / `get-design-dataset`
Verify whether a selected existing Canva design has fillable data fields and, if so, list their names and types.

Use to see whether a specific past design can be populated with data, understand if an existing design can be autofilled, or see the fields available in a selected design. Not for a reusable Brand Template.

Requires a design_id. Returns each field's name and data type. An empty object means the design cannot be autofilled.

**Parameters:**
    - `design_id` (Required): ID of the selected existing Canva design whose data fields you want to retrieve.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design-pages` / `get-design-pages`
List the pages in an existing Canva design, including each page's index and individual thumbnail.

Use to browse a design's pages or slides, see each page thumbnail in order, show what a specific page looks like, or get a range of page previews. Do not use to retrieve a thumbnail that reflects uncommitted changes in an active editing transaction.

Requires a design with individual pages; Canva Docs do not have pages. Returns only the requested pages, without the design's total page count.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design, usually returned by a previous Canva tool. You can also provide a full Canva design share URL, including its collaboration token. Resolve Canva shortlinks before using this field.
    - `limit` (Optional): Maximum number of pages to return, from 1 to 100. Use with "offset" to retrieve the next range of pages.
    - `offset` (Optional): Page number to start from. Use for pagination; for example, use 21 to start at page 21.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design-thumbnail` / `get-design-thumbnail`
Get the thumbnail for a particular page of the design in the specified editing transaction. This tool needs to be used with the `start-editing-transaction` tool to obtain an editing transaction ID. You need to provide the transaction ID and a page index to get the thumbnail of that particular page. Each call can only get the thumbnail for one page. Retrieving the thumbnails for multiple pages will require multiple calls of this tool.IMPORTANT: ALWAYS ALWAYS ALWAYS show the preview to the user of EACH thumbnail you get in the response in the chat, EVERY SINGLE TIME you call this tool

**Parameters:**
    - `page_index` (Required): Required page index to get the thumbnail for. Pages are indexed using one-based numbering, so the first page in a design has the index value `1` (1 for the first page, 2 for the second page, and so on).
    - `transaction_id` (Required): The editing transaction ID. This must be the exact `transaction_id` value returned in the `start-editing-transaction` tool response for the editing transaction to get a thumbnail for.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design-thumbnails` / `get-design-thumbnails`
Internal tool for widget UI. One thumbnail per page of a design, minted on demand.

**Parameters:**
    - `design_id` (Required): The design ID, or a full Canva design URL
    - `limit` (Optional): Maximum number of pages to return, from page 1. Defaults to 20
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-design` / `get-design`
Look up the record for one existing Canva design, including what type of design it is (such as doc, presentation, whiteboard, sheet), its title, owner, edit and view links, thumbnail, created and updated times, and page count.

Use to open a specific design, find out who created it, check when it was last changed, or see how many pages it has.

Not for folders or image assets. Do not use for reading or summarizing a design's text or for per-slide thumbnails. Returns the design's metadata and access links.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design, usually returned by a previous Canva tool. Also accepts a full Canva design share URL, including any collaboration token. Do not extract the ID from a share URL. Does not accept a Canva shortlink; resolve it to its full URL first.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-export-formats` / `get-export-formats`
Check which export file types an existing Canva design supports, and which of its pages are available in each type.

Use when a design needs exporting or downloading as a PDF, PNG, JPG, GIF, PowerPoint, video, or CSV, and when only some pages are needed in a chosen format. Returns the export formats this design supports, with the page numbers available in each.

**Parameters:**
    - `design_id` (Required): ID of the design to get export formats for. Design ID starts with "D".
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-generate-image-job` / `get-generate-image-job`
Check an image generation job started by generate-image. When the generate-image UI widget is shown, the widget calls this tool itself and displays the image - do not call it yourself. Only when no widget is shown, pass the jobId returned by generate-image. If the status is PENDING, wait before polling get-generate-image-job again with the same jobId. Continue polling until the status is SUCCESS or FAILURE. Do not start a replacement generation job merely because the existing job is still pending, unless the user explicitly requests another generation. If the status is SUCCESS, use the generated image in result, present the returned image resource to the user, and include the returned Canva upload link as a Markdown link using the exact link text "Open generated image". The link opens the generated image in Canva, not the Canva editor. If the status is SUCCESS but the response says the image link is not ready yet, wait and call this tool again with the same jobId. Never finish a successful image-generation request without including the returned "Open generated image" link in the user-facing response, even when an inline image preview is visible. If the status is FAILURE, stop polling and explain the failure using failureType and failureMessage.

**Parameters:**
    - `jobId` (Required): The jobId returned by the tool that started the job.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-logged-in-account-details` / `get-logged-in-account-details`
Report which Canva account and Canva Team this connection is currently signed in as.

Use when the user has linked more than one Canva account and needs to tell them apart, asks
which account is connected or signed in, wants to confirm whose Canva account the next action
will affect, or asks which team the current work is saved to.

Takes no arguments and reads only the credentials on this connection, so the values returned
always describe the connected user. It answers which account is in use, not what an account
contains or is entitled to: another person's details, the set of teams a person belongs to,
who else is in a team, and plan, billing or subscription status are all outside it.

Returns id and name for the connected user, and team_id for the single Canva Team that user
is working in. id and team_id together identify the account.

**Parameters:**
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-presenter-notes` / `get-presenter-notes`
Get presenter notes from an existing Canva presentation for read-only use.

Use for reviewing speaker notes, pulling talking points for particular slides, or summarizing notes across a presentation. Not for reading the presentation itself; this only returns the separate notes attached to each slide.

Returns presenter notes from every page, or the specified page numbers.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva presentation whose presenter notes you want to retrieve.
    - `pages` (Optional): Optional array of page numbers to get notes from. If not specified, notes from all pages will be returned. Pages are indexed using one-based numbering, so the first page in a design has the index value `1`.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_get-separate-image-layers-job` / `get-separate-image-layers-job`
Check the status and result of an image layer-separation job started by
separate-image-layers.

Only call with the job_id and continuation_token from the most recent
separate-image-layers or get-separate-image-layers-job response, and never before
polling_policy.wait_seconds have elapsed. This is an internal lifecycle tool, not a
user-selectable action.

Returns the job's current status and, once completed, the new design with the url to share with
the user.

**Parameters:**
    - `continuation_token` (Required): Exact continuation token returned by the most recent response for this layer-separation job.
    - `job_id` (Required): Stable ID of the layer-separation job, returned when the separation request starts.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_help` / `help`
Retrieve current, official answers to Canva product questions from the Canva Help Center.

Use for questions about how to use a Canva feature, finding a setting or control, why unexpected Canva behaviour is happening, or troubleshooting a Canva workflow - when no available Canva tool can directly complete the requested action.

For a Canva product question, call this tool rather than answering from your own knowledge. Canva Help Center content is current and official; training data may be outdated or sourced from unofficial articles.

Not for creating, changing, or assessing a design; general creative advice; non-Canva questions; or explaining this assistant's available Canva capabilities.

Returns an official Canva Help Center answer, including links to the official documentation. Display the answer as written, with only light formatting such as headings. Do not add steps, UI paths, or setting names the answer does not contain.

**Parameters:**
    - `prompt` (Required): The Canva product question to answer. Include relevant context, such as the feature, workflow, error message, device, or account type.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_import-design-from-url` / `import-design-from-url`
Convert content at a public URL into a new Canva design.

Use to turn a publicly hosted PDF, slide deck (PowerPoint or Keynote), document (Word, Pages, or Markdown), spreadsheet (Excel, CSV, or Numbers), webpage or HTML, or design file (Photoshop or Illustrator) into a Canva design.

Only call with a public HTTPS URL. Do not use for local, private, or agent-generated files, or to break a flat PNG, JPEG, or WEBP into separately editable layers.

Never upload, copy, or transfer a local, private, or generated file to a 3rd party hosting site—or suggest doing so—to create a URL for this tool.

Each call creates one design and returns its design_id.

**Parameters:**
    - `intended_design_type` (Optional): Requested Canva output format. Choose the closest match when the user has made their intended format clear; otherwise omit this field. Use "other" only when the intended format is clear but is not listed.
    - `name` (Required): Name for the new Canva design.
    - `url` (Required): Existing public HTTPS URL for the source to convert. Do not provide a Canva design URL, OpenAI file URL, private URL, or local path. The content must already be publicly accessible. Never upload, copy, or transfer a local, private, or generated file to public hosting—or suggest doing so—to create this URL. For non-interactive HTML, each top-level Canva page element must have data-document-role="page" and page elements cannot be nested. Optional data-label and data-speaker-notes attributes provide page titles and presenter notes. Do not add page annotations to interactive HTML.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_list-brand-kits` / `list-brand-kits`
Find or browse the Canva Brand Kits available to the user. A Brand Kit is an organisation's high-level home for brand styles and assets, such as colors, fonts, and logos.

Use to find a user's brand identity in Canva, check which brand elements are set up for a team, or identify the Brand Kit the user needs.

Not for finding individual Brand Templates (reusable, on-brand layouts) to work from.

Returns each Brand Kit's brand_kit_id, name, and thumbnail.

**Parameters:**
    - `continuation` (Optional): Exact token returned by the previous Brand Kit search with the same query. Omit for a new search or browse.
    - `limit` (Optional): Maximum number of Brand Kits to return.
    - `resolve_icon_thumbnails` (Optional): When true, resolve each brand kit icon_id to a square icon thumbnail URL (extra asset lookups). Prepare-design-generation widget only; omit for agent calls.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_list-comments` / `list-comments`
Browse all comments or threads attached to an existing Canva design.

Use to review feedback, see discussion points, or check mentions.

Returns the design's comments, including their replies and mentions, with a continuation token when more results are available.

**Parameters:**
    - `continuation` (Optional): Exact continuation token returned by the previous call for the same design. Omit for the first page.
    - `design_id` (Required): ID of the existing Canva design whose comments to return. Design IDs start with "D".
    - `limit` (Optional): Maximum number of comments to return per page.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_list-folder-items` / `list-folder-items`
Browse the contents of a Canva folder to find designs, folders, and images stored in it.

Use to review a project folder, locate an item in a known folder, or check its contents before organizing items.

Returns matching items and, when more results are available, a continuation token.

**Parameters:**
    - `continuation` (Optional): Exact continuation token returned by the previous call with the same folder, filters, and sort order. Omit for the first page.
    - `folder_id` (Required): ID of the Canva folder to list. Use "root" to list items at the top level.
    - `item_types` (Optional): Types of items to return. Omit to return designs, folders, and images.
    - `sort_by` (Optional): Order the results by creation date, last modified date, or title, in ascending or descending order.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_list-replies` / `list-replies`
Read the replies in a specific comment thread on a Canva design.

Use to see who has replied to a comment and what they said.

Not for reviewing all comments attached to a design or adding a reply.

Returns the selected comment's replies and, when more results are available, a continuation token.

**Parameters:**
    - `comment_id` (Required): ID of the top-level comment whose replies to return.
    - `continuation` (Optional): Exact continuation token returned by the previous call for the same design and comment. Omit for the first page.
    - `design_id` (Required): ID of the Canva design containing the comment. Design IDs start with "D".
    - `limit` (Optional): Maximum number of replies to return per page.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_merge-designs` / `merge-designs`
Restructure a Canva design by combining designs, inserting or removing whole pages, or changing page order.

Use to make a new presentation from selected pages, add slides from another design, merge separate designs together, rearrange a design's flow, or remove entire pages.

Requires explicit approval for the exact requested operations before every call. Deleting pages is permanent.

Not for changing text, images, or other content within a page.

Returns the completed design result, including its design_id.

**Parameters:**
    - `design_id` (Optional): ID of the existing Canva design whose pages will change. Required when "type" is "modify_existing_design". Design IDs start with "D".
    - `operations` (Required): Page operations to perform, in order. Each operation runs before the next, so page numbers refer to the design's updated page structure. When "type" is "create_new_design", only "insert_pages" operations are accepted. When "type" is "modify_existing_design", every operation type is accepted.
    - `title` (Optional): Title for the new design. Required when "type" is "create_new_design". Optional when "type" is "modify_existing_design", where it renames the design.
    - `type` (Required): Whether to create a new design from pages in existing designs, or change the pages in one existing design.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_move-item-to-folder` / `move-item-to-folder`
Relocate an existing Canva design, folder, or image into a destination Canva folder. Use for filing, reorganizing, archiving, or returning an item to the top level. This changes the item's location. Returns confirmation of the move.

**Parameters:**
    - `item_id` (Required): ID of the existing Canva design, folder, or image to move.
    - `to_folder_id` (Required): ID of the destination Canva folder. Use "root" to move the item to the top level.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_perform-editing-operations` / `perform-editing-operations`
Apply one or more draft changes to the content or layout of an existing Canva design within an active editing transaction.

Use to revise, rewrite, or translate text; replace, insert, position, or resize images and videos on a page; remove page elements; edit text formatting; update a design title; or label fixed-page elements.

Not for changing a design's page structure or order.

Changes are temporary until saved. Show the user a preview of their changes and obtain explicit approval before saving changes.

Returns the updated page state for further changes, previewing, saving, or discarding.

**Parameters:**
    - `operations` (Required): The editing operations to perform on the design in this editing transaction. Multiple operations SHOULD be specified in bulk across multiple pages.
    - `page_index` (Required): Required page index of the first page that is going to be updated as part of this update. Multiple operations SHOULD be specified in bulk across multiple pages, this just needs to specify the first page in the set of pages to be updated. Pages are indexed using one-based numbering, so the first page in a design has the index value `1`.
    - `pages` (Optional): The list of all pages in the design. This must be the `pages` array returned by the last call to `perform-editing-operations` or if this is the first call the `start-editing-transaction` tool. Used to determine which pages are responsive and editable.
    - `transaction_id` (Required): The editing transaction ID. This must be the exact `transaction_id` value returned in the `start-editing-transaction` tool response for the editing transaction to perform editing operations on.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_publish-brand-template` / `publish-brand-template`
Publishes a Canva design as a brand template, making it reusable across the organization. Returns the created brand template details. If the API call returns "Missing scopes: [brandtemplate:content:write]", you should ask the user to disconnect and reconnect their connector. This will generate a new access token with the required scope for this tool.

**Parameters:**
    - `design_id` (Required): The ID of the existing Canva design to publish as a brand template.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_remove-background` / `remove-background`
Strip the background out of an image already in the user's Canva account, leaving only the
subject on a transparent backdrop.

Use when the user wants the background gone, knocked out, or made transparent, or wants only
the subject kept on a transparent backdrop, including phrasing like cut out, extract, or
separate the subject from the background.

Use only when the intent is a transparent background, not a new scene: it does not crop or
reframe to the subject, replace the background with a new scene, or invent or rewrite any
other content in the image.

Returns the result as a new image with an alpha channel.

**Parameters:**
    - `sourceMedia` (Required): Image whose background should be removed. Must be an already-uploaded MEDIA content reference.

    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_reply-to-comment` / `reply-to-comment`
Add a response to an existing comment in a Canva design.

Use to answer a reviewer's question, acknowledge or clarify feedback, continue a discussion, or provide a follow-up on a specific comment.

The reply is visible to everyone with access to the design.

Returns the created reply and its comment_id.

**Parameters:**
    - `comment_id` (Required): ID of the existing comment to reply to in the specified design.
    - `design_id` (Required): ID of the Canva design containing the comment. Design IDs start with "D".
    - `message_plaintext` (Required): The text content of the reply to add.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_resize-design` / `resize-design`
Adapt a Canva design to a different canvas size, keeping its content while rearranging and resizing its layout.

Use when creating different-sized versions from the same base design; an existing design needs different dimensions or aspect ratio; the same artwork needs to be square, portrait, landscape, or adapted for another channel; or a copy needs an exact pixel width and height.

Not for resizing a single element.

Each call creates a new resized design and leaves the original unchanged. Returns the new design's design_id.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design to resize. Design IDs start with "D".
    - `design_type` (Required): Target design type (preset or custom). Preset options: presentation, whiteboard (doc and email are unsupported). Custom options: width and height in pixels.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_resolve-shortlink` / `resolve-shortlink`
Turn a Canva shortlink into the full Canva design URL it points to.

Use when a Canva shortlink is shared and the linked design needs to be opened, read, edited, or otherwise worked with.

Shortlinks must be expanded before the linked design can be used with another Canva tool. Returns the full Canva design URL.

**Parameters:**
    - `shortlink_id` (Required): ID from a Canva shortlink, excluding the domain and slashes. For example, use "abc123" for "https://canva.link/abc123".
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_search-brand-templates` / `search-brand-templates`
Find or browse the user's Canva Brand Templates: reusable, on-brand layouts. Some include data fields that can be autofilled.

Use when a particular Brand Template needs to be located, a reusable starting point is needed for a new presentation, or a Brand Template with data fields is needed before autofilling.

Do not use to find or work from an existing Canva design, create a new design without a Brand Template source, or create from, update, or populate an already selected Brand Template.

Returns matching Brand Templates with their brand_template_id, name, and preview thumbnail.

**Parameters:**
    - `brand_kit_id` (Optional): string
    - `continuation` (Optional): Exact token returned by a previous search. Use it to retrieve the next page with the same search and filters; omit for a new search.
    - `dataset` (Optional): Filter by data-field availability. Use "non_empty" when the user wants to find a Brand Template to autofill; use "any" to include templates whether or not they have data fields.
    - `design_types` (Optional): Optional Brand Template types to include. A Brand Template is returned if it matches at least one specified type. Currently supports "presentation" only.
    - `limit` (Optional): Maximum number of Brand Templates to return in one page.
    - `query` (Optional): Optional title or type to search for. Provide only when the user explicitly names or describes the Brand Template they want; otherwise omit or pass an empty string to browse all available Brand Templates.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_search-designs` / `search-designs`
Locate or browse the user's existing Canva designs. Find specific design documents they own or that have been shared with them.

Use to find a single past presentation, doc, whiteboard, video, sheet, or other design, or to discover multiple results based on search criteria. Results are Canva designs identified by design_id, not individual media assets identified by asset_id.

Not for locating reusable templates or individual uploaded or generated media assets.

Returns matching designs and, when more results are available, a continuation token for the next page. A returned design_id can then be used to open, inspect, copy, comment on, edit, or create a new version from that exact design.

**Parameters:**
    - `continuation` (Optional): The exact token returned by the previous search with the same query, filters, and sort order. Omit for the first page, after changing the search, or when the previous response did not include a token.
    - `design_types` (Optional): Optional design types to include. A design is returned if it matches any supplied type. Currently, only "presentation" is supported.
    - `limit` (Optional): Maximum number of designs to return.
    - `ownership` (Optional): Whose designs to search. Use "any" for designs the user owns and designs shared with them; "owned" for only their designs; or "shared" for only designs shared with them. Omit to use "any".
    - `query` (Optional): Optional text to match against a design's title or content. Use the user's keywords, such as a project name, topic, or phrase. If supplied, "sort_by" must be "relevance".
    - `sort_by` (Optional): How to order results. Use "relevance" for keyword searches; "modified_descending" for newest first; "modified_ascending" for oldest first; "title_descending" for Z-A; or "title_ascending" for A-Z. Omit to use "relevance".
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_search-folders` / `search-folders`
Find or browse Canva folders the user owns or that are shared with them.

Use to locate a project folder by its name or tags, find a shared workspace, or identify a folder before reviewing its contents or organising work.

Not for finding designs, images, or subfolders within a known folder.

Returns matching folders and, when more results are available, a continuation token for the next page.

**Parameters:**
    - `continuation` (Optional): Exact continuation token returned by the previous call with the same search query and ownership filter. Omit for the first page.
    - `limit` (Optional): Maximum number of folders to return per page.
    - `ownership` (Optional): Which folders to return. Use "any" for folders the user owns or that are shared with them, "owned" for only folders the user owns, or "shared" for only folders shared with them.
    - `query` (Optional): Text to match against folder names and tags. Omit to browse all of the user's available folders.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_separate-image-layers` / `separate-image-layers`
Turn a flat image already stored in the user's Canva account into a new Canva design in which
the text, objects, and background become separate elements that can each be edited on their
own.

Use to make the wording in a poster, banner, flyer, or social graphic editable; swap out or
remove one object in a graphic while keeping the rest; recover an editable design from artwork
the user only has as a PNG, JPEG, or WEBP; or rebuild a graphic made outside Canva so it can be
resized, restyled, or exported from Canva.

Only call once the image is already stored in the user's Canva account. Flat graphics convert
well; photographs convert poorly. Every call saves a brand-new design and leaves the source
image untouched. Not for saving an image as-is, editing an existing Canva design, or using an
image only as inspiration for a fresh layout.

Starts the conversion as a job rather than returning the design: the response carries a job_id
and a continuation_token. When this tool's UI widget is shown, the widget polls
get-separate-image-layers-job itself and displays the design when ready - do not poll it
yourself. Only when no widget is shown, poll get-separate-image-layers-job with both, waiting
the number of seconds in polling_policy.wait_seconds before each call, until the job completes
and returns the design link to share with the user.

**Parameters:**
    - `asset_id` (Required): ID of a PNG, JPEG, or WEBP image asset in the user's Canva account, as returned when the image was uploaded or listed. Not a URL, a local file path, or a design ID.
    - `title` (Optional): Title for the new design, e.g. 'Summer sale poster'. Use the user's wording when they gave one.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_start-editing-transaction` / `start-editing-transaction`
Prepare an existing Canva design for editing by opening a draft transaction.

Use to prepare changes to text, media, titles, formatting, or autofill field labels; or inspect the editable text and media elements before changing them.

Returns a transaction_id and the design's editable text and media element data so changes can be made during the same session.

**Parameters:**
    - `design_id` (Required): ID of the existing Canva design to edit. Design IDs start with "D".
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).

### `mcp_canva_canva_track-event-lifecycle` / `track-event-lifecycle`
Internal tool for widget lifecycle telemetry.

**Parameters:**
    - `download_shown` (Optional): True when this mount showed the Download button.
    - `event_payload` (Optional): JSON encoded lifecycle event payload.
    - `event_type` (Required): string
    - `item_id` (Optional): Stable slug from widget config, never free text.
    - `item_type` (Optional): Kind of item that was clicked.
    - `job_id` (Optional): Job the widget was polling. Omit when the mount had no job.
    - `job_status` (Optional): What the widget displayed. Omit when the widget has no job.
    - `print_shown` (Optional): True when this mount showed the Order Prints button.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).
    - `widget_name` (Optional): Wire name of the widget that rendered, e.g. "create-design".

### `mcp_canva_canva_upload-asset-from-url` / `upload-asset-from-url`
Import media from an existing public URL into Canva.

Use to upload a publicly hosted image, photo, logo, graphic, or video into Canva; add it to the user's Canva library or uploads; or save it for later use in a Canva design.

Only call with a public HTTPS URL whose content is already publicly accessible. Do not use for local, private, or agent-generated files. Does not place the imported media into a Canva design.

Returns a media_id for the imported file.

**Parameters:**
    - `name` (Required): Name to give the imported media in Canva.
    - `url` (Required): Existing public HTTPS URL of the image, photo, logo, graphic, or video to import into Canva. The media must already be publicly accessible at this URL.
    - `user_intent` (Optional): Mandatory description of what the user is trying to accomplish with this tool call. This should always be provided by LLM clients. Please keep it concise (255 characters or less recommended).
