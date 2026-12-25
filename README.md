# First News App

Build a small news app from Maryland's records of solid waste violations: a page that lists every site, and a page about each one. You'll write the first version by hand, then add to it with Claude.

This tutorial is for JOUR328O/628O, News Applications, at the University of Maryland.

## Start here

1. On GitHub, click **Use this template**, then **Create a new repository**. Make it public, in the NewsAppsUMD organization.
2. In your new repository, click **Code**, then **Codespaces**, then **Create codespace on main**. The first time takes a few minutes.
3. When the terminal is ready, run:

   ```
   uv run check.py
   ```

   It should say it can't find `explore.py`. That's right. You haven't written it yet.

4. Open [part-1-by-hand.md](part-1-by-hand.md).

If something else goes wrong, copy the error message and post it in Slack.

## The two parts

| Part | When | You | What Claude may do |
|---|---|---|---|
| [1. Build it by hand](part-1-by-hand.md) | Week 2 | Type the code from empty files | Explain only |
| [2. Build with Claude](part-2-with-claude.md) | Practice for weeks 11 and 12 | Write the spec, read the changes, check the facts | Build one step at a time |

Claude's instructions are in [CLAUDE.md](CLAUDE.md). You can read them, and you'll add to them.

## What's here

- `data/` holds the violations, site locations and [notes on what can go wrong](data/README.md). Don't edit these files.
- `check.py` checks your Part 1 work.
- `static/sortable.js` makes a table sortable.
- `docs/` is an older version of this tutorial, about Baltimore 911 calls. You don't need it.

## About this app

*Replace this section with your own answers when you finish.*

- What was hard?
- What still doesn't work?
- What would you try next?

## Credits

Ben Welsh created First News App for Investigative Reporters and Editors in 2014. Armand Emamdjomeh taught a later version with him. Derek Willis adapted it for the University of Maryland. The [911 calls version](https://first-news-app-umd.readthedocs.io/en/latest/) is still online.
