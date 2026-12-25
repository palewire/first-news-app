// Makes a table sortable by clicking its column headings.
//
// To use it, give your table class="sortable" and load this file.
// Columns are sorted as text unless the heading has data-type="number".

document.querySelectorAll("table.sortable").forEach(function (table) {
  const body = table.tBodies[0];
  const headings = Array.from(table.tHead.rows[0].cells);

  headings.forEach(function (heading, column) {
    // A real button works with a keyboard as well as a mouse.
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = heading.textContent;
    button.style.cssText = "font: inherit; color: inherit; background: none; border: 0; padding: 0; cursor: pointer; text-decoration: underline";
    heading.replaceChildren(button);

    button.addEventListener("click", function () {
      // The second click on a heading reverses the order.
      const direction = heading.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
      headings.forEach(function (h) { h.removeAttribute("aria-sort"); });
      heading.setAttribute("aria-sort", direction);

      const rows = Array.from(body.rows);
      rows.sort(function (rowA, rowB) {
        const a = rowA.cells[column].textContent.trim();
        const b = rowB.cells[column].textContent.trim();
        if (heading.dataset.type === "number") {
          return Number(a) - Number(b);
        }
        // Compares one character at a time, left to right.
        return a < b ? -1 : a > b ? 1 : 0;
      });
      if (direction === "descending") {
        rows.reverse();
      }
      body.append(...rows);
    });
  });
});
