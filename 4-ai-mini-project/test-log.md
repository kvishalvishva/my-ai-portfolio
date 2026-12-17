# Test Log

| Test # | Input | Expected | Actual | Pass/Fail | Notes |
|---|---|---|---|---|---|
| 1 | Sample data | 62 rows, counts shown | | | |
| 2 | Tag and summarise | 1-3 valid tags per paper | | | |
| 3 | P061 (pottery) | Tagged Other | | | |
| 4 | P062 (very long) | Truncation notice, no crash | | | |
| 5 | Blank keywords (P001) | Tagged normally | | | |
| 6 | Empty CSV | Error, app stops | | | |
| 7 | CSV without abstract column | Missing column error | | | |
| 8 | Duplicate ID and blank abstract | Warnings, rows skipped | | | |
| 9 | Year = "abc" | Warning, no crash | | | |
| 10 | Survey for an unused tag (add topic "Astronomy", re-tag) | Button disabled, no API call | | | |
| 11 | Survey for Healthcare | Only sent IDs cited | | | |
| 12 | No API key | Clear error, app stops | | | |
| 13 | Filters and CSV download | Matching rows; file downloads | | | |

## AI tags vs my judgement

| # | paper_id | AI tags | My tags | Agree? | Comment |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
