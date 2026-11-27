---
title: Publishing Guide
nav_exclude: true
---

# Publishing guide: putting this course on GitHub

This guide takes you from the downloaded folder to a live course website using only your web browser. Plan on 20 to 30 minutes for Steps 1 through 8.

**What you are building.** GitHub stores the course files in a *repository*. A free GitHub feature called *GitHub Pages* turns those files into a website automatically. The lessons are plain text files written in Markdown (file names ending in `.md`), so you can edit them in the browser without special software. Each time you save a change, the website rebuilds itself within a minute or two.

---

## Part 1: Publish the site

### Step 1. Sign in to GitHub

Go to [github.com](https://github.com) and sign in. Note your username; it becomes part of the website address.

### Step 2. Create the repository

1. Click the **+** in the upper right corner, then **New repository**.
2. **Repository name:** `missing-middle-landlord-course` (you may choose another name; use lowercase letters and hyphens).
3. **Description:** `Eight-week self-directed course for owner-occupant landlords of missing middle housing in North Carolina`.
4. Select **Public**. (GitHub Pages is free for public repositories. Private repositories need a paid plan to publish a site.)
5. Leave "Add a README file," ".gitignore," and "license" **unchecked**. The course folder already contains a README.
6. Click **Create repository**.

You will land on a nearly empty page titled "Quick setup."

### Step 3. Unzip the course folder on your computer

Find `missing-middle-landlord-course.zip` in your downloads and unzip it (double-click on a Mac; right-click and choose **Extract All** on Windows). Open the resulting folder. You should see `_config.yml`, `index.md`, `README.md`, `SETUP.md`, `syllabus.md`, and the folders `modules`, `worksheets`, `forms`, `templates`, `resources`, and `tools`.

### Step 4. Upload the files

1. On the Quick setup page, click the link **uploading an existing file**. (If you do not see it, click **Add file**, then **Upload files**.)
2. In your computer's file window, open the unzipped folder, select **everything inside it** (Ctrl+A on Windows, Cmd+A on Mac), and drag the selection onto the GitHub upload area. Drag the contents of the folder, not the folder itself, so that `index.md` sits at the top level of the repository.
3. Wait until every file is listed. Folders are preserved in Chrome, Edge, and Firefox. There are about 50 files, which is within GitHub's limit of 100 per upload.
4. Scroll down to **Commit changes**. In the first box type `Add course files`. Leave "Commit directly to the main branch" selected.
5. Click **Commit changes**.

**Check your work:** the repository's main page should now list the folders and files, with `README.md` displayed below them. Click into `modules` and confirm that eight week files are present. Click into `templates` and confirm six `.xlsx` files.

### Step 5. Turn on GitHub Pages

1. Click **Settings** (the tab along the top of the repository, not your account settings).
2. In the left menu, click **Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Under **Branch**, choose **main**, leave the folder as **/ (root)**, and click **Save**.

### Step 6. Put your username in the settings file

1. Click the **Code** tab, then click the file `_config.yml`.
2. Click the pencil icon (**Edit this file**).
3. Find the line containing `YOUR-USERNAME` and replace those words with your GitHub username. If you chose a different repository name in Step 2, change that part of the address as well.
4. While you are here, you may change the `title:` and `description:` lines to whatever you want the site to be called.
5. Click **Commit changes**, then **Commit changes** again in the box that appears.

### Step 7. Wait for the first build

1. Click the **Actions** tab. You will see a job named **pages build and deployment**. A yellow dot means it is running, a green check means it finished, and a red X means it failed (see Troubleshooting below).
2. The first build usually takes one to three minutes.

### Step 8. Visit your site

Go to:

```
https://YOUR-USERNAME.github.io/missing-middle-landlord-course/
```

The same address appears at the top of **Settings > Pages** once the site is live. You should see the course home page with a navigation menu on the left (or under the menu button on a phone) and a search box at the top.

To make the address easy to find, return to the repository's main page, click the gear icon beside **About** on the right side, check **Use your GitHub Pages website**, and save.

---

## Part 2: Review before you share it

### Step 9. Pre-launch review list

The course was assembled from public sources in November 2026. The site builds from a standard, widely used configuration, but it could not be test-built before delivery, so your first job is to look at every page.

- [ ] **Click through every page** in the left menu. Confirm tables display correctly and that worksheet and form links open.
- [ ] **Download and open each spreadsheet** from the Templates page. Change a yellow input and confirm the results change.
- [ ] **Print one worksheet and one form** from your browser to check the layout.
- [ ] **Watch every linked video.** The links were matched to published titles and descriptions but the videos were not viewed in full. Remove or replace any that are outdated, off topic, or no longer available.
- [ ] **Run a link check.** Paste your site address into a free online link checker and fix anything broken.
- [ ] **Legal review.** Ask a North Carolina landlord-tenant attorney (and ideally a Legal Aid housing attorney as well) to read Weeks 5, 6, and 8, the NC law quick reference, and all ten forms.
- [ ] **Lending review.** Ask a loan officer who closes owner-occupied two-to-four unit loans, and an NCHFA participating lender, to read Week 3 and test the pro forma.
- [ ] **Local facts.** Confirm the Winston-Salem ADU rules with planning staff, the summary ejectment filing and service fees with the Clerk of Superior Court, and every phone number in the local help directory.
- [ ] **Resident review.** Ask two or three people from the intended audience to try Week 1 and Week 3 and tell you where they got lost.
- [ ] **Decide on a license and branding** (Steps 11 and 12).

---

## Part 3: Edit and maintain the course

### Step 10. How to edit a page

1. In the repository, open the file (for example `modules/week-3-financing-pro-forma.md`).
2. Click the pencil icon.
3. Make your change. A few Markdown basics:

   | You type | You get |
   |:---------|:--------|
   | `## Heading` | A section heading |
   | `**bold**` | **bold** |
   | `- item` | A bulleted list item |
   | `[link text](https://example.org)` | A clickable link |
   | `[Week 4](week-4-operating-numbers.md)` | A link to another course page in the same folder |

4. Click **Preview** to see the result, then **Commit changes**. The site updates in a minute or two.

**To add a video** to a module, add a line under the module's "Watch" heading:

```
- Producer name, [Title of the video](https://www.youtube.com/watch?v=XXXXXXXXXXX) (length).
```

Add the same video to `resources/video-library.md`.

**To add a new page**, click **Add file > Create new file** inside the right folder, name it with a `.md` ending, and begin the file with this block (called front matter), which tells the site where the page belongs in the menu:

```
---
title: "Your Page Title"
parent: Weekly Modules
nav_order: 9
---
```

Use `parent: Worksheets`, `parent: Forms`, or `parent: Resources` for pages in those sections.

**To replace a spreadsheet or add a PDF**, open the folder, click **Add file > Upload files**, and upload a file with the same name to overwrite the old one. Link to a new file from any page with `[Link text](file-name.pdf)`.

**To undo a mistake**, click the **History** (clock) link on any file to see earlier versions. Nothing is ever lost.

### Step 11. Choose a license

Without a license, others may read the site but may not legally copy or adapt it. If you want other organizations to reuse the course, add a license: on the repository's main page click **Add file > Create new file**, type `LICENSE` as the name, and click **Choose a license template**. For educational content, many authors prefer a Creative Commons license (for example CC BY-NC-SA 4.0, which allows noncommercial reuse with credit); for that, paste the license text from creativecommons.org into the file and update the License section of `README.md`.

### Step 12. Optional improvements

- **Branding.** Add a logo by uploading an image to a new `assets/images` folder and adding the line `logo: "/assets/images/your-logo.png"` to `_config.yml`.
- **Custom web address.** In **Settings > Pages > Custom domain**, enter a domain or subdomain you own (for example `landlordcourse.yourorganization.org`) and follow GitHub's instructions for the DNS record.
- **Feedback from learners.** Turn on **Issues** or **Discussions** in **Settings > General > Features**, and link to it from the home page, or link to a simple online form.
- **Collaborators.** In **Settings > Collaborators**, invite colleagues by GitHub username so they can edit.
- **Usage statistics.** **Insights > Traffic** shows visits for the past 14 days.
- **Working offline.** The free GitHub Desktop application lets you edit files on your computer and sync them, which is convenient for large revisions.
- **Certificates or quizzes.** GitHub Pages serves static pages only. For graded quizzes, enrollment, or completion certificates, link out to a form tool or move the content to a learning platform later. The Markdown files will transfer easily.

### Step 13. Maintenance calendar

| When | Task |
|:-----|:-----|
| Every January | Update FHA and conforming loan limits in Week 3 and the quick reference. Update the "last reviewed" dates. |
| Every July or August | After the legislative session, review changes to G.S. Chapter 42 and Chapter 160D and update Weeks 2, 5, and 8 and the quick reference. |
| By July 2027 | Update Week 2 with your city's adopted ADU rules under S.L. 2026-59. |
| Twice a year | Run a link check; re-verify phone numbers in the local help directory; confirm videos still play. |
| As needed | Record what you changed in each commit message so the History tab serves as a revision log. |

---

## Troubleshooting

**The Actions tab shows a red X.** Click the failed run, then the failed step, and read the last lines of the log. The usual cause is a typing error in `_config.yml` or in the front matter block at the top of a page (a missing quotation mark or a stray tab). Open the file named in the error, fix it, and commit; the build runs again automatically.

**The site appears but has no styling or menu.** Confirm `_config.yml` is at the top level of the repository (not inside a subfolder) and contains the line `remote_theme: just-the-docs/just-the-docs`. If you uploaded the folder itself rather than its contents in Step 4, move the files up one level or delete the repository and repeat Steps 2 through 4.

**The address gives a "404" page.** Wait five minutes and refresh. Then check that **Settings > Pages** shows **main** and **/ (root)**, and that `index.md` is at the top level.

**A link between pages is broken.** Links are relative to the file they sit in. From a module, a worksheet is reached with `../worksheets/file-name.md`. Check spelling and capitalization exactly; web addresses are case sensitive.

**A page is missing from the menu.** Check that its front matter has a `title:` and the correct `parent:` spelled exactly as the parent page's title.

**You want to start over.** In **Settings > General**, scroll to the bottom and choose **Delete this repository**, then begin again at Step 2.
