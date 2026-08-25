# Assignment 2 Reflection

_Answer honestly, in your own words. Honest difficulty scores full
marks — a polished account that skips the struggle does not._

**1. Which transform (groupby, merge, or the NumPy computation) took
the longest to get right, and why?**


(I understood the groupby() and .agg() parts fairly quickly, but the merge() step took me longer,I was confused about how the summary table was connected back to the original 115,000+ rows. now I understood that merge() matches rows using the Make column and adds the group's statistics to every matching listing.)

**2. What would you do differently if you had another dataset to
analyze this weekend?**

(f I worked with another dataset, I would choose one with fewer hidden missing values then I spent a lot of time discovering that values like "Not available" and "Not Priced" were actually missing data written as text and the MSRP column was also challenging because it contained different types of information so next time, I would check the data more carefully at the beginning before choosing a dataset.)
