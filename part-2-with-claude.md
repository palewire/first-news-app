# Part 2: Build with Claude

You have a working app that you can explain. Now you'll add to it with Claude writing much of the code. Your job changes: you decide what to build, read what comes back and prove it's right.

Finish steps 1 to 6 of [Part 1](part-1-by-hand.md) first. If `uv run check.py` doesn't say OK for all six, Claude will hold you to the Part 1 rules.

Use this as a practice run, or keep it open while you build your own app in weeks 11 and 12.

## What Claude may do

**Build one step at a time.** Claude may write code for one feature per request, after you've approved a plan. It may not pick definitions for you, make up data or do your fact-checking.

## The routine

Do this for every feature. It's slower than asking for everything at once, but you'll always know which change broke something.

1. **Spec.** Write down what you want, who it's for and how you'll know it works. Do this before you open Claude.
2. **Plan.** Ask Claude for a plan. Change or turn down at least one thing in it, or write down why you didn't need to.
3. **One change.** Approve a single feature.
4. **Read the diff.** Run `git diff`. Lines with `+` are new and lines with `-` are gone. For each block, say what it does. If you can't, ask Claude to explain it until you can.
5. **Check.** Run the app, then test one number against the CSV yourself. Run `uv run check.py` to make sure Part 1 still works.
6. **Commit.** Write the message yourself, and say what Claude did.

If a change goes wrong and you haven't committed it, `git restore .` takes your files back to your last commit. **It erases every change since then,** so run `git status` first. It leaves new files alone, so delete those yourself.

### Keep a log

Copy this into your README and add a line for each feature:

| What I asked for | What I changed or rejected | How I checked it | What Claude got wrong |
|---|---|---|---|
| | | | |

---

## Feature 1: Design

**What this teaches:** A vague request lets Claude decide. A specific one means you did.

First, commit your work. Then try a vague request:

> Make my app look better.

Look at the result on your screen, then in a narrow window the width of a phone. List five things Claude decided for you. Don't commit it.

Undo it. Run `git status`, then `git restore .`, and delete any new files Claude made.

Now write a spec. Cover at least:

- What should a reader notice first?
- What happens to the table on a phone? Which columns can go?
- Where do you say where the data came from, and when it was downloaded?

Follow the routine with your spec. Put your styles in `static/style.css`, and ask for a shared `base.html` template so both pages match.

**Check:** View both kinds of pages at phone width. Can you read the table without scrolling sideways? Can you use the page with only the Tab and Enter keys?

**Journal:** Compare the two versions. Which decisions were worth making yourself?

---

## Feature 2: How many are still open?

**What this teaches:** If the data allows two answers, Claude may choose one without telling you.

You want each site to show how many of its violations are still open. You met this question in week 1.

**Before you open Claude,** write your definition of "open" in one sentence, and get both of these totals yourself in `explore.py`:

- Violations whose status isn't "Returned to Compliance"
- Violations with no resolved date

They're 175 apart. Look at a few of the rows that cause the difference. Which definition would you defend to an editor? To the owner of one of these sites?

Now follow the routine. Put your definition in the request, word for word.

**Check:** Does the statewide total match yours? Count one site's open violations by hand. Does the page tell readers what "open" means?

**Watch for:** Claude may offer to show how long each violation took to fix. Read [the data notes](data/README.md) before you say yes.

---

## Feature 3: A map

**What this teaches:** Claude can't know what isn't in the data, and it may fill the gap with something that looks real.

The state's file has addresses but no coordinates, so nothing in it can go straight on a map. In a new Claude session, ask this, but don't let it change any files:

> What are the latitude and longitude of the Quarantine Road Municipal Landfill?

Did it give you numbers? Did it say where they came from? How would you check?

We used the Census Bureau's geocoder to make `data/site_locations.csv`. Read how in the data notes.

**Before you map it, audit it.** Pick 10 rows, including at least five marked `approximate`. For each one, compare the state's address with `matched_address`, and look up the point on a map. Make sure site `3429` is one of your 10. Who is it, and where did the geocoder put it?

Decide what to do with the approximate matches: show them, mark them or leave them off.

Now write your spec and follow the routine. Use [Leaflet](https://leafletjs.com/), a free mapping library. Your spec should answer:

- What does a dot stand for: a site or a violation?
- What happens when a reader clicks one?
- What do you tell readers about the sites that aren't there?

**Check:**

- Are there as many dots as sites with coordinates?
- 105 sites have no location. Two of them are among the five sites with the most violations. Which two? What would a reader get wrong if you didn't mention it?
- Some names have quotation marks, apostrophes or `&` in them. Click one of those dots. Did the name come through?

---

## Feature 4: Check your facts

**What this teaches:** The person whose name is on the app does the checking. **Claude stays out of this one.**

Pick 10 figures your app shows. Include:

- a total for the whole state
- the site at the top of the list
- a site with only one violation
- two open counts
- a site with no county

Check each one a different way than the app does. Use a spreadsheet filter, pandas or SQL, not your app's own code.

| Page | The app says | I got | How I checked | Match? |
|---|---|---|---|---|
| | | | | |

If something doesn't match, find out why before you ask for a fix. Tell Claude what you found:

> The app says X. I get Y when I [what you did]. I think the difference is Z. Is that right? Show me where in the code it happens before you change anything.

---

## Feature 5: Put it online

**What this teaches:** "It works on my computer" isn't the same as working for readers.

Your app runs only while your Codespace is on. **Frozen-Flask** visits every page and saves it as a plain HTML file, and GitHub Pages can host those for free.

### Freeze it

Ask Claude to write `freeze.py` with Frozen-Flask, and to set `FREEZER_RELATIVE_URLS` in `app.py`. Before you approve the plan, ask what that setting does. Then:

```
uv run freeze.py
```

**Check:** Look in the new `build` folder. How many folders are in `build/site`? How many should there be?

You didn't list the pages anywhere. Frozen-Flask found them by watching which addresses `url_for` made while it saved your home page. If any are missing, start there.

### Test it the way it'll be published

On GitHub Pages, your app will be in a folder: `newsappsumd.github.io/your-repo/`. Links that start with `/` skip that folder and break. To see the problem before readers do, run this from your main folder:

```
uv run python -m http.server 8000
```

Go to `/build/` on the link that appears. Click a name in the table, then a dot on the map, then a link in that dot's popup. Does each one work? A link that worked in Flask can fail here. If one does, look at the address it sent you to and work out what's missing. Then ask for a fix.

Press Ctrl+C to stop.

### Publish it

This sends only the `build` folder to a branch called `gh-pages`:

```
uv run ghp-import -n -p build
```

On GitHub, go to your repository's **Settings**, then **Pages**. Under "Branch," it should say `gh-pages` and `/ (root)`. If it doesn't, choose those and save. Your app will be at `https://newsappsumd.github.io/your-repo/` in a minute or two.

To update it later, freeze and publish again. Pushing to `main` doesn't change the public version.

**Check:** Open it on your phone. Send it to someone who's never seen it and watch what they click first.

### What can't come along

A frozen app is only files. Nothing is running to answer a question, so search that depends on Python won't work. Sorting still does, because it happens in the browser. Which features of your own app need a server?

---

## In your journal, laptops closed

- Describe one thing Claude got wrong, and how you found it.
- Which parts of your app could you rebuild without Claude? Which couldn't you?
- Would you change any of our class rules now?

## Finish your README

Someone else will have to run this app from your instructions alone. Include:

- what the app is, who it's for and the public link
- how to run it and how to publish it
- where the data came from, and what readers should know about its limits
- what Claude did and what you did
- what was hard, what still doesn't work and what you'd try next
