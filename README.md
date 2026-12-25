# Venture runway scenarios

**Investment research · Illustrative model**

## Research question
When does a startup exhaust its cash under different burn paths?

## Visual analysis
![Scenario analysis](scenario-chart.svg)

## Method
Project monthly cash from 3m with initial burn of 180k and varying monthly burn growth. Chart shows cash after 12 months. The calculation and assumptions are in [model.py](model.py). Run `python3 model.py` to print the scenario values.

## Interpretation
Compare the scenarios to identify the sensitivity of the result to the stated assumptions. Values are illustrative and do not represent investment performance.

## Limitations
No financing, seasonality or minimum cash buffer. This educational example is not investment advice.

## Research interpretation

**Working view.** A startup with the same opening cash can face very different financing timing as monthly burn changes.

**Evidence and calculation.** Starting with 3m and 180k monthly burn, flat burn leaves 840k after 12 months; 3% monthly burn growth leaves about 445k.

**Counterargument.** The model ignores financing, working-capital swings and minimum cash buffers.

**Decision and monitoring.** Start a financing review well before cash exhaustion and monitor actual burn against the scenario path.
