# AGENTS.md — Submitting and Reviewing Pull Requests

Guidance for AI agents (and students) preparing a Pull Request (PR) to
`VIRUSxDISCVRY` for review.

## 1. What a PR contains

One PR = one submission. Touch nothing outside your own files.

| Submission | Markdown file | Supporting files |
|---|---|---|
| Tool tutorial | `tools/<ToolName>.md` (copy of `template/toolTemplate.md`) | `tools/img/<ToolName>/` |
| Virus report | `virus/<Genus_species>.md` (copy of `template/virTemplate.md`) | `virus/img/<Genus_species>/` |
| Video description (with a virus report) | `virus/vid/<Genus_species>_desc.md` (copy of `template/vidTemplate.md`) | `virus/img/<Genus_species>/thumbnail.png` |

- `<Genus_species>` is the full virus name, identical (including case) in the
  report filename, the image folder and the `_desc.md` filename. Do not
  abbreviate (`P_rumenrex`, `Partitivirus_rumenrex`).
- Markdown files sit directly in `tools/`, `virus/` or `virus/vid/`: never in
  the repo root, and not in `template/`.
- All images and data go in your own `img/<name>/` folder: never loose in
  `img/`, and never in new top-level folders (`Images/`, `Data/`, ...).
- If a tutorial for your tool already exists, edit that file in place and add
  yourself to its author line; do not delete, rename or replace it. Submit a
  parallel version (e.g. `AlphaFold3b.md`) only if it is substantially different.

## 2. Workflow

1. Fork `ababaian/VIRUSxDISCVRY` and clone your fork. Start from a **fresh,
   up-to-date** fork: stale forks produced merge conflicts and PRs that
   deleted other students' files.
2. **Copy** the template to its new name. Never edit, move, rename or delete
   anything in `template/`.
3. Add your files, then stage them by explicit path (`git add virus/<Genus_species>.md
   virus/img/<Genus_species>/`). Avoid `git add .` and `git commit -a`, which
   sweep in dot files and stray edits.
4. Run the checklist in section 5, commit with a descriptive message
   (`Add Genus species report and video description`), and push to your fork.
5. Open the PR with base `ababaian/VIRUSxDISCVRY:main`. Give it a specific
   title (not "Added mytool Tutorial", "Final", "Lab 12") and a body stating
   your name, what is being added, and any generative-AI use.
6. To address review comments, push new commits to the **same branch**; the PR
   updates itself. Do not open a second PR and do not close the PR yourself:
   it stays open until the admin merges it. Review comments are inline
   under the "Files changed" tab. Comment "Ready for review" when done.
7. If the PR has merge conflicts or a tangled history, re-fork the current
   repo, re-apply only your files, and open one new PR that references the old one.

## 3. Common errors to avoid

- **Markdown only.** GitHub renders the `.md` directly: no `.Rmd`, `.html`,
  YAML front-matter header, R chunks (`knitr::include_graphics`), raw HTML
  sizing attributes or LaTeX.
- **Replace every `{braced}` template placeholder** and delete the braces,
  `{Q1A}`-style question tags and template instructions. Keep the top-level
  sections (`Abstract`, `Results`, `Discussion`, `References`,
  `Viral Short Story`), but write your own descriptive sub-section titles
  that state the finding. It is a report, not a homework answer: no "Q3",
  "Bonus", assignment preamble, fact lists or notes-to-self. Delete empty sections.
- The title is a single level-1 `#` header; put a space after every `#`.
- **Author line:** link to your real GitHub profile
  (`[Name](https://github.com/<id>)`) or remove the link. Add the real video
  link, or remove that line. Note generative-AI use on the author line.
- **Images** are embedded with a relative path from the markdown file, plus alt text:
  `![Figure 1. Genome map](img/<Genus_species>/genome_map.png)`.
  - Not `[text](path)` (that is a link, not an image), not `virus/img/...`,
    `./`, `~/`, `../`, a path on your computer, or a URL to another repo.
    From `virus/vid/`, the thumbnail path is `../img/<Genus_species>/thumbnail.png`.
  - Paths are case-sensitive on GitHub: `fig.PNG` ≠ `fig.png`.
  - Alt text is a short title only, shown if the image fails to load. It is
    never empty and never holds the legend.
- **Figure legends** go in plain text directly below each image, numbered
  sequentially (`Figure 1. Title. Description and how it was made.`), and each
  figure is referenced in the text. A very wide figure (e.g. an MSA) can be a link.
- **Sequences, accessions and commands** use code formatting: inline `` `SRR123456` ``
  for accessions and tool names; fenced blocks for sequences, file contents and
  shell commands (with manual line breaks so they do not overflow). Prose,
  including figure legends and the abstract, is never in a code block; only
  the short story is.
- Avoid links that expire (BLAST/job result pages, interactive sessions); use a
  screenshot or plain text.
- The video description must be under 5,000 characters, and the `_desc.md`
  contains only what goes into that description.

## 4. Files

- **Names:** only letters, digits, `_`, `-` and `.`. No spaces, brackets or
  other special characters in any file or folder name. Use descriptive names
  (`rdrp_alignment.png`, not `1.png`, `Rplot.png`, `image (2).png`,
  `cover.jpg.jpg`). When you rename or move a file, update every reference to it.
- **Never commit:** dot files (`.DS_Store`, `.Rhistory`, `.gitignore`),
  `*.Rproj`, `*:Zone.Identifier`, empty placeholder or temp files, video files
  (`.mp4`: link to the video instead), `.html`, `.pdf`, `.zip`, `.ipynb`,
  `.rtf`, `.xlsx` (use `.csv`), `.cif`/AlphaFold output, or copies of the
  course `data/` files.
- **Size:** each image, including the thumbnail, under ~1 MB (compress or
  crop away empty margins); no file over 1 MB. For large sequence sets give a
  list of accessions and the method, not a FASTA dump.
- **Supporting data** is welcome when small: the MSA (`.fa`), tree file,
  `.bib`, and tables as `.csv`. Use `.fa`/`.txt` for sequences, with a
  descriptive FASTA header, and link the files from the report.

## 5. Checklist before opening or approving a PR

Run from the repo root; reviewers should apply the same checks to the PR diff.

```sh
git fetch https://github.com/ababaian/VIRUSxDISCVRY main
git diff --stat FETCH_HEAD...HEAD          # ONLY your own new files appear
git diff --name-status FETCH_HEAD...HEAD   # no D (deleted) or R (renamed) rows
git diff --name-only FETCH_HEAD...HEAD | grep -E ' |\(|\)|(^|/)\.|\.(html|Rmd|pdf|zip|mp4|ipynb|rtf|xlsx|cif|Rproj)$'   # expect no output
grep -n '[{}]' virus/<Genus_species>.md virus/vid/<Genus_species>_desc.md   # expect no template braces
find virus/img/<Genus_species> -size +1M   # expect no output
```

- [ ] Changed files are limited to one submission; `template/`, `README.md`,
      `data/` and other people's files are untouched (the instructor updates
      the `README.md` index).
- [ ] File and folder names follow sections 1 and 4, with matching case.
- [ ] Every image path in the markdown resolves to a file in this PR, and every
      image in the PR is used.
- [ ] Every figure has alt text, a number and a legend below it.
- [ ] No placeholders, default headings or assignment language remain.
- [ ] The rendered markdown on your fork's GitHub page looks right: images
      load, tables and headers render.

## 6. For automated reviewer

Review against sections 1–5 and comment inline on the offending file or line
with the specific fix (for example, the corrected path). Flag structure and
formatting problems first: wrong location or name, modified templates,
forbidden or oversized files, broken image paths, leftover placeholders,
missing legends. Scientific feedback is human-only and avoided by bot-review:
you can ask for method, a statistic (query coverage, percent identity, e-value)
or a citation where a claim lacks one.
Do not rewrite the student's text or analysis; the work and its conclusions 
must remain their own.

QED