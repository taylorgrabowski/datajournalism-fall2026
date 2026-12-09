## Assignment 6: Automating charts with Codex and Datawrapper

Taylor Grabowski

## Published charts
[Housing](https://www.datawrapper.de/_/5sHoa/)

[Education](https://www.datawrapper.de/_/zw2Lv/)

[Business](https://www.datawrapper.de/_/s0c0z/)

Each chart shows the number of D.C. Council bills in that category at each legislative status: New, Under Council Review, Enacted, Under Congressional Review, Official Law. Withdrawn bills are excluded, and statuses with zero bills are still shown.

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

