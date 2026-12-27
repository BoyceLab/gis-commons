# What changes when someone moves?

**Synthetic training data.** A fictional ALS registry records Area B at enrollment on January 1, 2025. The participant moved there from Area A on July 1, 2024. How would using just that last address change our estimate of air pollution over the previous two years?

Each area has one modeled annual average for outdoor fine particles (PM₂.₅). Compare the residential history with the last address alone. What happens if we lose the April through June 2024 address or the 2023 map value for Area A?

<div class="gc-lab" data-linkage-lab hidden>
  <fieldset>
    <legend>Introduce gaps in the data</legend>
    <label><input type="checkbox" name="address-gap">Remove the address for April through June 2024</label>
    <label><input type="checkbox" name="layer-gap">Remove the 2023 estimate for Area A</label>
    <button type="button">Reset exercise</button>
  </fieldset>
  <div class="gc-lab-results" role="status" aria-atomic="true">
    <div class="gc-lab-numbers">
      <div>Residential history<strong data-mean></strong><small>µg/m³ on matched days</small></div>
      <div>Coverage<strong data-coverage></strong><small data-count></small></div>
      <div>Last address only<strong data-proxy></strong><small>µg/m³ assuming Area B</small></div>
    </div>
    <p data-takeaway></p>
  </div>
  <div aria-hidden="true" class="gc-lab-timeline">
    <div class="gc-lab-years"><span>2023</span><span>2024</span></div>
    <div data-strip></div>
  </div>
  <table class="gc-lab-matches">
    <caption>Residence and annual air quality matches</caption>
    <thead><tr><th scope="col">Period</th><th scope="col">Area</th><th scope="col">Days</th><th scope="col">PM₂.₅<br>(µg/m³)</th></tr></thead>
    <tbody></tbody>
  </table>
  <p data-calculation></p>
</div>

## Check the calculation

Multiply each annual concentration by the number of days the participant lived there that year. Divide the sum by the days with **both** an address and a pollution estimate. Include February 29, 2024.

- **Complete history** gives (365 × 14 + 182 × 12 + 184 × 7) ÷ 731 = **11.74 µg/m³**.
- **Last address only** gives (365 × 9 + 366 × 7) ÷ 731 = **8.00 µg/m³**. This assigns Area B to 547 days the participant lived in Area A.

With both gaps, the average falls to **8.65 µg/m³**. Area B now accounts for 184 of the 275 matched days. The lower estimate comes entirely from missing information.

An annual average misses seasonal variation. Even with full coverage, this method describes outdoor conditions near a residence. Personal exposure also depends on time spent elsewhere and indoor conditions.

## Try it in a spreadsheet

Download the synthetic [residential history (CSV)](synthetic-residences.csv){download="synthetic-residences.csv"} and [annual air estimates (CSV)](synthetic-air.csv){download="synthetic-air.csv"}. Split each stay at January 1, then match on area and year. The end date is the first day **outside** each stay, so subtract the start date from the end date to count days.

Before applying this method to a registry, decide how much missing time you can accept and how you will report it. [Plan a residential history linkage](../environment/linkage.md).
