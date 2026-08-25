# Assignment 2 Report: What Drives Car Listing Prices?

## Question explored

Using a dataset of 115,762 car listings (`car_data.csv`, from
Kaggle — *add the exact dataset page URL and license here before
submitting*), I explored how much **brand (make)**, **listing
status** (new / used / certified pre-owned), and **mileage** relate
to a car's listed price.

## What I found

**Brand explains a large share of the price spread.** Among the ten
most common makes, Mercedes-Benz listings average $98,419 — nearly
2.5 times Dodge's average of $39,150, the cheapest of the ten (see
`reports/a2_chart1.png`). This isn't a small-sample effect: each of
these ten makes has at least 4,500 listings behind its average.

**New cars aren't simply the most expensive category.** New listings
average $64,031, only modestly above certified pre-owned at $61,543
— certified listings hold their value much closer to new than
regular used cars do, which average $40,903, about 36% lower than
new.

**Mileage and price move in opposite directions, as expected, but
gradually rather than sharply** (correlation of -0.40 among used
listings with both fields recorded). Plotting mileage against price
(`reports/a2_chart2.png`) shows a wide spread at low mileage — a
near-new used car can be listed anywhere from $20,000 to $140,000+
depending on make — that narrows and drops as mileage climbs past
100,000, but no sharp cliff at any single mileage point.

**Standardising price with NumPy** confirmed the distribution is
heavily right-skewed: the median z-score is -0.22 (most listings sit
just below the mean), while the single most expensive listing in the
dataset reaches +64.5 standard deviations above the mean — an
extreme outlier that pulls the raw average upward.

## Limitation

`Mileage` is missing for about 41% of all listings, concentrated
almost entirely in new and certified listings (expected, since a new
car has no meaningful mileage to report) rather than missing at
random. The mileage-vs-price analysis above is therefore only valid
for the used-car segment where mileage is reliably recorded, not for
the dataset as a whole. Similarly, the `MSRP` column was dropped
outright rather than partially parsed (see Task 2), so any
manufacturer's-suggested-price comparison is not possible with this
version of the data.

## Charts referenced

- `reports/a2_chart1.png` — average listed price by top 10 makes
- `reports/a2_chart2.png` — mileage vs. price, used listings, zoomed
  to the range holding 98% of the data
