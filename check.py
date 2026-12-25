"""Checks your work on Part 1, one step at a time.

Run it with:  uv run check.py

It stops at the first step that isn't finished. It tells you what it
expected, not how to fix it.
"""
import importlib
import re
import subprocess
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).parent
ROWS, SITES = 1961, 668
BUSIEST, BUSIEST_COUNT = "13670", 59


class NotYet(Exception):
    """This step isn't finished."""


def expect(ok, message):
    if not ok:
        raise NotYet(message)


def need_file(name):
    path = HERE / name
    expect(path.exists() and path.read_text(encoding="utf-8").strip(), f"I can't find {name}, or it's empty.")
    return path


def explore_output():
    need_file("explore.py")
    result = subprocess.run([sys.executable, "explore.py"], cwd=HERE, capture_output=True, text=True, encoding="utf-8")
    expect(result.returncode == 0, "explore.py stopped with an error:\n\n" + result.stderr.strip())
    return result.stdout


def client():
    need_file("app.py")
    module = importlib.import_module("app")
    expect(hasattr(module, "app"), "app.py runs, but it has no variable called app.")
    module.app.testing = True  # Show the real error instead of a "500" page.
    return module.app.test_client()


def home():
    response = client().get("/")
    expect(response.status_code == 200, f"The home page answered {response.status_code}. A working page answers 200.")
    return response.get_data(as_text=True)


def step_1():
    expect(re.search(rf"\b{ROWS}\b", explore_output()), f"explore.py should print the number of rows, {ROWS}.")


def step_2():
    lines = explore_output().splitlines()
    for county, count in {"Baltimore City": 362, "Kent": 13}.items():
        expect(
            any(county in line and re.search(rf"\b{count}\b", line) for line in lines),
            f"explore.py should print a line with {county} and its count, {count}.",
        )


def step_3():
    need_file("sites.py")
    module = importlib.import_module("sites")
    expect(hasattr(module, "load_sites"), "sites.py has no function called load_sites.")
    sites = module.load_sites()
    expect(isinstance(sites, dict), f"load_sites() should return a dictionary. It returned: {type(sites).__name__}.")
    expect(len(sites) == SITES, f"load_sites() should return {SITES} sites. It returned {len(sites)}.")
    expect(BUSIEST in sites, f"There should be a site with the ID '{BUSIEST}'. What are you using as the key?")
    found = len(sites[BUSIEST])
    expect(found == BUSIEST_COUNT, f"Site {BUSIEST} should have {BUSIEST_COUNT} violations. Yours has {found}.")
    total = sum(len(rows) for rows in sites.values())
    expect(total == ROWS, f"All the sites together should have {ROWS} violations. Yours have {total}.")


def step_4():
    need_file("templates/index.html")
    expect("<h1" in home(), "The home page works, but it has no headline (h1).")


def step_5():
    page = home()
    rows = page.count("<tr") - 1
    expect(rows == SITES, f"The home page table should have {SITES} rows, plus a heading row. Yours has {max(rows, 0)}.")
    first = page.find("Quarantine Road Municipal Landfill")
    second = page.find("World Recycling Company")
    expect(0 <= first < second, "The site with the most violations should come first.")
    top_row = page.split("<tr")[2]
    expect("Baltimore City" in top_row, "Each row should show the site's county.")
    expect(re.search(rf">\s*{BUSIEST_COUNT}\s*<", top_row), "Each row should show the site's number of violations.")


def step_6():
    need_file("templates/detail.html")
    web = client()
    response = web.get(f"/site/{BUSIEST}/")
    expect(response.status_code == 200, f"/site/{BUSIEST}/ answered {response.status_code}. A working page answers 200.")
    rows = response.get_data(as_text=True).count("<tr") - 1
    expect(rows == BUSIEST_COUNT, f"/site/{BUSIEST}/ should list {BUSIEST_COUNT} violations. Yours lists {max(rows, 0)}.")
    try:
        missing = web.get("/site/99999999/").status_code
    except Exception as error:
        raise NotYet(f"A site that doesn't exist should answer 404. Yours crashed: {type(error).__name__}: {error}")
    expect(missing == 404, f"A site that doesn't exist should answer 404. Yours answered {missing}.")
    links = set(re.findall(r'href="/?site/(\d+)/"', home()))
    expect(len(links) == SITES, f"The home page should link to {SITES} different sites. Yours links to {len(links)}.")


def step_7():
    page = home()
    expect("sortable.js" in page, "The home page doesn't load sortable.js.")
    expect(re.search(r'<table[^>]*class="[^"]*\bsortable\b', page), 'The table needs class="sortable".')
    expect(re.search(r'<th[^>]*data-type="number"', page), "The violations column is still being sorted as text.")


STEPS = [
    (step_1, "Read the file"),
    (step_2, "Count by county"),
    (step_3, "Group rows by site"),
    (step_4, "A page that says something"),
    (step_5, "The list page"),
    (step_6, "The detail pages"),
    (step_7, "A sortable table"),
]


def main():
    sys.path.insert(0, str(HERE))
    for number, (step, name) in enumerate(STEPS, start=1):
        try:
            step()
        except NotYet as message:
            print(f"NOT YET  Step {number}: {name}\n\n{message}")
            return 1
        except Exception:
            print(f"NOT YET  Step {number}: {name}\n\nYour code stopped with an error:\n")
            print(traceback.format_exc())
            return 1
        print(f"OK       Step {number}: {name}")
    print("\nPart 1 is finished.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
