# Sources (all read 2026-11-28)

Each fact on the page, and the official page it comes from. Saved captures are in `tools/captures/`; `tools/verify_facts.py` checks the numbers and key phrases against them.

| Page fact | Official source | Capture |
|---|---|---|
| Incentives (gifts, money, housing, drugs, alcohol) to get your information, get you into treatment or into a vehicle are red flags; asking to change or update your health plan; pressure to decide on the spot; asking for cash; taking SNAP; asking you to steal; contact on personal social media; "If you are offered incentives from a provider, that is a red flag" | AHCCCS Tribal Resources, https://azahcccs.gov/TribalResources | tribal.txt |
| IHS, urban Indian health program, TRBHA and Arizona crisis line (1-844-53-4HOPE) numbers; 988; findtreatment.gov mention | same | tribal.txt |
| Provider fraud report numbers 602-417-4045 (in Arizona), 888-487-6686 (outside Arizona only); anyone can report, may stay anonymous; kickbacks listed as provider fraud | AHCCCS Report Fraud, https://azahcccs.gov/Fraud/ReportFraud/ | reportfraud.txt |
| Online fraud form | AHCCCS link on that page (servicenow.azahcccs.gov), loads 200 | LINK-CHECK |
| 125 out-of-state transports since May 2023 (as of 9/30/2024); suspension list only has providers suspended now; 4-step check and AZ Care Check; indictment news for patient brokering linked | AHCCCS Sober Living Fraud Response, https://azahcccs.gov/soberlivingfraud | soberlivingfraud.txt |
| A sober living home is NOT eligible for AHCCCS or insurance payment; statute does not prohibit unlicensed places from using the title; ADHS is prohibited by state law from sharing SLH addresses in most cases; ADHS can investigate unlicensed facilities, complaint form; openly allowing drugs or alcohol means it is not an SLH; questions to ask. Flier revised 2023-08-21 (older than the rest) | AHCCCS flier, https://azahcccs.gov/Fraud/Downloads/4StepsToReviewProviderCredibility.pdf | four_steps_flier.txt |
| ADHS licenses sober living homes and behavioral health facilities | ADHS BBHL, https://www.azdhs.gov/licensing/bbhl-facilities/index.php | bbhl.txt |
| AZ Care Check: searchable licensing history, "Sober Living Homes" filter, "believed to be accurate, but is not guaranteed", says to contact the Licensing Division at (602) 542-1025 | https://azcarecheck.azdhs.gov/s/ | cc.txt |
| ADHS general public information 602-542-1025, relay 711 | ADHS BBHL page | bbhl.txt |
| Medicaid Fraud Control Unit takes complaints about AHCCCS fraud and abuse, neglect or exploitation by Medicaid providers; Attorney General office contact (602) 542-5025, listed on the page only as the office contact, not as an MFCU line | Arizona AG, https://www.azag.gov/complaints/mfcu | mfcu.txt |
| 988 call or text; National Helpline 1-800-662-HELP, 24/7 free and confidential | SAMHSA, https://www.samhsa.gov/find-help/helplines | samhsa.txt |
| FindTreatment.gov confidential and anonymous; 1-800-662-HELP (4357); 988 | https://findtreatment.gov/ | ft.txt |
| AHCCCS online provider directory (updated daily) | https://azahcccs.gov/Members/ProgramsAndCoveredServices/ProviderListings/ | plist.txt |

## Eviction help section (read 2026-12-06)

Written in our own words. No outside organization's text is copied and no outside organization is linked. The only outbound link in this section is the official Arizona courts forms page (azcourts.gov, HTTP 200 on 2026-12-06). The earlier link to azevictionhelp.org (Arizona Bar Foundation) was removed.

| Page fact | Primary source |
|---|---|
| 5 days after written notice to pay past-due rent and the late fee in the written lease; paying before filing reinstates the lease; after filing also attorney fees and court costs; after judgment reinstatement is only at the landlord's discretion; "days" means calendar days | A.R.S. 33-1368(B), (G): https://www.azleg.gov/ars/33/01368.htm |
| 10-day notice (breach not fixed in 10 days); 5-day notice for health and safety breaches; second similar breach: filing 10 days after written notice; immediate notice for material and irreparable breach | A.R.S. 33-1368(A): https://www.azleg.gov/ars/33/01368.htm |
| Summons issued the day of filing; hearing not more than 6 nor less than 3 days after the summons; served at least 2 days before; posting plus certified mail counts as received 3 days after mailing; material and irreparable breach: trial by the third day, restitution ordered 12 to 24 hours later | A.R.S. 33-1377(B), (E): https://www.azleg.gov/ars/33/01377.htm |
| No writ of restitution until 5 calendar days after judgment | A.R.S. 12-1178(C): https://www.azleg.gov/ars/12/01178.htm |
| Go to the court named on the Summons; in Justice Court a written answer is not required unless the judge orders it; arrive early to the hearing | Arizona Judicial Branch FAQ: https://www.azcourts.gov/legalinfohub/Legal-Info-FAQs/Legal-Info-FAQs-Landlord-Tenant-Disputes-Eviction-Actions |
| Free legal help programs for tenants and phone numbers (Community Legal Services 1-800-852-9075, Southern Arizona Legal Aid 1-800-248-6789, DNA People's Legal Services 1-800-789-5781); "not part of the court". The court page prints the first number as "l-800-852-9075"; read as 1-800 | Arizona Judicial Branch, Eviction Actions: https://www.azcourts.gov/selfservicecenter/Eviction-Actions |
| Link to forms (Answer, Counterclaim, instructions) | Arizona Judicial Branch, Forms and Notices: https://www.azcourts.gov/selfservicecenter/Landlord/Tenant-Disputes-Eviction-Actions/Forms-and-Notices |

Left out as unverified: what happens if you do not come to the hearing, how and when to appeal, the exact contents of an answer, income limits for the legal help programs, and how a landlord must deliver each notice. Not found on the primary pages read.

## Not verified (say so)

- The "moved between homes" flag has no official source. It is labeled "our addition".
- SAMHSA's site sometimes answers curl with a 202 bot challenge (it returned 200 earlier the same day). A browser rendered it fine. Open it by hand before shipping.
- Professional license boards are named (from the AHCCCS flier) but not linked: we did not read their sites.
- The IHS locator (ihs.gov/findhealthcare) is named on the AHCCCS page but did not answer our tools, so it is not linked.
- Several capture texts were taken with a headless browser or plain HTTP; the AHCCCS pages are the primary record.
