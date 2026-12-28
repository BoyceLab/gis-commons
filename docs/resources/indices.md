# Neighborhood indices and access to care

Two people may live a 45-minute drive from the same ALS clinic. One has a ride. The other needs an accessible van that runs twice a week. A route estimate answers one part of the question. Area measures help identify where to ask about barriers.

Keep [estimated clinic travel time](../environment/clinic-travel.md), the trip someone reports and neighborhood measures in separate fields. Start with the U.S. measures below or [compare examples from Canada and England](#other-countries).

[Browse social determinants of health (SDOH) resources](index.md?topic=Social%20determinants%20of%20health){ .gc-action }

[SVI, ADI and SDI](#disadvantage) · [Rurality](#rurality) · [Vehicles and internet](#households) · [Workforce shortages](#workforce)

## Social disadvantage {#disadvantage}

Choose one index that fits the question. A rank describes how an area compares with other areas. It cannot tell you a particular household’s resources.

| Measure | When to use it | How to read the result |
| --- | --- | --- |
| [CDC/ATSDR Social Vulnerability Index (SVI)](https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html) | For broad community vulnerability, including housing and transportation, link the 2022 census tract file. Use the U.S. file for comparisons across states. | The [overall rank](https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/10/SVI2022Documentation.pdf) `RPL_THEMES` runs from 0 to 1. Higher means more vulnerable. Treat `-999` as missing. |
| [University of Wisconsin Area Deprivation Index (ADI)](https://www.neighborhoodatlas.medicine.wisc.edu/faq) | For income, education, employment and housing conditions, link the [2024 release, v4.0.1](https://www.neighborhoodatlas.medicine.wisc.edu/changelog) by census **block group**. A five-digit ZIP code or a whole tract is too broad. | Higher means greater disadvantage. Keep national percentiles (1–100) separate from state deciles (1–10). Preserve reasons for suppressed ranks. Downloads require registration. Check [reuse terms](https://www.neighborhoodatlas.medicine.wisc.edu/terms-of-use). |
| [Robert Graham Center Social Deprivation Index (SDI)](https://www.graham-center.org/evidence-based-research/featured-work/social-deprivation-index) | For social conditions including households without a car, choose the 2022 file for the unit you have. Separate files cover tracts, counties, ZIP Code Tabulation Areas and primary care service areas. | Use the SDI percentile score for comparisons. Higher means greater deprivation. The raw SDI has a different scale. Compare like geographies. |

The 2022 SVI and SDI draw on the 2018–2022 American Community Survey (ACS). Both include vehicle access. Check for overlapping measures before combining an index with a separate transportation variable.

## Rurality and remoteness {#rurality}

- **How closely is the area connected to a town or city?** The [USDA 2020 Rural-Urban Commuting Area (RUCA) codes](https://www.ers.usda.gov/data-products/rural-urban-commuting-area-codes) classify tracts by urbanization and work travel. Keep the primary and secondary codes as categories. If you group them into rural and urban, publish the grouping rule.
- **How far is the area from a population center?** The [USDA 2020 Frontier and Remote Area (FAR) codes](https://ers.usda.gov/data-products/frontier-and-remote-area-codes) use driving time to urban areas. [Level 1](https://www.ers.usda.gov/data-products/frontier-and-remote-area-codes/descriptions-and-maps) uses a 60-minute threshold to an urban area of at least 50,000 people. The four flags are nested. Choose a level in advance and avoid adding the flags together.

Use the tract file when you have tract identifiers. Label any use of the separate ZIP code product. Neither classification tells you the time to a specific ALS clinic.

## Vehicle and internet access {#households}

For a specific barrier, calculate a household percentage using the **2020–2024 ACS five-year estimates** for the same tract. Multiply each ratio by 100.

| Question | Numerator divided by all households |
| --- | --- |
| [How many households lack a vehicle?](https://api.census.gov/data/2024/acs/acs5/groups/B08201.html) | `B08201_002E` ÷ `B08201_001E` |
| [How many households lack internet access?](https://api.census.gov/data/2024/acs/acs5/groups/B28002.html) | `B28002_013E` ÷ `B28002_001E` |

Keep estimates and margins of error together. Leave the percentage missing if either estimate is unavailable or the denominator is zero. Ask separately about accessible transportation and whether a video visit is feasible.

## Local workforce shortages {#workforce}

[HRSA Health Professional Shortage Areas (HPSAs)](https://data.hrsa.gov/topics/health-workforce/shortage-areas) cover primary care, dental care and mental health. Record the discipline, status and date of the file. For a residence, use the geographic designation boundaries applicable at the visit date. [Population and facility designations](https://bhw.hrsa.gov/workforce-shortage-areas/shortage-designation) apply to particular groups or sites. Check neurology services and appointment availability directly with the clinic.

## More countries {#other-countries}

- **Canada.** The [Canadian Index of Multiple Deprivation (CIMD)](https://www150.statcan.gc.ca/n1/pub/45-20-0001/452000012023002-eng.htm) provides separate scores and quintiles by dimension for dissemination areas. Record the dimension and whether you selected national, regional or provincial results.
- **England.** The [Index of Multiple Deprivation (IMD)](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025) ranks lower-layer super output areas. Rank 1 indicates the most deprived area. Pay attention to the direction of the scale when comparing methods.

For a multi-country study, report local measures and definitions separately. A percentile from one country cannot be substituted for another country’s score.

## Link a U.S. residence to the right year

1. Use the residence at the time of the visit or attempted visit. Follow [location privacy guidance](../governance/privacy.md) when assigning a geographic identifier.
2. Match the boundaries to the data set’s release. Keep [Census identifiers](https://www.census.gov/programs-surveys/geography/guidance/geo-identifiers.html) as text with leading zeros, using 11 digits for a tract and 12 for a block group.
3. Check for duplicate matches, missing areas and boundary changes. Record the release, survey years and comparison population alongside each value in your [field dictionary](../environment/clinic-travel.md#share). A change in rank can reflect changes elsewhere.

!!! example "Synthetic example · A clinic visit in 2024"
    A fictional tract has 120 households without a vehicle out of 800 households, or **15%**. A route planner estimates **45 minutes** each way. One person reports **80 minutes** each way by accessible van. The extra **35 minutes** is a reason to ask about pickup windows or transfers. The tract percentage alone cannot explain the delay.
