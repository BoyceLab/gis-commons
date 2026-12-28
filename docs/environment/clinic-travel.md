# How far is the clinic?

A clinic across the river can be closer in miles and harder to reach. To study access to care, start with a destination that provides the service someone needs. Then ask how long the trip would take, which clinic the person used and whether travel ever prevented a visit.

[Try the synthetic travel lab](../training/clinic-access.md){ .gc-action } [Methods worksheet (CSV)](clinic-travel-worksheet.csv){ .md-button download="clinic-travel-worksheet.csv" }

## What the ALS maps show

[GeoALS and ALS TDI’s draft ARC maps](https://alstdi.github.io/ALS-RWE/risk-factors-vs-population/) show estimated **30-, 60- and 90-minute drive times to ALS clinics** for the ALS Research Collaborative (ARC). The June 23, 2025 figure describes participants in the mapped cohort. The destinations are ALS clinics.

[Patterns of Care in the U.S.](../maps/storymaps.md#patterns-of-care-in-the-us) compares 90-minute service areas for **ALS clinics, VA ALS clinics and clinics participating in the HEALEY ALS Platform Trial**. The story also examines households without a vehicle. Being inside a service area tells us little about eligibility, an available ride or an open appointment.

[Esri’s account of the GeoALS maps](https://www.esri.com/en-us/industries/blog/articles/using-gis-to-elevate-clinic-quality-and-improve-care-for-als-mnd-patients) looks at gaps in coverage. A [National ALS Registry analysis](https://pubmed.ncbi.nlm.nih.gov/29262737/) used city of residence to study proximity to multidisciplinary clinics. Check the population, origin, destination and distance measure before comparing results.

??? example "Does exactly 90 minutes count?"
    The ARC draft caption includes trips of exactly 90 minutes in its longest category. The legend uses more than 90 minutes. Confirm the rule before quoting a percentage. The GIS Commons exercise counts exactly 90 minutes as within 90 minutes. [Try the cutoff with synthetic data](../training/clinic-access.md#check-the-denominator).

## Choose the measure

| Question | What to record |
| --- | --- |
| How close is the nearest site on a map? | Straight-line distance over the earth’s surface, using a geodesic calculation. Record whether you used a residence, town center or other representative point. |
| How long would it take to reach a suitable clinic? | Modeled one-way minutes to the fastest eligible site and road miles **along that same route**. The shortest road route may be slower. |
| How far did someone have to go for a particular visit? | Model the route to the clinic attended, using the visit date and starting location. Label this as an estimate even when a visit is confirmed. |
| What did the person experience? | Ask for door-to-door time, transportation, wait for a ride, cost, help from others and delayed or missed visits. Record return travel separately if relevant. |

## Calculate a one-way drive time {#calculate}

This is an independent GIS Commons method. The original projects may have used different settings.

1. **Set the date and origin.** Choose one observation per person and date or one per area. Use the residence in effect on that date. If only a tract is available, document how you chose its representative point. Check how much the estimate changes with another point.
2. **Define the destination list.** Start from a [clinic directory](../maps/tools.md#als-clinic-advisor). Verify the service, operating dates, referral requirements, accessibility and whether the site was accepting patients. Include eligible sites across state lines. Save the list version and verification date.
3. **Route from origin to clinic.** Use a road network in a [permitted environment](../governance/privacy.md). Keep private locations and route logs out of public mapping services. Use the facility entrance, choose a travel mode, and record the network date, time zone, departure time, traffic, tolls, ferries and seasonal restrictions.
4. **Build a table of routes.** Each row pairs an origin with a clinic. Request travel time and route length for every eligible pair. Avoid a 90-minute search cutoff. Otherwise a longer journey and a failed route may both disappear. Check every expected pair and investigate unmatched locations.
5. **Select the fastest eligible route.** Compare seconds before rounding. Take miles from the winning route. Divide seconds by 60 for minutes and meters by 1,609.344 for miles. For a tie, this example takes the shorter route, then the first clinic ID in alphabetical order.
6. **Describe the distribution.** Give the number of usable origins, median and spread, plus counts in each band. Report missing origins, incomplete routing, unreachable destinations and no eligible clinic separately. A failed route is never a zero-minute visit.

??? example "ArcGIS Pro walkthrough"
    Follow [Esri’s hospital travel-time tutorial](https://doc.esri.com/en/arcgis-pro/latest/help/analysis/networks/od-cost-matrix-tutorial.html). In Network Analyst create an **OD Cost Matrix**. Load the starting points as Origins and the clinics as Destinations. Choose **Driving Time**. In the [analysis settings](https://doc.esri.com/en/arcgis-pro/latest/tool-reference/network-analyst/make-od-cost-matrix-analysis-layer.html), leave the cutoff and destination count unset and accumulate a distance attribute supported by the network. Confirm the workspace and routing source before solving. Hosted routing can use credits.

    Export the Lines table. Retain source IDs, check location status, and verify units. The tutorial’s `Total_TravelTime` is in minutes. Multiply by 60 for the lab script. Use the accumulated distance field, converting miles to meters if needed. The straight lines drawn between features can still represent road travel times. Measuring those lines would give a different result.

??? example "Open source option with OSRM"
    Use a [local OSRM installation](https://github.com/Project-OSRM/osrm-backend#quick-start) with a dated road extract and documented driving profile. The [Table service](https://project-osrm.org/docs/v26.6.1/http#table-service) accepts coordinates in longitude, latitude order. Set sources to origins and destinations to clinic entrances. Request `annotations=duration,distance` and leave `fallback_speed` unset.

    Pair each returned duration in seconds with the distance in meters at the same row and column. Check snapped points. Investigate null routes and request failures before assigning a status. Record whether your profile includes traffic. Follow the [OpenStreetMap attribution and license terms](https://www.openstreetmap.org/copyright) if you use those roads.

## Put travel in context {#barriers}

Driving time describes one part of access. A 25-minute route may still be impractical for a person without an accessible vehicle, reliable assistance or enough time away from work. Use the [travel questions C1–C4](../resources/questions.md#travel-to-care) to capture visits, reported minutes and barriers. Keep remote appointments separate. Include people who needed care and could not get there in the analysis of missed care.

Pair the origin with [social determinants of health measures](../resources/indices.md), such as the Social Vulnerability Index (SVI) for a tract or the Area Deprivation Index (ADI) for a block group. Use the relevant release and geographic boundaries. A neighborhood rank cannot tell you whether one household owns a car. Check a barrier directly before attributing it to a person.

Run a separate analysis for each service. For trial access, verify which sites were recruiting for the relevant protocol on that date. You could extend this method to wheelchair seating services by checking which sites provide the assessment and equipment needed.

## Document and share the result {#share}

Use these two editable templates together. They are GIS Commons examples for planning a project.

- [Methods worksheet (CSV)](clinic-travel-worksheet.csv){ download="clinic-travel-worksheet.csv" } records one scenario per copy. Save the destination list, network settings, eligibility rules and exact cutoffs.
- [Field dictionary (CSV)](clinic-travel-fields.csv){ download="clinic-travel-fields.csv" } links route estimates to [questions C1–C4](../resources/questions.md#travel-to-care) and area measures. Keep one row per origin and scenario for modeled access. Store reported experiences separately and allow multiple area measures for the same observation. Compare times only for the same origin, clinic and period.

Share the method, source versions, code, synthetic test data and reviewed aggregate results. Keep individual routes, dates, exact locations and small groups protected. Follow each provider’s data use terms.

**Synthetic reporting example.** Of eight fictional origins, five had a usable travel time. Four of those five were within 90 minutes of an eligible clinic. One route comparison was incomplete, one origin had no reachable clinic and one had no eligible clinic. The denominator for travel time was five. Report the three unresolved or unserved origins alongside it.

[Reproduce the eight-origin example](../training/clinic-access.md#matrix) · [Compare neighborhood indices](../resources/indices.md) · [Browse care access resources](../resources/index.md?topic=Care%20access)
