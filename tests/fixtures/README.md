# Fixtures

Real responses from the Carbon Intensity API (NESO, CC BY 4.0). Files are unedited.
Fetch times were not recorded. The "Data period" column shows what each file contains.

| File | Endpoint | Data period |
|---|---|---|
| national_current.json | /intensity | 2026-11-24 15:30Z to 16:00Z |
| national_date.json | /intensity/date/2026-11-15 | 2026-11-15, 48 periods |
| national_fw24h.json | /intensity/2024-06-06/fw24h | 2024-06-05T23:30Z to 2024-06-07T00:00Z |
| national_pt24h.json | /intensity/2026-11-24/pt24h | 2026-11-22T23:30Z to 2026-11-24T00:00Z |
| empty_future_date.json | /intensity/date/2027-04-05 | none (empty data) |
| error_bad_date.json | /intensity/date/2027-13-05 | none (400 error) |
| regional_all_current.json | /regional | 2026-11-15 22:30Z to 23:00Z |
| regional_region4_current.json | /regional/regionid/4 | 2026-11-15 23:00Z to 23:30Z |
| regional_region17_current.json | /regional/regionid/17 | 2026-11-15 23:00Z to 23:30Z |
| regional_fw24h.json | /regional/intensity/2026-11-10/fw24h | 2026-11-09T23:30Z to 2026-11-11T00:00Z |
| regional_range_overlimit.json | /regional/intensity/{from}/{to} | none (400 error, over 14 days) |
| stats_range.json | /intensity/stats/2026-11-01/2026-11-24 | 2026-11-01 to 2026-11-24 |
| intensity_factors.json | /intensity/factors | none (reference data) |