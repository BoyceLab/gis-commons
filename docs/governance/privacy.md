# Location privacy and governance

A home address identifies a person, and a dot on a map can identify a person as surely as a name. ALS is uncommon enough that a few cases in a small area may be recognizable. The practices below are considerations for planning and reviewing geographic research.

## What counts as identifying

In the United States, the HIPAA Safe Harbor method generally requires removing geographic detail below the state level, including equivalent geocodes. A three-digit ZIP prefix can be retained if the combined population of all ZIP codes with that prefix exceeds 20,000 using current public Census data. For smaller populations, including exactly 20,000, use 000. Individual dates and other identifiers also have restrictions. See [HHS guidance on Safe Harbor and Expert Determination](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html) for the full criteria.

Projects should establish their privacy requirements with their data holders and institutional reviewers, including obligations under data use agreements.

## Practices

- **Decide what the question needs.** Many questions can be answered with a tract or county identifier, without retaining coordinates.
- **Geocode inside the data holder's environment.** Addresses should not be sent to an outside geocoding service unless an agreement covers it. Use local tools where possible. Record the software, reference data and release.
- **Separate identifiers from analysis.** Restrict addresses and coordinates. Evaluate whether an analyst can use a travel-time band instead. Even a tract identifier or a unique combination of linked values can reveal a location.
- **Suppress small cells.** Agree on a suppression threshold with the data holder and privacy reviewers before publishing counts. Check that a suppressed value cannot be recovered by subtraction or comparison with another release.
- **Aggregate or mask points.** Public maps of people show areas, not points. Where points are necessary for a restricted audience, use a documented masking method.
- **Build on invented records.** Maps, dashboards and analysis code are developed and tested with placeholder people before any real record is loaded.
- **Review before release.** A person reviews every map, table and figure in full before it leaves the secure environment.
- **Test the public version.** Review pop-ups, filters, downloadable layers and underlying feature services. Hiding a column on screen may leave the original values available to download.

## Review and agreements

Work with the data holder and institutional reviewers to determine the required approvals, permitted roles and access arrangements before linkage. Specify which geographic fields are needed, where they may be used, who can see them and when they are deleted. Include the source files, temporary geocoding output and any derived data.

## Public data about clinics and legislators

Clinic locations and legislative districts are public information about organizations and officials.

## Sources

- [HHS, Guidance on de-identification under the HIPAA Privacy Rule](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)
- [DeGAUSS](https://degauss.org/)
