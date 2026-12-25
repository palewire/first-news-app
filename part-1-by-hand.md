# Part 1: Build it by hand

In week 1, Claude built an app from this data in one try. Now you'll build a smaller one yourself, starting from empty files. By the end you'll have a page that lists 668 sites and a page for each one. That's the shape of most news apps.

The code gets less complete as you go. Early steps show you everything. Later ones describe what to write and leave the typing to you.

## What Claude may do

**Explain only.** Claude may explain an error, a term or code you've written. It may not write, edit or complete code for you. Start it in a second terminal, in plan mode:

```
claude --permission-mode plan
```

This is a rule we're agreeing to, not a lock. You could get around it, but you'd skip the part of the class that lets you catch Claude's mistakes later.

## How each step works

1. **Predict.** Before you run anything, write down what you think will happen.
2. **Type it.** Don't paste. Your typos are how you'll learn to read errors.
3. **Run it.** Was your prediction right?
4. **Break it.** Make the change described and see what happens. Then undo it.
5. **Explain it.** Answer the question in your journal, in your own words.

**When you get an error,** read the last line first, then find the line number above it. Write down what you think went wrong. *Then* ask Claude, like this:

> I got this error: [paste it]. I think it means [your guess]. Am I right? Don't give me the fix.

**To check your work** at any point:

```
uv run check.py
```

**When a step works, save it:**

```
git add .
git commit -m "Say what changed, in your own words"
git push
```

---

## Step 1: Read the file

Open `data/solid_waste_2026-12-24.csv` and look at a few rows. Then read [the notes about the data](data/README.md). What does one row stand for?

Create a file called `explore.py` in the main folder and type this:

```python
import csv

with open("data/solid_waste_2026-12-24.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

print(len(rows))
print(rows[0])
```

- `import csv` loads a tool that comes with Python.
- `csv.DictReader` turns each line of the file into a **dictionary**: a set of labels, called keys, that each have a value. The labels come from the file's top row.
- `list(...)` puts all those dictionaries in a **list**, in order.
- `rows[0]` is the first one. Python counts from zero.

**Predict:** What will the two `print` lines show?

**Run it:**

```
uv run explore.py
```

**Now add a line** that prints only the first row's county. The pattern for getting one value out of a dictionary is `row["label"]`.

**Break it:** Change `"county"` to `"County"` and run it again. What does the last line of the error tell you?

**Explain it:** What's the difference between `rows`, `rows[0]` and `rows[0]["county"]`?

---

## Step 2: Count by county

How many violations does each county have? You answered this in week 1 with pandas, in about one line. Here you'll do what pandas did for you.

This example counts something else, the `media` column. Add it to the bottom of `explore.py`:

```python
counts = {}
for row in rows:
    media = row["media"]
    if media not in counts:
        counts[media] = 0
    counts[media] = counts[media] + 1

for media in counts:
    print(media, counts[media])
```

`counts` starts as an empty dictionary. The loop looks at one row at a time. The indented lines happen once for every row.

**On paper first:** Suppose the first four rows are Hazardous, Refuse, Hazardous, Hazardous. Write down what `counts` holds after each row.

**Run it.** Then **change it to count counties instead**, and rename the variables so they say what they hold.

**Break it:** Delete the two lines that start with `if` and `counts[...] = 0`. Which value does the error name, and why that one?

**Explain it:** Compare your county counts with your week 1 answers. Do they match? One count has no county next to it. Why?

---

## Step 3: Group rows by site

This is the most important step in Part 1. Our app needs a page for each *site*, but the file has a row for each *violation*. One landfill has 59 rows.

You need a dictionary like this, where each site's ID leads to a list of its rows:

```
{
    "6980": [row],
    "13670": [row, row, row, ...],
    ...
}
```

It's the pattern from step 2 with one change. Instead of adding 1 to a number, you'll add a row to a list.

Create a file called `sites.py`. This time it holds a **function**, a named set of instructions that other files can use. Type the outline, then replace each comment with code:

```python
import csv


def load_sites():
    with open("data/solid_waste_2026-12-24.csv", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    sites = {}
    # Go through the rows one at a time.
        # Get this row's site ID, from the ai_id column.
        # If we haven't seen this ID before, give it an empty list: []
        # Add this row to that ID's list.
    return sites
```

To add something to a list, use `some_list.append(thing)`.

<details>
<summary>Hint, if you've been stuck for five minutes</summary>

Put your step 2 code next to this outline. Which line in step 2 does each comment match? Only two lines need to do something different.
</details>

**Predict:** How many sites should there be? How many rows, if you add up every site's list?

**Run the checker.** Running `sites.py` by itself prints nothing, because it describes a function and never uses it.

```
uv run check.py
```

**Break it:** Indent `return sites` so it lines up with the code inside your loop. Run the checker again. Python gives **no error**, but the answer is wrong. Why does it find that number of sites?

**Explain it:** Why group by `ai_id` and not by `ai_name`? Look at the data notes for a clue.

---

## Step 4: A page that says something

So far you've printed to the terminal. **Flask** lets your Python answer a web browser instead.

Create `app.py`:

```python
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(port=8000, debug=True)
```

- `@app.route("/")` tells Flask to run the function below it when someone asks for the home page.
- `render_template` finds an HTML file and sends it back.
- The last two lines start the app when you run this file.

Create a folder called `templates`. Flask looks for that exact name. Inside it, create `index.html`:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>Solid waste violations in Maryland</title>
  </head>
  <body>
    <h1>Write a headline here that tells readers what they can find out</h1>
  </body>
</html>
```

**Run it:**

```
uv run app.py
```

Open the link that appears. Leave the app running, and use another terminal for other commands. To stop it, press Ctrl+C.

**Break it:** Change `"index.html"` in `app.py` to `"home.html"` and reload the page. The error is long. Which line names the real problem?

**Explain it:** Label your drawing of a request and response from today's video with these parts: the browser, `@app.route`, `index()`, `render_template` and `index.html`.

---

## Step 5: The list page

Now connect your data to your page. In `app.py`, add this line below the Flask import:

```python
from sites import load_sites
```

Add this line below `app = Flask(__name__)`:

```python
sites = load_sites()
```

Then change `index()` so it sorts the sites and hands them to the template:

```python
@app.route("/")
def index():
    site_list = sorted(sites.values(), key=len, reverse=True)
    return render_template("index.html", site_list=site_list)
```

`sites.values()` gives you each site's list of violations, without the IDs. `key=len` sorts by how long each list is, and `reverse=True` puts the longest first.

In `index.html`, add this below your headline:

```html
<table>
  <thead>
    <tr>
      <th>Site</th>
    </tr>
  </thead>
  <tbody>
    {% for violations in site_list %}
    <tr>
      <td>{{ violations[0].ai_name }}</td>
    </tr>
    {% endfor %}
  </tbody>
</table>
```

The parts in curly braces are **Jinja**, a small language for putting data into HTML. `{% %}` does something, such as a loop. `{{ }}` prints something. In Jinja, `row.ai_name` works like `row["ai_name"]` in Python.

**Run it.** Then **add two columns yourself:** the county, and the number of violations. To count a list in Jinja, use `{{ some_list|length }}`.

**Break it:** Change `ai_name` to `ai_nam` and reload. What does the page show? What error do you get?

**Explain it:** In step 1, a misspelled label stopped the program. Here it didn't. Which is worse for a news app, and why?

---

## Step 6: The detail pages

You won't write 668 pages. You'll write one function and one template that work for every site.

### The route

A web address can have a blank in it. `@app.route("/site/<site_id>/")` matches `/site/13670/`, and hands `"13670"` to the function below it.

In `app.py`, below `index()`, write a new route and function:

```python
@app.route("/site/<site_id>/")
def detail(site_id):
    # Look up this site's violations in the sites dictionary.
    # Send them to a template called detail.html. Name them violations.
```

You've done both of those things before. Keep the name `detail`, because the links will use it.

### The template

Create `templates/detail.html`. Start from the structure of `index.html`. It should show:

1. The site's name, as the headline
2. Its address, from `addressinfo` and `city_state_zip`
3. How many violations it has
4. A table with one heading row, then one row for **each** violation, showing its date, `violation` and `violation_status`

For a shorter date, `{{ violation.violation_date[:10] }}` prints only the first 10 characters.

Try it at `/site/13670/`.

### The links

Back in `index.html`, make each site's name a link:

```html
<td><a href="{{ url_for('detail', site_id=violations[0].ai_id) }}">{{ violations[0].ai_name }}</a></td>
```

`url_for` builds the address for the function called `detail`, so you don't have to type it. Then add a link from the detail page back to the home page, using `url_for('index')`.

### The page that isn't there

**Break it:** Visit `/site/99999999/`. What error do you get, and where have you seen it before?

A reader who follows a bad link should see a "not found" page, which has the code **404**. Add `abort` to your Flask import, then put this at the top of `detail()`:

```python
    if site_id not in sites:
        abort(404)
```

**Break it again:** In `detail()`, send the template only the first violation, by adding `[:1]` after the part that looks up the site. Open `/site/13670/`. It looks like a perfectly good page. What would a reader wrongly believe about this landfill?

**Explain it:** Trace one click, from the home page to a detail page. Name each file and function it passes through.

Run `uv run check.py`. You should see OK for steps 1 to 6.

---

## Step 7: A sortable table

*Finish this one after class if you need to.*

Sorting happens in the reader's browser, so it takes JavaScript, not Python. We wrote that part for you in [static/sortable.js](static/sortable.js).

In `index.html`:

1. Change `<table>` to `<table class="sortable">`.
2. Add this just above `</body>`:

```html
<script src="{{ url_for('static', filename='sortable.js') }}"></script>
```

**Run it.** Click the heading on your column of violation counts, twice, so the biggest is on top.

It's already broken. Which numbers come first? Read the comment at the top of `sortable.js`, work out why, and fix it by changing one heading.

**Explain it:** Why does a computer think 9 is bigger than 59? Would the dates in `2026-12-24` form have this problem?

---

## Write our class rules

You've seen Claude do everything and you've seen it only explain. As a class, decide how it should work with you from here:

- When should it ask a question before it writes code?
- How much should it change at once?
- What should it tell you after each change?
- Which decisions should it never make for you?

Use an example from your own work. Which of today's silent mistakes, the ones with no error message, would you want Claude to warn you about?

Copy what we agree on into "Our class rules" in [CLAUDE.md](CLAUDE.md).

## In your journal, laptops closed

- Draw how one row of the CSV reaches a reader's screen.
- Write the counting loop from step 2 from memory. Then check it.
- Compare your app with the one Claude made in week 1. What can you explain about yours that you can't explain about that one?

## Finish your README

Replace the last section of [README.md](README.md) with your answers: what was hard, what still doesn't work and what you'd try next.
