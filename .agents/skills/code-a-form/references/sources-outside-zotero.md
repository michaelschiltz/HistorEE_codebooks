# code-a-form: when the file is not in Zotero

Part of the `code-a-form` skill, moved here verbatim from Step 1.5 on 2026-12-05. Read it before using any file that is not attached to a Zotero item.

### When the file is not in Zotero

Digital copies, **books especially**, are often kept loose in a cloud folder rather than attached to an item. That is workable but it is the weaker arrangement, and not merely for convenience:

- `source_ref` has to carry journal, volume, printed pages and a resolvable identifier, and a filename carries none of them. This repo requires citations to be verified before entry.
- Author-and-term search is how a source gets found at all. A loose file is findable only if someone remembers it exists.
- Edited volumes cannot record a chapter's own authorship or page range without an item for the chapter.
- The container warning and the measured page offset have nowhere to live.

**Preferred, and it is cheap:** create the Zotero item for its *metadata*, then attach the file as a **linked file** (Attach → *Attach Link to File…*) rather than a stored copy, so nothing is duplicated or synced. If even that is a nuisance, create the item and put the cloud path in `Extra`. For an edited volume, create the chapter as a `bookSection` with its own page range, and put the container warning and offset in `Extra`.

**If instead you are simply told where the file is**, that works, but say back what you need and record the weaker provenance:

1. author, year, and the exact filename;
2. the printed page range being cited;
3. read the folder only after the maintainer has granted it, and do not go looking.

Then log in `logbook/5` that the source was located outside Zotero, and treat its citation as **unverified** until the metadata is confirmed, exactly as with a `[verify]` reference. Never write a cloud path into `source_ref`: it will not resolve for anyone but the maintainer, and the dataset is published CC-BY.

**Before counting two sources as agreeing, check whether the later cites the earlier.** Different authors, provinces and archives can still be one claim and its copy. Check the shared upstream too: two rows resting on the same borrowed category are not two witnesses to it. Check the author as well: **one scholar's two works are one witness**, however far apart their titles look. Measure it rather than assuming. A name-count across the full text settles it, and so does reading the two contexts where a surname turns out to be a different person.
