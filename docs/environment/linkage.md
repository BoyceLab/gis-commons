# Linking residential histories to health records

A registry participant reports moving after symptoms began. The electronic health record (EHR) lists the new address at diagnosis. Which place belongs in a study of the years **before** symptoms?

Use the history that covers the period in question. Keep the date the address was recorded separate from the dates the person lived there. A move to be closer to care can otherwise look like a long-standing environmental exposure.

[Try a synthetic example](../training/linkage.md){ .gc-action }

## Define the clinical timeline

Choose an event such as symptom onset, diagnosis or enrollment and document its source and precision. For a progression study, align each window with the relevant follow-up visit or functional assessment. For disease occurrence, select a comparable reference date for people without the disease. Review [study designs](overview.md#define-the-question-before-making-the-map) before selecting a model.

| Source | What it can contribute | Common error to check |
|---|---|---|
| Registry questionnaire | A sequence of stays, approximate dates and reasons for moving | Short, seasonal or overlapping stays may be missing. Record who answered. |
| Patient-mediated EHR | Addresses with use, type or period when supplied | A billing address, an administrative update or an old value might never have been a residence. |
| Clinical visits | Diagnoses, visit locations and measurements | A care site identifies where care was recorded. Keep it distinct from the participant's home. |
| Interview or narrative | A prior home, workplace, water source or task absent from structured fields | Check who the passage refers to and when. Review automated extractions against the original in the approved environment. |

In [FHIR R4 Patient](https://hl7.org/fhir/R4/patient-definitions.html#Patient.address), inspect every address and its [use, type and period](https://hl7.org/fhir/R4/datatypes.html#Address). Preserve the source system, record date and any missing dates. Seek clarification when the questionnaire and EHR disagree. Keep unresolved alternatives for sensitivity analyses.

## Build a record for each stay

Use a study identifier and a separate interval identifier. Keep the identifying location key in the [approved linkage environment](../governance/privacy.md). This example uses fictional areas and dates.

| Synthetic stay | Start, included | End, excluded | Source | Decision |
|---|---|---|---|---|
| A | 2023-01-01 | 2024-07-01 | Registry | Split at the change of calendar year for an annual layer. |
| B | 2024-07-01 | 2025-01-01 | Registry | Count July 1 once. Stop at the end of the study window. |
| B | Unknown | Unknown | EHR at enrollment | Confirms a matching entry at enrollment. Adds no earlier days. |

For year-only answers, store the year and precision. If the analysis assigns a specific date, flag the assumption and test plausible earlier and later dates. Keep home and work intervals separate. Record the share of time spent at each home if they overlap.

## Match the geography and the year

1. **Check the location.** Record match quality and geography. A postal code or town center may support a regional comparison but cannot locate a particular well.
2. **Identify a compatible layer.** Check boundary vintage, year, units and coverage. For example, [EPA downscaler products](https://www.epa.gov/hesc/rsig-related-downloadable-data-files) include estimates at 2010 census tract centroids. Use the geography specified for the file you select. [Census relationship files](https://www.census.gov/geographies/reference-files/time-series/geo/relationship-files.2020.html) describe boundary changes.
3. **Intersect the dates.** Keep only days shared by the residence, study window and layer. Prevent duplicate days. Keep separate counts for missing address, failed geographic match and missing layer value.
4. **Report coverage with the result.** Multiply each assigned concentration by matched days, sum and divide by matched days. Report the fraction of eligible days represented. Leave the result missing when no days match.

An area-level air estimate describes outdoor conditions. It cannot show how much someone inhaled. For a neighborhood measure such as the [Social Vulnerability Index](https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html), record release year and ranking population. Interpret it as an area characteristic. Avoid treating a change in percentile across releases as a direct change in a household. [Compare SVI, ADI and other area measures](../resources/indices.md) and [estimate one-way travel to care](clinic-travel.md).

## Make the analysis reproducible

For each contributing site and calendar period, count eligible people, those with usable histories, those successfully located and those with a matched layer. Compare coverage by rurality and by source. Repeat the analysis with different coverage thresholds and with the enrollment address alone. Explain any change in the people included as well as the change in the estimate.

| Keep in the study dictionary | How it can travel between systems |
|---|---|
| Study ID, place type, interval and precision | Where implemented, the [OHDSI GIS extensions](https://ohdsi.github.io/GIS/schema-extensions.html) add LOCATION_HISTORY and EXTERNAL_EXPOSURE to OMOP. Confirm local versions and document fields kept separately. |
| Layer name, release, geography, method, unit and missing days | Store the derived estimate with its provenance. Use [OHDSI’s linkage exercise](https://ohdsi.github.io/GIS/tutorial-exercise-3.html) to compare implementations. |
| Reported contact, substance, route and evidence | Use [ECTO](https://obofoundry.org/ontology/ecto.html) where the meaning fits. Preserve the original response and distinguish reported contact from proximity. |
| Phenotypes, disease and repeated clinical measurements | [GA4GH Phenopackets v2](https://phenopacket-schema.readthedocs.io/en/latest/phenopacket.html) has no dedicated residential history field. Document how to link a separate study table while limiting what is shared. |

See the [draft question bank](../resources/questions.md), [environmental data guide](data-sources.md) and [standards overview](../standards/overview.md) for the next design decisions.
