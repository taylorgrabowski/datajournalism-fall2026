##  Who Is Targeted, and How: Six Years of Hate Crimes in Washington, D.C.
Data Journalism Final Project Pitch

By: Taylor Grabowski, Megan Greaves, Preston Lee

##  Proposed nut graf
Between 2020 and 2025, the Metropolitan Police Department (MPD) recorded 834 hate-crime bias classifications in Washington, D.C., and the kind of crime people faced depended heavily on who they were. LGBTQ+ residents were the most frequently targeted group (326 classifications, 39%), and nearly three in four of those were simple assaults or threats, while 58% of all assaults with a dangerous weapon involved an LGBTQ+ classification. Jewish and Israeli targets faced a different pattern, 65% of their 97 classifications were property damage or hate symbols, including 36 of the 42 displays of hate symbols in the city. Hate crimes are widely underreported and classification depends on officer judgment, the official count likely understates the problem.
##  The question
Which groups are targeted by hate crimes in D.C., and does the type of crime they experience differ by group? For example, do LGBTQ+ residents face more physical violence while Jewish residents face more symbols and property damage, and what might explain the difference?
##  Data sources
MPD Bias Crime data, D.C. Open Data. We downloaded the full dataset and filtered it to offenses from 2020 through 2025: [opendata.dc.gov](opendata.dc.gov)

MPD hate crimes page, for definitions and reporting context: [mpdc.dc.gov/hatecrimes](mpdc.dc.gov/hatecrimes)

FBI Crime Data Explorer (UCR) hate crime data, for national comparison: [cde.ucr.cjis.gov](cde.ucr.cjis.gov)
##  Steps used to analyze the data
- Downloaded and filtered the data -- We downloaded the MPD bias crime records as a spreadsheet and kept offenses dated 2020 through 2025.
- Counted classification mentions -- A single incident can carry more than one bias type, so we split multi-bias records and counted each mention. The totals are classification counts, not unique incidents.
- Cross-tabulated group targeted by offense type -- The result was a 17-row table (for example, "LGBTQ+: sexual orientation," "Black," "Jewish," "Israeli") against six offense types: simple assault, threats, property damage or defacing, assault with a dangerous weapon, displaying hate symbols, and other.
- Combined related groups into six categories so patterns were readable and small counts were not over-interpreted:
  - LGBTQ+: sexual orientation and gender identity or expression
  - Jewish or Israeli: Jewish and Israeli
  - Black: Black and African
  - Other race, ethnicity or national origin: White, Asian, Middle Eastern, Palestinian, Eastern European
  - Hispanic or Latino
  - Other bias: political affiliation, Muslim, Christian, multiple biases, unspecified
 Checked the totals. The grouped table adds up to the same 834 classifications as the original 17-row table.
- Calculated shares -- We computed each group's share of all classifications and the share of each group's classifications in each offense type, so groups of different sizes can be compared.
- Visualized the results in two Datawrapper charts -- who is targeted, and how.
##  Findings
- LGBTQ+ residents are the most frequently targeted group -- They account for 326 of 834 classifications (39.1%), 215 sexual orientation and 111 gender identity or expression.
- Race and ethnicity groups are also heavily represented -- Black (147), other race, ethnicity or national origin (128) and Hispanic or Latino (77) classifications together total 352, or 42%. Jewish or Israeli classifications total 97 (11.6%).
- Simple assault and threats dominate overall -- Together they make up 577 of 834 classifications (69%), 341 simple assaults and 236 threats.
- LGBTQ+ classifications skew toward violence -- 41.7% are simple assaults, 31.9% are threats and 13.2% are assaults with a dangerous weapon. LGBTQ+ classifications account for 43 of the 74 weapon assaults (58%).
- Jewish and Israeli targets face symbols and property damage -- Hate symbols (37.1%) and property damage (27.8%) make up 65% of their classifications. The group accounts for 36 of the 42 hate-symbol classifications citywide (86%) and has no recorded assaults with a dangerous weapon.
- Other race, ethnicity and Hispanic or Latino targets mostly face assaults and threats -- Simple assault and threats make up about 85% and 82% of those groups' classifications, with almost no property damage or symbols.
- Black residents face a mix -- 42% simple assault, 30% threats and 16% property damage.
##  Data visualizations

##  Visualization 1: who is targeted
LGBTQ+ Bias Accounts for the Largest Share of Reported Hate Crimes in D.C. Chart by Megan Greaves

[https://datawrapper.dwcdn.net/ZKDUN/2/](https://datawrapper.dwcdn.net/ZKDUN/2/)

This chart ranks the bias classifications in MPD data and answers the first question a reader will have. Who is targeted most often? It runs right after the nut graf, so readers have the overall picture before the story turns to what people experienced. Its note explains that one incident can carry more than one classification.

##  Visualization 2: how they are targeted
Assaults and threats are the most common hate crimes in DC Chart by Taylor Grabowski

[https://datawrapper.dwcdn.net/XTuZE/2/](https://datawrapper.dwcdn.net/XTuZE/2/)

This stacked bar chart shows, for each of the six groups, the share of classifications by offense type. It runs in the middle of the story, beside the section that compares how different communities are targeted. It highlights the contrast between LGBTQ+ residents (mostly assaults and threats) and Jewish or Israeli targets (mostly symbols and property damage), so the graphic carries the argument.

##  Planned third graphic, if given more time
A map of D.C. wards showing incidents per resident, with the highest-rate ward labeled, and a line chart of classifications by group over time.

##  Plans for reporting and structuring the story
1. Structure
2. Open with a human anecdote from a victim or family member, ideally from a recent D.C. case.
3. Nut graf (above).
4. National context: how D.C. compares with FBI and ADL trends.
5. Who is targeted (Visualization 1).
6. How they are targeted (Visualization 2), and what explains the differences.
7. What happens after a report: arrests, charges and prosecutions.
8. Limits of the data, stated openly.

## Questions the data raises, to answer in reporting
1. Why are LGBTQ+ classifications so concentrated in assaults and weapons offenses? We would ask police, advocates and victims whether this reflects where incidents happen, such as nightlife areas, or how they are reported.
2. Why are Jewish and Israeli classifications mostly symbols and property damage? We would ask the ADL and community groups whether this reflects graffiti, stickers and vandalism of buildings and institutions, and whether incidents tied to events abroad drive the Israeli counts.
3. Do some communities report less often, or are some incidents classified differently by officers?

## People to interview
- A representative of MPD's Hate Crimes unit, on how incidents are classified and investigated
- A hate-crimes contact at the D.C. Office of the Attorney General, on prosecutions and outcomes
- Advocacy groups such as Capital Pride Alliance, the Anti-Defamation League and Asian American and Pacific Islander organizations
- Local non-profits that work with victims
- A criminologist who studies hate crimes and underreporting
- At least one victim or family member

## Records to request
- A FOIA request to MPD for incident-level data with arrest and prosecution outcomes, location (ward) and date, so we can map incidents and see how many reports lead to charges.

## Limits we would state openly
1. Hate crimes are heavily underreported, and some communities are less likely to go to the police.
2. Classification depends on officer judgment and can vary between officers.
3. Counts are classification mentions, not unique incidents, so the totals can exceed the number of incidents.
4. Grouping choices affect the results: Black includes African, and Jewish or Israeli combines two labels. Several subgroups are small (19 Israeli, 13 Middle Eastern, 2 Eastern European classifications), so their percentages should not be over-read.
5. Totals here are built from specific bias labels and are not directly comparable to MPD's broader category tallies, such as its count of 258 ethnicity or national-origin cases.
6. Counts are not rates, and without population data, a group's count does not show how likely any one person is to be targeted.

##  Sources and background reading
[The Advocate: D.C. anti-gay hate crime](https://www.advocate.com/news/crime/dc-antigay-hate-crime)

[DC News Now: Police investigating potential hate crime in Logan Circle](https://www.dcnewsnow.com/news/local-news/washington-dc/dc-police-investigating-potential-hate-crime-after-person-assaulted-in-logan-circle/)

[ADL: Audit of Antisemitic Incidents 2025](https://www.adl.org/resources/report/audit-antisemitic-incidents-2025)

[The Washington Post: D.C. police auditor and extremism](https://www.washingtonpost.com/dc-md-va/2025/03/18/dc-police-auditor-extremism-proud-boys/)

[D.C. Policy Center: Crime and public safety insights](https://www.dcpolicycenter.org/publications/crime-public-safety-insights-dc/)

## AI Disclosure 
We used Codex to create a data wrapper chart and Claude to clean the data.

