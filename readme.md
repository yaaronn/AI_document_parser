I built an automated ingestion API — users upload a document and the structured data is inserted into Google Sheets without manual intervention.

I actually built a working version of  workflow 

it’s structured ingestion across multiple coupon layouts.
The real difficulty is handling template variations and removing manual correction.

So I implemented a template-guided extraction pipeline:

Upload image → layout aware extraction → schema validation → auto push to Google Sheets

I tested it using a William Hill coupon similar to yours.



Key things I handled that usually cause errors:
• date headers applying to multiple rows
• fractional odds formatting
• ignoring stake / sidebar sections
• consistent column mapping despite layout shifts

For 20–30 templates I would configure prompt profiles per layout rather than separate scripts — much more stable long-term.