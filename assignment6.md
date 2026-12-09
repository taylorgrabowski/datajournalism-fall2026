## Assignment 6: Automating charts with Codex and Datawrapper

Taylor Grabowski

## Published charts
[Housing](https://www.datawrapper.de/_/5sHoa/)

[Education](https://www.datawrapper.de/_/zw2Lv/)

[Business](https://www.datawrapper.de/_/s0c0z/)

Each chart shows the number of D.C. Council bills in that category at each legislative status: New, Under Council Review, Enacted, Under Congressional Review, Official Law. Withdrawn bills are excluded, and statuses with zero bills are still shown.

## Independent count checks

I checked one status in each category by opening the original CSV in Excel, turning on Data > Filter, and filtering the category column to TRUE and the Status column to a single status. I read the number of records found at the bottom left of Excel and compared it to the matching bar on the published chart. I did not save any changes to the CSV.

### Housing
- Category and status checked: Housing, Under Council Review
- How I checked: I filtered the Housing column to TRUE and the Status column to Under Council Review only, then read the records-found count at the bottom of Excel.
- My count in Excel: 68
- Chart's count: 68

### Education
- Category and status checked: Education, Official Law
- How I checked: I cleared the filters, filtered the Education column to TRUE and the Status column to Official Law only, then read the records-found count at the bottom of Excel.
- My count in Excel: 17
- Chart's count: 17

### Business
- Category and status checked: Business, Under Council Review
- How I checked: I cleared the filters, filtered the Business column to TRUE and the Status column to Under Council Review only, then read the records-found count at the bottom of Excel.
- My count in Excel: 90
- Chart's count: 90

## [Flow Chart](https://docs.google.com/document/d/1zm69LC_u7bFkuvSpCNt7z1IXjoM2jfSorM7x_PsIJuA/edit?usp=sharing)

## What I did
1. Created a Datawrapper account and an API access token with all permissions.
2. Put bill_categories_sample.csv in a project folder and explored it in Excel (columns, statuses, true/false category columns).
3. Wrote a headline, description, note, byline and source for the charts.
4. Sketched a first-draft flowchart of how the tool should work.
5. Prompted Codex to build assignment6.py using the First Automated Chart guide and the Datawrapper developer docs. The script runs with uv run assignment6.py, reads the CSV from its own folder and asks for the API key at a terminal prompt.
6. Ran the script in Terminal and checked the first three charts in Datawrapper.
7. Prompted Codex to apply my chart text and design through the API, and to publish the charts.
8. Reran the script and checked the public links in a private browser window.
9. Checked one count per category in Excel against the CSV.

## AI use

I used Codex to help build and troubleshoot assignment6.py and to apply my chart design decisions through the Datawrapper API. I also used Codex to write and edit portions of this assignment.

