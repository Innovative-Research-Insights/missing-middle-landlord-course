---
title: Publishing Guide
nav_exclude: true
---

# Publishing guide: Small-Scale Landlord Academy on GitHub

This guide covers two situations. **Part A** updates a repository where you already published the first, eight-week edition. **Part B** publishes to a new repository. Parts C through E cover review, editing, and maintenance. Everything is done in a web browser.

**How the site works.** GitHub stores the course files in a *repository*. A free feature called *GitHub Pages* turns them into a website. Lessons are plain text files written in Markdown (file names ending in `.md`). Each time you save a change, the site rebuilds within a minute or two.

---

## Part A. Update a repository that already has the first edition

The second edition renumbers the weekly modules, so eight old module files must be removed. Every other old file is replaced automatically when you upload a new file with the same name.

### Step A1. Unzip the new course folder

Unzip `missing-middle-landlord-course.zip` on your computer and open the folder.

### Step A2. Delete the eight old module files

In your repository on github.com, open the `modules` folder. For each file below, click the file name, click the **...** menu at the top right of the file, choose **Delete file**, and click **Commit changes**.

```
week-1-missing-middle.md
week-2-finding-property.md
week-3-financing-pro-forma.md
week-4-operating-numbers.md
week-5-nc-law-fair-housing.md
week-6-screening-leases.md
week-7-systems-operations.md
week-8-eviction-avoidance.md
```

Shortcut: with the repository open, press the period key (**.**) to open the web editor. In the file list on the left, hold Ctrl (Cmd on a Mac), click the eight files, press Delete, then click the Source Control icon on the left, type a message, and click **Commit & Push**. Close the tab when done.

### Step A3. Upload the new files in two batches

GitHub's upload page accepts up to 100 files at a time. The course has slightly more, so upload in two batches.

1. On the repository's main page, click **Add file > Upload files**.
2. **Batch 1:** from the unzipped folder, drag in these items together: the folders `_includes`, `_sass`, `assets`, `assessments`, `case-studies`, `modules`, `tools-online`, and `tools`, plus the loose files `_config.yml`, `index.md`, `start-here.md`, `framework.md`, `syllabus.md`, `README.md`, and `SETUP.md`. Wait for every file to list, type `Second edition, batch 1` in the commit box, and click **Commit changes**.
3. Click **Add file > Upload files** again.
4. **Batch 2:** drag in the folders `worksheets`, `forms`, `templates`, and `resources`. Commit with the message `Second edition, batch 2`.

### Step A4. Put your username back in the settings file

The new `_config.yml` replaced your old one. Open `_config.yml`, click the pencil icon, replace `YOUR-USERNAME` with your GitHub username on the "View on GitHub" line, and commit.

### Step A5. Check the build

Click the **Actions** tab and wait for a green check beside **pages build and deployment**. Then visit your site and refresh the page (hold Shift while clicking refresh to clear the old version from your browser). You should see the new home page with the navy banner and illustration. Continue with **Part C**.

---

## Part B. Publish to a new repository

1. Sign in at [github.com](https://github.com). Click **+**, then **New repository**.
2. Name it `missing-middle-landlord-course` (or another name using lowercase letters and hyphens). Select **Public**. Leave the README, .gitignore, and license boxes unchecked. Click **Create repository**.
3. Unzip the course folder on your computer.
4. On the new repository's page click **uploading an existing file** and upload in two batches exactly as described in **Step A3**. Drag the contents of the folder, not the folder itself, so that `index.md` sits at the top level.
5. Go to **Settings > Pages**. Under **Build and deployment**, set **Source** to **Deploy from a branch**, choose **main** and **/ (root)**, and click **Save**.
6. Open `_config.yml`, click the pencil icon, replace `YOUR-USERNAME` with your username, and commit.
7. Watch the **Actions** tab for a green check (one to three minutes).
8. Visit `https://YOUR-USERNAME.github.io/missing-middle-landlord-course/`.

---

## Part C. Review before you share it

The site's interactive features (calculators, quizzes, navigation, progress tracking, and the certificate) were run in a simulated browser before delivery, and the spreadsheets were recalculated and checked against the case study figures. The site as a whole could not be built with GitHub's software before delivery, so the first thing to do is look at it.

- [ ] **Home page:** banner, illustration, and twelve week cards in four phases appear. The left menu shows Start Here, the framework, syllabus, case studies, modules, calculators, assessments, worksheets, forms, templates, and resources.
- [ ] **A module page** (try Week 5): the progress strip at the top, the green framework lens, the tan case file boxes, three working calculators, the expandable readings, the assessment, and the Previous and Next buttons.
- [ ] **A calculator:** click "Load Case A," move a slider, and watch the results change.
- [ ] **An assessment:** answer a question and confirm the explanation appears. Mark a week complete and confirm the home page shows it.
- [ ] **The certificate page:** the checklist saves your checks. (The certificate itself appears only when all standards are met.)
- [ ] **On a phone:** open the site and try one calculator and one quiz.
- [ ] **Print** one worksheet and one module.
- [ ] **Download and open each spreadsheet.**
- [ ] **Watch every linked video** and remove any that are outdated or unavailable.
- [ ] **Run a link check** with a free online link checker.
- [ ] **Subject-matter review.** Because assessments now tell learners what is correct, review matters more than before. Ask:
  - a North Carolina real estate or landlord-tenant attorney to read Weeks 3, 7, 8, 9, 11, and 12, the quick reference, all forms, and the answers in `assets/js/quiz-data.js`;
  - a mortgage professional who closes owner-occupied two-to-four unit loans to read Weeks 2 and 5 and test the pro forma;
  - a CPA to read the tax sections of Weeks 6 and 12;
  - an insurance professional to read the insurance section of Week 6;
  - a fair housing specialist to read Weeks 7 and 8;
  - a housing authority staff member to read the voucher section of Week 8.
  Record each reviewer's name and date in `README.md`.
- [ ] **Brand review.** Twin City Housing Collective should confirm the name, tagline, co-branding lines, and certificate wording.
- [ ] **Local facts.** Confirm Winston-Salem ADU rules with planning staff, court filing fees with the Clerk of Superior Court, and every phone number in the local help directory.
- [ ] **Resident review.** Ask two or three people from the intended audience to try Weeks 1, 2, and 5 and tell you where they got lost.

---

## Part D. Edit and customize

### Edit a page

Open the file, click the pencil icon, change the text, click **Preview**, then **Commit changes**.

| You type | You get |
|:---------|:--------|
| `## Heading` | A section heading |
| `**bold**` | **bold** |
| `- item` | A bulleted list item |
| `[link text](https://example.org)` | A clickable link |

To undo a mistake, click **History** on any file and restore an earlier version.

### Special blocks used in the modules

Copy these patterns when you add content.

A framework lens (green box):

```
> **Framework lens: housing quality.** One or two sentences.
{: .lens }
```

A case file (tan box):

```
> **Case file: Tasha.** What happened and what she decided.
{: .casefile }
```

An instruction-type label inside a sentence:

```
<span class="tag tag-legal">Legal requirement</span>
<span class="tag tag-program">Program requirement</span>
<span class="tag tag-best">Best practice</span>
<span class="tag tag-ethical">Ethical commitment</span>
```

A calculator, an assessment, and the navigation block:

```
<div class="tool" data-tool="affordability" data-preset="Case A: Tasha"></div>
<div class="quiz" data-quiz="week05"></div>
<div class="module-nav" data-week="5"></div>
```

### Edit assessment questions

All questions are in `assets/js/quiz-data.js`. Each one looks like this:

```
["The question text?",
 ["First choice", "Second choice", "Third choice", "Fourth choice"], 1,
 "The explanation shown after answering."],
```

The number after the choices identifies the best answer, counting from zero (0 is the first choice, 1 the second). Keep the quotation marks, brackets, and commas exactly as they are. Do not use a double quotation mark inside the text; use a single one. After committing, open the page and confirm the assessment still appears. If it shows "Assessment not found," a comma or bracket is missing: use **History** to compare with the previous version.

### Change calculator defaults or case study figures

Calculators are defined near the middle of `assets/js/course.js` under `var TOOLS`. Each field lists its label, minimum, maximum, step, and starting value. Case study presets are on the `presets:` lines. If you change a case study's numbers, change them in three places: the case study page, the presets, and the example in the pro forma spreadsheet.

### Co-branding, names, and logos

| What | Where to change it |
|:-----|:-------------------|
| Site title and description | `_config.yml`, lines `title:` and `description:` |
| Footer line on every page | `_config.yml`, line `footer_content:` |
| Organization names at the bottom of the left menu | `_includes/nav_footer_custom.html` |
| Banner and co-brand bar on the home page | `index.md` |
| Certificate wording | `assets/js/course.js`, search for `Certificate of Completion` |
| Colors | `_sass/color_schemes/academy.scss` (links, headings, sidebar) and the first lines of `assets/css/course.css` |

The site currently shows the two organizations' names in type. To add logos, upload image files to `assets/img/` (for example `tchc-logo.png` and `iri-logo.png`), then in `index.md` replace each name inside the `cobrand-bar` block with an image tag such as `<img src="assets/img/tchc-logo.png" alt="Twin City Housing Collective" style="max-height:48px">`. To show a logo at the top of the left menu in place of the site title, add the line `logo: "/assets/img/tchc-logo.png"` to `_config.yml`.

The course title follows the reviewer's suggestion, "Small-Scale Landlord Academy." To use a different name, change `title:` in `_config.yml`, then search the repository for the old name (press **/** on the repository page) and replace it in `index.md`, `syllabus.md`, `README.md`, and `assets/js/course.js`.

### Add a new page

Click **Add file > Create new file** in the right folder, name it with a `.md` ending, and begin with:

```
---
title: "Your Page Title"
parent: Worksheets
nav_order: 20
---
```

Use the parent's exact title: `Weekly Modules`, `Case Studies`, `Online Calculators`, `Assessments`, `Worksheets`, `Forms`, or `Resources`. To add a thirteenth week you would also add it to the `WEEKS` list at the top of `assets/js/course.js` and add a matching `week13` block to `quiz-data.js`.

### Choose a license

Without a license, others may read the site but may not legally copy or adapt it. To allow reuse, add a file named `LICENSE` (GitHub offers templates). For educational content, a Creative Commons license such as CC BY-NC-SA 4.0 allows noncommercial reuse with credit. Update the License section of `README.md`.

### Optional improvements

- **Custom web address:** **Settings > Pages > Custom domain**.
- **Learner feedback:** turn on **Discussions** in **Settings > General**, or link to a form.
- **Collaborators:** **Settings > Collaborators**.
- **Visits:** **Insights > Traffic**.
- **Collecting scores for a cohort:** the site saves scores only in each learner's browser. For a facilitated cohort, ask participants to show their Progress and Certificate page, or mirror the final exam in a form tool that records responses.
- **Original videos:** `resources/video-library.md` lists suggested topics for two short videos per week.

---

## Part E. Maintenance calendar

| When | Task |
|:-----|:-----|
| Every January | Update FHA and conforming loan limits in Week 5 and the quick reference. Update "last reviewed" dates. Check the loan-limit hints in the cash to close calculator. |
| Every July or August | After the legislative session, review changes to G.S. Chapters 42, 41A, and 160D. Update Weeks 3, 7, 8, 9, and 11, the quick reference, and any affected assessment answers. |
| By July 2027 | Update Week 3 with your city's adopted ADU rules under S.L. 2026-59. |
| When federal guidance changes | Re-read the assistance animal and criminal history passages in Weeks 7 and 8 and the related assessment explanations. |
| Twice a year | Run a link check; verify phone numbers in the local help directory; confirm videos still play. |
| Every change | Describe what you changed in the commit message. The History tab is the public revision record. |

---

## Troubleshooting

**Red X in the Actions tab.** Open the failed run and read the last lines of the log. The usual cause is a typing error in `_config.yml` or in the block at the top of a page (a missing quotation mark or a stray tab). Fix the file named in the error and commit.

**The site has no styling, or the banner and cards are plain text.** Confirm that `_config.yml` is at the top level and that the folders `_includes`, `_sass`, and `assets` were uploaded. If the build log mentions `academy`, confirm the file `_sass/color_schemes/academy.scss` exists; as a temporary fix, change `color_scheme: academy` to `color_scheme: light` in `_config.yml`.

**Calculators or assessments do not appear.** Confirm `assets/js/course.js` and `assets/js/quiz-data.js` exist. If you recently edited `quiz-data.js`, restore the previous version from **History** and try your edit again.

**Old "Week 1" through "Week 8" pages appear twice in the menu.** The old module files were not deleted. Repeat Step A2.

**You still see the old site.** Hold Shift and click refresh, or open the site in a private window.

**A link between pages is broken.** Links are relative to the file they sit in and are case sensitive. From a module, a worksheet is `../worksheets/file-name.md`.

**"404" page.** Wait five minutes. Then check **Settings > Pages** shows **main** and **/ (root)** and that `index.md` is at the top level.
