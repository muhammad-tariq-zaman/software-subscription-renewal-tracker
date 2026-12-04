# software-subscription-renewal-tracker

Track software subscriptions by renewal date and cost from a CSV: RENEW NOW (30 days or less), UPCOMING or LATER, with the 90-day total cost.

Sample input is included (sample-subscriptions.csv).

## How to run

```sh
python3 main.py sample-subscriptions.csv --as-of 2026-11-19
```

## Example output

```
Subscription renewals as of 2026-11-19: 6 subscriptions
Adobe Acrobat (Adobe): renewal 2026-10-30, $300/year - RENEW NOW (overdue by 20 days)
GitHub Team (GitHub): renewal 2026-11-19, $240/year - RENEW NOW (renews today)
Zoom (Zoom): renewal 2026-11-25, $180/year - RENEW NOW (renews in 6 days)
Microsoft 365 (Microsoft): renewal 2026-12-05, $720/year - RENEW NOW (renews in 16 days)
Slack (Slack): renewal 2027-02-10, $540/year - UPCOMING (renews in 83 days)
Canva Pro (Canva): renewal 2027-05-01, $120/year - LATER (renews in 163 days)
Total cost of renewals due within 90 days: $1980.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
