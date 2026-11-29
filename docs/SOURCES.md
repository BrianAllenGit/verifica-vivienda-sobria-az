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

## Not verified (say so)

- The "moved between homes" flag has no official source. It is labeled "our addition".
- SAMHSA's site sometimes answers curl with a 202 bot challenge (it returned 200 earlier the same day). A browser rendered it fine. Open it by hand before shipping.
- Professional license boards are named (from the AHCCCS flier) but not linked: we did not read their sites.
- The IHS locator (ihs.gov/findhealthcare) is named on the AHCCCS page but did not answer our tools, so it is not linked.
- Several capture texts were taken with a headless browser or plain HTTP; the AHCCCS pages are the primary record.
