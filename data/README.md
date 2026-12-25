# About this data

## `solid_waste_2026-12-24.csv`

Violations of Maryland's solid waste rules, from the [Maryland Department of the Environment](https://opendata.maryland.gov/Energy-and-Environment/Maryland-Department-of-the-Environment-Land-Manage/tzjz-wfys/about_data). This copy was downloaded Dec. 24, 2026, and hasn't been changed. The state updates the live version, so its numbers will differ from ours.

It has 1,961 rows. **Each row is one violation, not one site.** There are 668 sites.

| Column | What it holds |
|---|---|
| `ai_id` | The state's ID number for the site |
| `ai_name` | The site's name |
| `addressinfo`, `city_state_zip`, `county` | Where it is |
| `media` | The type of regulation, such as hazardous waste or scrap tires |
| `violation_date` | A date and time attached to the violation |
| `violation` | What the inspector found |
| `violation_status` | Returned to Compliance; Ongoing, Referred to Enforcement; or Pending |
| `resolved_date` | When it was resolved. Blank for 398 rows |
| `upload_id` | A link to a state document. Blank for 601 rows |

### Before you publish anything from it

- **"Open" has more than one answer.** 573 violations have a status other than "Returned to Compliance." Only 398 have no resolved date.
- **The dates don't always make sense.** 664 violations have a resolved date that's earlier than their violation date. We don't know why. Don't calculate how long a violation took to fix.
- **Names aren't unique.** Two sites are called World Recycling Company. Use `ai_id` to tell sites apart.
- **Some rows may be repeats.** 25 rows are exact copies of another row. They could be mistakes, or an inspector could have found the same problem twice.
- **Five rows have no county.**
- **Some text has stray codes in it,** such as `\line`, left over from the state's system.
- **A violation isn't a conviction.** Some sites are small businesses or homes. Say what the record says, and no more.

## `site_locations.csv`

The state's data has no map coordinates. We made this file by sending each site's address to the U.S. Census Bureau's free [geocoder](https://geocoding.geo.census.gov/), which turns addresses into latitude and longitude. It has one row for each of the 668 sites.

| `match` | Sites | What it means |
|---|---|---|
| `exact` | 430 | The Census Bureau found the address as written |
| `approximate` | 133 | It found something close. **Some of these are wrong** |
| `none` | 105 | It found nothing, or couldn't choose. `lat` and `lng` are blank |

Compare `matched_address` with the state's address before you trust a location.
