# Standards for location and exposure data {#the-standards-stack}

An address, a reported exposure and a laboratory value describe different things. Keep each source, time period and method visible when moving data between systems.

## Start with OHDSI and OMOP

1. Check the [OMOP Common Data Model](https://ohdsi.github.io/CommonDataModel/) version and which location fields the site actually populates.
2. Compare the [GIS schema extensions](https://ohdsi.github.io/GIS/schema-extensions.html) from the [OHDSI GIS working group](https://ohdsi.github.io/GIS/) with the source information. LOCATION_HISTORY and EXTERNAL_EXPOSURE are extensions. Confirm availability before writing a query.
3. Work through the [OHDSI linkage tutorial](https://ohdsi.github.io/GIS/tutorial-exercise-3.html), then compare it with the [synthetic exercise](../training/linkage.md) and the [EHR linkage guide](../environment/linkage.md).

## Layers of the stack

| Layer | Question it answers | Where it is handled |
|---|---|---|
| Place | Where, and in what geographic unit? | Coordinates, census identifiers, geospatial formats |
| Residential history | Where did this person live, and when? | OMOP location tables with the OHDSI GIS extension |
| Environmental feature | What was at or near that place? | ENVO, and the source data set's own definitions |
| Exposure event | What was the person exposed to, by what route and medium? | ECTO, with clinical terminologies for the recorded fact |
| Measurement | What was measured in the person? | LOINC |
| Disease and phenotype | What condition, with what features? | Mondo, HPO, SNOMED CT |
| Exchange | How do records move between systems? | GA4GH Phenopackets and Beacon |
| Analysis | Where are cohorts built and compared? | OMOP Common Data Model |

## Standards and what each covers

| Standard | Purpose | Handling of environmental exposure | Link |
|---|---|---|---|
| ECTO, the Environmental Conditions, Treatments and Exposures Ontology | The exposure event itself | Classes of the form "exposure to X", composed from other ontologies by design patterns, with some variants qualified by route or medium | [GitHub](https://github.com/EnvironmentOntology/environmental-exposure-ontology) |
| ENVO, the Environment Ontology | Environmental systems, materials, features and processes | Supplies the setting or medium that ECTO builds on; has no person, route or dose of its own | [GitHub](https://github.com/EnvironmentOntology/envo) |
| ChEBI, Chemical Entities of Biological Interest | Identity of chemical entities | Identity only | [ChEBI](https://www.ebi.ac.uk/chebi/) |
| SNOMED CT | Clinical terminology, and the standard target for many OMOP domains | Records that an exposure was noted, at clinical granularity | [SNOMED International](https://www.snomed.org/) |
| ICD-10-CM | Diagnosis and health-status coding in United States records | Exposure and occupational history codes appear in real records but are coarse and inconsistently applied | [CDC](https://www.cdc.gov/nchs/icd/icd-10-cm/index.html) |
| LOINC | Laboratory and clinical observations | Codes for biomonitoring results where a test exists | [LOINC](https://loinc.org/) |
| Mondo Disease Ontology | Disease identity across resources | The outcome layer; ALS is MONDO:0004976 | [Mondo](https://mondo.monarchinitiative.org/) |
| HPO, the Human Phenotype Ontology | Phenotypic features | The phenotype side of any analysis; no exposure semantics by design | [HPO](https://hpo.jax.org/) |
| GA4GH Phenopackets | A portable, schema-validated record of one individual's phenotype, disease, measurements and variants | The version 2 schema has no element for exposure | [GitHub](https://github.com/phenopackets/phenopacket-schema) |
| GA4GH Beacon v2 | Federated discovery across cohorts | Includes an exposure object, without a required vocabulary for its code | [GitHub](https://github.com/ga4gh-beacon/beacon-v2) |
| OMOP Common Data Model | The analytic model where cohorts are built | Core tables hold observations, measurements, conditions and a current location | [GitHub](https://github.com/OHDSI/CommonDataModel) |
| OHDSI GIS working group tools, known as Gaia | Extension tables that attach geospatial data to an OMOP person | Adds a location history table and an external exposure table with start and end dates, value, unit and data source type | [Documentation](https://ohdsi.github.io/GIS/) |
| OHDSI Standardized Vocabularies | The concept layer that makes OMOP analyses comparable | Holds SNOMED CT, ICD-10-CM, LOINC and others | [Releases](https://github.com/OHDSI/Vocabulary-v5.0/releases) |
| LinkML | A modeling language for defining schemas that bind fields to ontologies | A way to specify an exposure record once and generate formats from it | [LinkML](https://linkml.io/) |

## Known gaps

- **Route and time.** Check whether a term includes the actual route, medium and duration. Retain additional fields when it does not.
- **Place and history.** [FHIR R4 Address](https://hl7.org/fhir/R4/datatypes.html#Address) can carry a period, but it may be missing. Confirm that the address represents residence.
- **Modeled estimates.** Keep the area, layer, source version, spatial method, uncertainty and time coverage with the estimate. Agree how sites will exchange these before pooling.
- **Exchange.** [Phenopackets v2](https://phenopacket-schema.readthedocs.io/en/latest/phenopacket.html) has no dedicated exposure field. When using Beacon, agree on vocabulary bindings with other implementers.
- **Vocabulary coverage.** Check the installed vocabulary release and document any local mappings. Unmapped text can be useful for future curation.

Bring missing terms or proposed examples to the [standards communities](communities.md).

For applications to specific exposures, see [Environmental mapping](../environment/overview.md#connect-the-examples-to-standards). Its six examples distinguish a source location, a modeled environmental estimate, a reported exposure and a laboratory measurement, with [references and workbook provenance](../environment/references.md).

## Geospatial data formats and identifiers

| Standard | What it is | Link |
|---|---|---|
| GeoJSON | A text format for vector features, widely used on the web | [RFC 7946](https://datatracker.ietf.org/doc/html/rfc7946) |
| GeoPackage | An open, single-file database format for vector and raster data | [geopackage.org](https://www.geopackage.org/) |
| Cloud Optimized GeoTIFF | A raster format that can be read in part over the web | [cogeo.org](https://cogeo.org/) |
| GeoParquet | A columnar format for large vector data sets | [geoparquet.org](https://geoparquet.org/) |
| OGC API standards | Web interfaces for features, maps and tiles from the Open Geospatial Consortium | [ogcapi.ogc.org](https://ogcapi.ogc.org/) |
| ISO 19115 | Metadata for geographic information | [ISO](https://www.iso.org/standard/53798.html) |
| SpatioTemporal Asset Catalog (STAC) | A common way to describe and search imagery and other spatiotemporal assets | [stacspec.org](https://stacspec.org/) |
| EPSG codes | Identifiers for coordinate reference systems | [epsg.org](https://epsg.org/) |
| Census GEOIDs | Identifiers for states, counties, tracts and block groups | [Census Bureau](https://www.census.gov/programs-surveys/geography/guidance/geo-identifiers.html) |

Confirm the permitted export formats and license with the owner of a hosted layer before sharing it.

## FAIR data in practice

For a geographic data set, the FAIR principles translate into concrete habits: a persistent identifier and a license for each layer, metadata that states the source, date, geographic unit and coordinate reference system, open formats, and identifiers from shared vocabularies in place of free text. These habits also make data easier for analytic software, including language models, to find and use correctly.

## Sources

- [OHDSI GIS working group documentation](https://ohdsi.github.io/GIS/) and [schema extensions](https://ohdsi.github.io/GIS/schema-extensions.html)
- [ECTO repository](https://github.com/EnvironmentOntology/environmental-exposure-ontology)
- [GA4GH Phenopackets schema](https://github.com/phenopackets/phenopacket-schema) and [Beacon v2](https://github.com/ga4gh-beacon/beacon-v2)
- [GO FAIR, FAIR principles](https://www.go-fair.org/fair-principles/)
- Background standards review workbook, 10 November 2026, unpublished. Check current releases for version-specific details.

[Back to top](#the-standards-stack)
