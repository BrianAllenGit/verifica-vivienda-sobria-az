#!/usr/bin/env python3
"""Proves every phone number on the page appears in a saved capture of the official page we cite for it.
Captures live in tools/captures (text read from the official pages on 2026-11-28)."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cap = lambda n: open(os.path.join(ROOT, "tools/captures", n), encoding="utf-8", errors="ignore").read()
def digits(s): return re.sub(r"\D", "", s)
# (number as printed, capture file, text that must appear next to it, who we cite)
CHECKS = [
 ("602-417-4045", "reportfraud.txt", "In Arizona: 602-417-4045", "AHCCCS Report Fraud"),
 ("888-487-6686", "reportfraud.txt", "888-487-6686", "AHCCCS Report Fraud"),
 ("(602) 542-5025", "mfcu.txt", "(602) 542-5025", "AZ AG MFCU page footer"),
 ("602-542-1025", "cc.txt", "(602)542-1025", "AZ Care Check"),
 ("602-542-1025", "bbhl.txt", "602-542-1025", "ADHS BBHL page"),
 ("988", "samhsa.txt", "Call or text 988", "SAMHSA helplines"),
 ("1-800-662-4357", "samhsa.txt", "1-800-662-HELP", "SAMHSA helplines"),
 ("1-800-662-4357", "ft.txt", "1-800-662-HELP (4357)", "FindTreatment.gov"),
 ("1-844-534-4673", "tribal.txt", "1-844-53-4HOPE (4673)", "AHCCCS Tribal Resources"),
 ("928-871-4811", "tribal.txt", "928-871-4811", "AHCCCS Tribal Resources"),
 ("602-364-5039", "tribal.txt", "602-364-5039", "AHCCCS Tribal Resources"),
 ("520-295-2405", "tribal.txt", "520-295-2405", "AHCCCS Tribal Resources"),
 ("602-254-3247", "tribal.txt", "602-254-3247", "AHCCCS Tribal Resources"),
 ("602-279-5262", "tribal.txt", "602-279-5262", "AHCCCS Tribal Resources"),
 ("928-526-2968", "tribal.txt", "928-526-2968", "AHCCCS Tribal Resources"),
 ("520-884-7131", "tribal.txt", "520-884-7131", "AHCCCS Tribal Resources"),
 ("1-888-484-8526", "tribal.txt", "1-888-484-8526", "AHCCCS Tribal Resources"),
 ("1-866-841-0277", "tribal.txt", "1-866-841-0277", "AHCCCS Tribal Resources"),
 ("520-879-6060", "tribal.txt", "520-879-6060", "AHCCCS Tribal Resources"),
 ("928-338-4811", "tribal.txt", "928-338-4811", "AHCCCS Tribal Resources"),
]
# quoted or paraphrased claims: a phrase from the official page that must appear in the capture
PHRASES = [
 ("tribal.txt", "If you are offered incentives from a provider, that’s a red flag"),
 ("tribal.txt", "Offers incentives or bribes such as gifts, money, housing, drugs, or alcohol to get your information, get you into treatment, or get you into a vehicle"),
 ("tribal.txt", "Asks you to change or update your health plan"),
 ("tribal.txt", "Pressures you to make a decision on"),
 ("tribal.txt", "Takes your SNAP food stamps or benefits from you"),
 ("tribal.txt", "Asks you to steal money"),
 ("tribal.txt", "Contacts you on your personal social media account"),
 ("tribal.txt", "even if you do not have health insurance coverage"),
 ("reportfraud.txt", "Paying for and/or receiving kickbacks"),
 ("reportfraud.txt", "you may remain anonymous"),
 ("soberlivingfraud.txt", "Out-of-state Transports"),
 ("soberlivingfraud.txt", "does not contain every provider who has been suspended"),
 ("four_steps_flier.txt", "NOT eligible for reimbursement through AHCCCS"),
 ("four_steps_flier.txt", "prohibited by state law from sharing"),
 ("four_steps_flier.txt", "Statute does NOT prohibit unlicensed facilities"),
 ("four_steps_flier.txt", "ADHS can also investigate allegations of an unlicensed facility"),
 ("cc.txt", "Sober Living Homes"),
 ("cc.txt", "believed to be accurate, but is not guaranteed"),
 ("bbhl.txt", "sober living homes."),
 ("mfcu.txt", "Medicaid (AHCCCS) fraud"),
 ("susp.txt", "Provider Suspensions"),
]
fail = 0
page = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
for printed, f, needle, who in CHECKS:
    n = re.sub(r"\s+", " ", cap(f)).replace(" ", " ")
    in_src = re.sub(r"\s+", " ", needle) in n
    in_page = printed in page and ("tel:" in page)
    tel_ok = ("tel:+" + digits(printed)[-11:] in page) or ("tel:+1" + digits(printed)[-10:] in page) or printed == "988" and "tel:988" in page
    good = in_src and in_page and tel_ok
    fail += not good
    print(("PASS " if good else "FAIL ") + f"{printed}: in {who} capture={in_src}, printed on page={in_page}, tel link correct={tel_ok}")
for f, ph in PHRASES:
    good = re.sub(r"\s+", " ", ph) in re.sub(r"\s+", " ", cap(f))
    fail += not good
    print(("PASS " if good else "FAIL ") + f"{f}: {ph[:70]}")
# every phone number printed in visible text must be in CHECKS
printed_nums = set(re.findall(r"\(?\b\d{3}\)?[-\s]\d{3}-\d{4}\b|\b1-\d{3}-\d{3}-\d{4}\b|\b1-\d{3}-\d{3}-\d{3,4}\b", re.sub(r"<[^>]+>", " ", page)))
known = {digits(c[0]) for c in CHECKS}
for n in sorted(printed_nums):
    good = digits(n) in known or digits(n)[-10:] in {k[-10:] for k in known}
    fail += not good
    if not good: print("FAIL number on page not in CHECKS: " + n)
print("verify_facts: %s" % ("FAIL (%d)" % fail if fail else "PASS"))
sys.exit(1 if fail else 0)
