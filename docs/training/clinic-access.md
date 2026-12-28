# Which clinic is quickest to reach?

**Synthetic training data.** A person needs a first appointment. The local satellite clinic is only ten minutes away, but it usually sees returning patients. Change a road or referral rule to see how the fastest eligible trip changes.

<div class="gc-lab access-lab" data-access-lab hidden>
  <div class="access-map">
    <svg viewBox="0 0 600 260" role="img" aria-labelledby="travel-title travel-desc">
      <title id="travel-title">Fictional one-way routes from a home to three clinics</title>
      <desc id="travel-desc">West and the satellite are on the same side of the river as the home. Reaching East requires the bridge or the southern bypass. The table below gives every route and eligibility decision.</desc>
      <defs>
        <pattern id="blocks" width="58" height="42" patternUnits="userSpaceOnUse" patternTransform="rotate(-16)">
          <rect width="58" height="42" fill="#f7f4e8"/>
          <path d="M0 42V0H58" fill="none" stroke="#fff" stroke-width="6"/>
          <path d="M6 7h11v7H6zM41 29h9v6h-9z" fill="#e8e3d2"/>
        </pattern>
        <g id="clinic-pin">
          <circle r="16" fill="#15584d" stroke="white" stroke-width="3"/>
          <path d="M-8 0H8M0 -8V8" stroke="white" stroke-width="5"/>
        </g>
      </defs>
      <rect width="600" height="260" fill="url(#blocks)"/>
      <path fill="#d7e7cf" d="M0 179Q49 142 94 179T95 260H0ZM212 0H331Q313 58 251 55T212 0M436 260Q476 176 523 200T600 186V260Z"/>
      <path d="M385 -15C466 73 323 114 376 188Q413 240 373 275" fill="none" stroke="#c4dfcb" stroke-width="64"/>
      <path d="M385 -15C466 73 323 114 376 188Q413 240 373 275" fill="none" stroke="#86c8df" stroke-width="40"/>
      <path d="M385 -15C466 73 323 114 376 188Q413 240 373 275" fill="none" stroke="#c3e4f1" stroke-width="2"/>
      <g fill="none" stroke-linecap="round" stroke-linejoin="round">
        <path d="M-5 126L117 82L176 20L230 -6M130 86L109 203L143 266M253 44L267 137L274 265M445 0L479 112L610 192M595 25L515 112L545 188" stroke="#fff" stroke-width="8"/>
        <g stroke="#c3bfae" stroke-width="14">
          <path id="road-west" d="M267 137L188 124L154 92L65 77"/>
          <path id="road-bridge" d="M267 137H430L515 112"/>
          <path id="road-bypass" d="M267 137L313 182L329 219H466L493 190L515 112"/>
          <path id="road-local" d="M267 137L220 151L184 199"/>
        </g>
        <g stroke="white" stroke-width="10"><use href="#road-west"/><use href="#road-bridge"/><use href="#road-bypass"/><use href="#road-local"/></g>
        <g stroke="#bf4e20" stroke-width="8">
          <use data-path="west" href="#road-west"/><use data-path="bridge" href="#road-bridge"/>
          <use data-path="bypass" href="#road-bypass"/><use data-path="local" href="#road-local"/>
        </g>
        <path data-closure d="M357 125L379 149M379 125L357 149" stroke="#952631" stroke-width="7"/>
      </g>
      <use href="#clinic-pin" x="65" y="77"/><use href="#clinic-pin" x="515" y="112"/><use href="#clinic-pin" x="184" y="199"/>
      <circle cx="267" cy="137" r="19" stroke="white" stroke-width="3" fill="#713880"/>
      <path d="M256 136L267 126L278 136H275V146H269V139H265V146H259V136Z" fill="white"/>
      <g text-anchor="middle" font-size="21" font-weight="680" fill="#143f38" stroke="#fffef6" stroke-width="5" paint-order="stroke">
        <text x="65" y="46">West</text><text x="266" y="104">Home</text><text x="515" y="80">East</text>
        <text x="184" y="239">Satellite</text><text x="367" y="174" font-size="20">Bridge</text><text x="400" y="248" font-size="20">Bypass</text>
      </g>
    </svg>
    <small>Synthetic diagram · Not to scale · Orange shows the fastest eligible route</small>
  </div>
  <fieldset>
    <legend>Change the scenario</legend>
    <label><input type="checkbox" name="closed">Close the river bridge</label>
    <label><input type="checkbox" name="referral">West stops taking new referrals</label>
    <label><input type="checkbox" name="satellite">Satellite opens to new referrals</label>
    <button type="button" data-reset>Reset</button>
  </fieldset>
  <div role="status" aria-atomic="true">
    <div class="gc-lab-numbers">
      <div>Fastest clinic<strong data-answer="clinic"></strong><small>Eligible for a first visit</small></div>
      <div>One-way drive<strong data-answer="time"></strong><small>Modeled time</small></div>
      <div>Road distance<strong data-answer="distance"></strong><small>Along the same route</small></div>
    </div>
    <p data-answer="why"></p>
  </div>
  <table class="gc-lab-matches">
    <caption>All three destinations for synthetic origin S01</caption>
    <thead><tr><th scope="col">Clinic</th><th scope="col">Eligible</th><th scope="col">Minutes</th><th scope="col">Miles</th></tr></thead>
    <tbody></tbody>
  </table>
  <button type="button" data-export>Download this synthetic scenario (CSV)</button>
</div>

## Check your result

- **Start with the bridge open.** East is ten miles and 30 minutes away. West is about nine miles but takes 40 minutes. Choose the route with the shortest time, then read its distance.
- **Close the bridge.** The bypass to East takes 90 minutes. West now offers the fastest eligible trip. If West also stops accepting referrals, East is exactly at the 90-minute cutoff.
- **Open the satellite to new referrals.** The fastest eligible time drops to ten minutes even though no road changed.

These are fixed synthetic route estimates. This page does not accept addresses or call a routing service. Use the [clinic travel guide](../environment/clinic-travel.md#calculate) to calculate routes with a road network.

## Reproduce the calculation locally {#matrix}

[Download the Python script](clinic-routes.py){ .gc-action download="clinic-routes.py" } [Synthetic route matrix (CSV)](synthetic-routes.csv){ .md-button download="synthetic-routes.csv" }

Save both files in one folder. Run this command there with Python 3. The script uses only the standard library. It summarizes route estimates you already have. It cannot calculate a route from addresses.

```sh
python clinic-routes.py synthetic-routes.csv output.csv
```

Use a new output filename for each run. To check the diagram, substitute the file from **Download this synthetic scenario** for the input. The full practice file includes the starting scenario as S01 plus seven cases that test ties, time boundaries and missing routes.

| Field | What goes in the file |
| --- | --- |
| `origin_id`, `clinic_id` | Use coded IDs. Include every pair exactly once, even for ineligible clinics. Check both ID lists against the source rosters. An entirely absent clinic or origin cannot be detected from this file. |
| `eligible` | Use 1 for a site that can provide the service to this origin on the study date, or 0 if it cannot. Record how you verified this. |
| `route_status` | Use `ok` for a route, `unreachable` for a confirmed lack of a path, `failed` for a routing error or `unknown` for unresolved status. |
| `route_seconds`, `route_meters` | For an `ok` route, give both values for the same trip. Leave both blank otherwise. |

Keep one service, reference period and routing scenario per file. Within each origin the script selects the shortest eligible time, breaking ties by distance and then clinic ID. **A failed or unknown eligible route makes the comparison incomplete.** Check the result before reporting a time. Keep individual outputs in the approved study environment.

## Check the denominator

In the synthetic file, five of eight origins have a usable time. S05 has an incomplete comparison, S06 has no reachable clinic and S07 has no eligible clinic. S08 has a modeled zero at the same road point. In a real project, check for a shared area centroid or a location error before accepting zero.

| One-way travel time | Synthetic origins | Count |
| --- | --- | --- |
| Up to 30 minutes | S01, S08 | 2 |
| Over 30 through 60 minutes | S02 | 1 |
| Over 60 through 90 minutes | S03 | 1 |
| Over 90 minutes | S04 | 1 |

S04 takes 5,401 seconds. Rounding to whole minutes before classifying it would put it in the wrong group. As a sensitivity check, counting trips of **90 minutes or more** instead of **over 90** changes the result from one to two of the five.

[Document your assumptions](../environment/clinic-travel-worksheet.csv){download="clinic-travel-worksheet.csv"} · [Consider transportation barriers and neighborhood context](../resources/indices.md)
