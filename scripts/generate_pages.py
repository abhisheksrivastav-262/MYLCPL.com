from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = "../assets/"

PAGES = {
    "about-us": {
        "nav": "About Us", "title": "About MYLCPL.com | Loan Assistance in Delhi NCR",
        "description": "Learn about MYLCPL.com, a loan assistance and private funding enquiry brand serving Delhi NCR since 2016.",
        "eyebrow": "OUR STORY · ESTABLISHED 2016", "h1": "A more personal way to explore funding.",
        "lead": "MYLCPL.com helps people in Delhi NCR understand potential loan and private funding routes, and the next steps to explore.",
        "image": "low-cibil-personal-loan.png", "image_alt": "MYLCPL.com loan assistance promotional guide",
        "stats": [("2016", "Established"), ("Delhi NCR", "Current service area"), ("Many routes", "Funding enquiries")],
        "blocks": [
            ("split", "Our approach", "Clear options. Helpful conversations.", "We start by listening to what you need, then help you understand relevant enquiry options. Eligibility, rates and approval remain with the lender.", ["Understand your goal", "Explore relevant options", "Review written terms before deciding"]),
            ("cards", "What we assist with", "Support across key funding needs", "Our team can help route enquiries for personal, business, vehicle and property funding.", ["Personal loan assistance", "Business funding enquiries", "Property and vehicle finance", "Private funding enquiries"]),
            ("note", "Our service area", "Focused on Delhi NCR", "We currently intend our assistance for Delhi NCR customers. Contact us to discuss your location and requirement.", []),
            ("photo", "A customer-supplied display photo", "A keepsake from our history", "This photo was provided for the MYLCPL website and is shown as supplied. The Justdial certification and rating visible in the photo have not been independently verified.", ["justdial-display-photo.png", "Framed Justdial display photo supplied by MYLCPL"])
        ]
    },
    "personal-loan": {
        "nav": "Personal Loan", "title": "Personal Loan Assistance for Low CIBIL Profiles | MYLCPL.com",
        "description": "Explore personal loan assistance in Delhi NCR, including enquiries from low CIBIL profiles. Approval depends on lender assessment.",
        "eyebrow": "PERSONAL LOAN ASSISTANCE", "h1": "Personal loan options for your next step.",
        "lead": "Explore personal loan assistance—even if your credit history needs attention. Every profile is assessed individually by the lender.",
        "image": "low-cibil-personal-loan.png", "image_alt": "MYLCPL low CIBIL personal loan poster",
        "stats": [("Salaried", "Applicant enquiries"), ("Self-employed", "Applicant enquiries"), ("Delhi NCR", "Service coverage")],
        "blocks": [
            ("split", "A considered start", "Enquiries welcome across credit profiles", "Applicants with low CIBIL scores, past defaults or overdue amounts can enquire. MYLCPL can discuss the enquiry, while lenders may still check credit history, outstanding dues, income and documentation before deciding.", ["Salaried and self-employed applicants", "Credit checks may still apply with the lender", "No guaranteed approval"]),
            ("steps", "What to expect", "A clear enquiry process", "Share a few basic details and our team can help you understand what information a lender may need.", ["Tell us your requirement", "Discuss eligibility factors", "Review the lender’s written offer"]),
            ("note", "Before you apply", "Income verification may be required", "Do not share Aadhaar, PAN, OTPs, bank passwords or sensitive documents through this public enquiry form. A lender will explain secure document requirements.", [])
        ]
    },
    "business-loan": {
        "nav": "Business Loan", "title": "Business Loan & Startup Funding Assistance | MYLCPL.com",
        "description": "Business funding enquiries for startups, shops, retail, restaurants, manufacturers and service businesses in Delhi NCR.",
        "eyebrow": "BUSINESS FUNDING", "h1": "Give your business room to grow.",
        "lead": "Explore funding enquiries for a new venture, working capital needs or the next stage of your business.",
        "image": "business-mudra-loan.png", "image_alt": "MYLCPL business and Mudra loan promotional poster",
        "stats": [("Startups", "New business enquiries"), ("Retail", "Shops and stores"), ("Delhi NCR", "Service coverage")],
        "blocks": [
            ("cards", "Business types", "Built around how businesses work", "We welcome enquiries from a range of local business owners and operators.", ["Shop, retail and kirana businesses", "Boutique and garment businesses", "Restaurant and food businesses", "Manufacturing and service businesses"]),
            ("split", "Funding routes", "Understand the right route", "Business funding options may come from lenders or eligible government schemes. Scheme eligibility and current terms must be checked through official channels.", ["Startup and expansion enquiries", "Income and business verification", "Lender approval and terms apply"]),
            ("note", "MUDRA scheme information", "Scheme limits and eligibility can change", "The supplied promotional poster shows Shishu up to ₹50,000, Kishor ₹50,000–₹5 lakh, Tarun ₹5–₹10 lakh and Tarun Plus ₹10–₹20 lakh. Treat these as advertised figures only. Verify current scheme rules with the official MUDRA/PMMY channel. MYLCPL is not claiming government affiliation or official MUDRA partnership. Private funding is separate from government-backed lending.", [])
        ]
    },
    "property-loan": {
        "nav": "Property Loan", "title": "Property Loan Enquiries from ₹1 Lakh to ₹5 Crore | MYLCPL.com",
        "description": "Explore residential and commercial property loan enquiries in Delhi NCR. Advertised funding is subject to valuation, eligibility and lender approval.",
        "eyebrow": "PROPERTY FINANCE", "h1": "Explore funding backed by property.",
        "lead": "Ask about residential or commercial property funding options, with amounts and terms assessed by the lender.",
        "image": "gpa-property-loan.png", "image_alt": "MYLCPL GPA property loan promotional poster",
        "stats": [("₹1 Lakh", "Advertised from"), ("₹5 Crore", "Advertised up to"), ("10–15 years", "Only if lender verifies")],
        "blocks": [
            ("cards", "Property enquiries", "GPA, registry and property finance", "Enquire about residential or commercial property-backed funding based on property type, ownership, value and lender requirements.", ["GPA property enquiries", "Registry property enquiries", "Residential and commercial property", "Valuation and document review"]),
            ("split", "Credit profile enquiries", "Low CIBIL or overdue history? Enquiries welcome.", "MYLCPL can discuss enquiries from applicants with past defaults or outstanding dues. Lenders may still review CIBIL, overdue amounts, income, property title and repayment capacity and can decline an application.", ["GPA property loan enquiries", "Lender credit and title checks may apply", "No guaranteed approval"]),
            ("note", "Repayment schedule", "Tenure depends on verification and loan account", "Repayment schedules vary with lender verification and the specific loan account. A tenure of 10–15 years may be discussed for eligible accounts, but is not guaranteed. The supplied poster shows up to 7 years; confirm the applicable tenure and EMI in a written lender offer.", [])
        ]
    },
    "car-loan": {
        "nav": "Car Loan", "title": "Car Loan Enquiries & Vehicle Financing | MYLCPL.com",
        "description": "Discuss new car loan enquiries and vehicle financing requirements with MYLCPL.com in Delhi NCR.",
        "eyebrow": "VEHICLE FINANCE", "h1": "Find a way to your next drive.",
        "lead": "Discuss new car financing and understand what a lender may consider for your vehicle loan enquiry.",
        "image": "business-mudra-loan.png", "image_alt": "MYLCPL funding poster featuring a vehicle and loan information",
        "stats": [("New car", "Loan enquiries"), ("Income", "May be verified"), ("Delhi NCR", "Service coverage")],
        "blocks": [
            ("split", "Car loan enquiries", "Plan the purchase with clarity", "A vehicle finance enquiry can help you understand potential loan options, estimated eligibility and documents that may be required.", ["New car purchase enquiries", "Income and repayment review", "Lender-specific documentation"]),
            ("steps", "Documents to discuss", "Requirements vary by lender", "A lender may request identity, address, income and vehicle details through its own secure process. Do not send sensitive documents in this public form.", ["Applicant and income details", "Vehicle quotation or details", "Lender review and written offer"]),
            ("note", "A note on eligibility", "Offers depend on lender assessment", "Rates, down payment, tenure, fees and loan approval are confirmed by the lender based on the application.", [])
        ]
    },
    "private-funding": {
        "nav": "Private Funding", "title": "Private Funding Enquiries from ₹1 Lakh to ₹5 Crore | MYLCPL.com",
        "description": "Explore private funding enquiries in Delhi NCR. Advertised rates and amounts are indicative and subject to written lender terms.",
        "eyebrow": "PRIVATE FUNDING · DELHI NCR", "h1": "Private funding, explained clearly.",
        "lead": "Enquire about private funding options for business owners, manufacturers, shopkeepers and salaried applicants.",
        "image": "private-funding-emi.png", "image_alt": "MYLCPL private funding EMI promotional poster",
        "stats": [("₹1 Lakh", "Advertised from"), ("₹5 Crore", "Advertised up to"), ("1%* monthly", "Indicative poster rate")],
        "blocks": [
            ("split", "Funding enquiries", "EMI-based private funding", "Private funding EMI enquiries for periods up to 3 years may be discussed after verification. Enquiries are welcome across credit profiles, including past defaults or overdue amounts; lenders may still assess these details and decide eligibility.", ["Manufacturers, factory owners and shopkeepers", "Business owners and salaried applicants", "Income verification and lender review apply"]),
            ("note", "About the advertised rate", "1% monthly* is indicative", "The supplied poster advertises ROI at 1% monthly and a repayment period up to 7 years. The current enquiry information describes EMI enquiries up to 3 years. These are indicative promotional statements and may refer to different accounts. Get a written lender quotation confirming rate/APR, EMI, tenure, fees, security and repayment schedule before proceeding.", []),
            ("cards", "Advertised amount", "₹1 Lakh to ₹5 Crore", "Availability, security requirements and actual terms depend on the lender’s assessment and your eligibility.", ["Lender approval required", "Income and documents may be verified", "No guaranteed funding"])
        ]
    },
    "cheque-based-loan": {
        "nav": "Cheque Based Loan", "title": "Cheque-Based Funding Enquiries | MYLCPL.com",
        "description": "Make a cheque-based funding enquiry in Delhi NCR. A cheque alone does not guarantee loan approval; lender terms and assessment apply.",
        "eyebrow": "CHEQUE-BASED ENQUIRIES", "h1": "Understand the terms before you commit.",
        "lead": "Ask about cheque-based funding enquiries and get clarity on the lender’s review, repayment schedule and written conditions.",
        "image": "private-funding.png", "image_alt": "MYLCPL cheque-based loan promotional poster",
        "stats": [("Enquiry", "Start with your need"), ("Verification", "May be required"), ("Written terms", "Before any commitment")],
        "blocks": [
            ("split", "How to approach it", "A cheque is not an approval", "A cheque or cheque facility does not by itself guarantee funding or loan approval. Eligibility, security, repayment capacity and lender assessment still apply.", ["Ask who the lender is", "Review all fees and repayment terms", "Keep a copy of written documents"]),
            ("steps", "Before agreeing", "Check the complete offer", "Take time to understand the financial and legal implications of any cheque-based arrangement.", ["Confirm the amount and disbursal", "Review EMI, tenure and total repayment", "Understand security and default conditions"]),
            ("note", "Need clarification?", "Speak with our team", "Make an enquiry to discuss your requirement. Do not share bank passwords, OTPs or signed blank cheques.", [])
        ]
    },
    "mudra-loan": {
        "nav": "Mudra Loan", "title": "MUDRA Loan Scheme Information & Assistance | MYLCPL.com",
        "description": "Enquire about MUDRA/PMMY loan information. Verify current categories, eligibility and terms through official government channels.",
        "eyebrow": "MUDRA / PMMY INFORMATION", "h1": "Understand the scheme before you apply.",
        "lead": "Explore information and assistance enquiries for micro-business funding. Scheme eligibility and limits must be verified through official channels.",
        "image": "business-mudra-loan.png", "image_alt": "MYLCPL business loan and Mudra scheme promotional poster",
        "stats": [("Shishu", "Advertised up to ₹50,000"), ("Kishor / Tarun", "See scheme terms"), ("Official check", "Verify current rules")],
        "blocks": [
            ("cards", "Categories shown in poster", "Advertised MUDRA ranges", "The customer-provided poster shows the following category ranges. These are reproduced as advertised, not confirmed current official limits.", ["Shishu: up to ₹50,000", "Kishor: ₹50,000 to ₹5 Lakh", "Tarun: ₹5 Lakh to ₹10 Lakh", "Tarun Plus: ₹10 Lakh to ₹20 Lakh"]),
            ("split", "Official scheme information", "Confirm current eligibility", "MUDRA/PMMY rules, product eligibility, categories and limits may be updated. Check current information and apply through official channels or participating lenders.", ["Scheme approval is not guaranteed", "Lender and scheme conditions apply", "Private funding is a separate product"]),
            ("note", "No government affiliation claimed", "MYLCPL provides loan assistance enquiries", "MYLCPL does not claim government affiliation, RBI registration, NBFC status or an official MUDRA partnership. A lender decides eligibility and approval.", [])
        ]
    },
    "loan-against-property": {
        "nav": "Loan Against Property", "title": "GPA Property Loan & Loan Against Property | MYLCPL.com",
        "description": "GPA property loan enquiries from ₹1 Lakh to ₹5 Crore in Delhi NCR. Credit history, property valuation, tenure and approval remain subject to lender verification.",
        "eyebrow": "GPA PROPERTY FINANCE", "h1": "GPA property funding, subject to verification.",
        "lead": "Explore GPA or registry-backed residential and commercial property funding enquiries in Delhi NCR.",
        "image": "gpa-property-loan.png", "image_alt": "MYLCPL GPA and registry property loan poster showing the advertised range and repayment information",
        "stats": [("₹1 Lakh", "Advertised from"), ("₹5 Crore", "Advertised up to"), ("10–15 years", "Only if lender verifies")],
        "blocks": [
            ("cards", "Property types", "GPA and registry enquiries", "A lender may consider property type, ownership, title, valuation, income and repayment capacity.", ["GPA property", "Registry property", "Residential and commercial property", "Property-backed business funding"]),
            ("split", "Credit profile enquiries", "Low CIBIL or overdue history? Enquiries welcome.", "Applicants with past defaults or outstanding overdue amounts can make an enquiry. Lenders may still review CIBIL, dues, property title, income and repayment capacity and may decline or require additional conditions.", ["No promise of approval", "Property title and valuation checks apply", "Review lender terms in writing"]),
            ("note", "Repayment schedule", "Account terms depend on verification", "The repayment schedule varies with verification and the specific loan account. A 10–15 year tenure may be discussed for eligible accounts, but it is not guaranteed. The supplied poster shows up to 7 years; confirm the applicable schedule, fees, interest and EMI in a written lender offer.", [])
        ]
    },
    "apply-now": {
        "nav": "Apply Now", "title": "Apply Now | MYLCPL.com Loan Enquiry",
        "description": "Start a loan assistance enquiry with MYLCPL.com. Share basic contact details and call our team to discuss your options.",
        "eyebrow": "START AN ENQUIRY", "h1": "Let’s start with what you need.",
        "lead": "Share your enquiry details. Submitting opens WhatsApp with your information prepared for our team.",
        "image": "low-cibil-personal-loan.png", "image_alt": "MYLCPL personal loan assistance guide",
        "stats": [("Basic details", "Only"), ("No documents", "Upload requested"), ("Call", "To reach our team")],
        "blocks": [("note", "Before you submit", "Review your message in WhatsApp", "Submit opens WhatsApp to +91 72908 78172 with the details you entered. Review them and tap Send to share them. Do not enter identity numbers, OTPs, passwords or sensitive documents.", [])]
    },
    "contact": {
        "nav": "Contact Us", "title": "Contact MYLCPL.com | Delhi NCR Loan Assistance",
        "description": "Contact MYLCPL.com for loan assistance and private funding enquiries in Delhi NCR. Call one of our listed numbers.",
        "eyebrow": "GET IN TOUCH", "h1": "Talk to a real person about your plans.",
        "lead": "Call our team to discuss a loan assistance or private funding enquiry. Our current service area is Delhi NCR.",
        "image": "private-funding.png", "image_alt": "MYLCPL private funding contact guide",
        "stats": [("Delhi NCR", "Service area"), ("3 numbers", "Ways to call"), ("Hours", "Confirm by phone")],
        "blocks": [("cards", "Reach our team", "Choose a contact number", "Call to ask about your enquiry and the next steps.", ["782-785-4441", "782-775-4441", "729-087-8171", "Delhi NCR, India"]), ("note", "Business hours", "Please call to confirm", "Business hours have not been provided. Call us to confirm availability.", [])]
    },
    "faq": {
        "nav": "FAQ", "title": "Frequently Asked Questions | MYLCPL.com",
        "description": "Answers about low CIBIL loan enquiries, advertised funding amounts, income verification, private funding and approval.",
        "eyebrow": "HELPFUL ANSWERS", "h1": "Good questions make better decisions.",
        "lead": "Understand the basics before you make an enquiry. Every product and lender has its own eligibility and terms.",
        "image": "low-cibil-personal-loan.png", "image_alt": "MYLCPL loan assistance information poster",
        "stats": [("Eligibility", "Lender assessed"), ("Approval", "Never guaranteed"), ("Location", "Delhi NCR")],
        "blocks": [("faqs", "Common questions", "The details that matter", "If your question isn’t answered here, call our team.", ["Can I enquire with low CIBIL?::You can enquire. A low score does not guarantee eligibility; lender assessment applies.", "What is the funding range?::Promotional materials show ₹1 Lakh to ₹5 Crore for general funding enquiries. Actual limits vary by product and lender eligibility. MUDRA scheme categories are separate.", "Is income verification required?::Lenders may require income verification and supporting documents.", "Is 1% monthly a confirmed rate?::No. It is an indicative poster claim. Request written lender terms, APR, EMI, fees and tenure.", "Is approval guaranteed?::No. Only the lender can approve after reviewing your application.", "Which areas are served?::MYLCPL currently intends its assistance for Delhi NCR."])]
    },
    "privacy-policy": {
        "nav": "Privacy Policy", "title": "Privacy Policy | MYLCPL.com",
        "description": "Privacy information for visitors to MYLCPL.com and its loan enquiry pages.",
        "eyebrow": "YOUR INFORMATION", "h1": "Privacy should be clear from the start.",
        "lead": "This policy describes the current static website and the information it handles when you visit.",
        "image": "low-cibil-personal-loan.png", "image_alt": "MYLCPL information poster",
        "stats": [("No backend", "Currently connected"), ("No upload", "Sensitive documents"), ("Call", "To enquire")],
        "blocks": [("split", "Information handling", "You choose when to send your enquiry", "Submitting a form opens WhatsApp with the entered details prefilled for +91 72908 78172. The details are shared only if you review the draft and tap Send in WhatsApp. This website does not store form submissions on a MYLCPL server. WhatsApp handles the message after you send it.", ["Do not submit Aadhaar, PAN or identity documents", "Never share OTPs or bank passwords", "Review the recipient and message before sending"]), ("note", "External links and updates", "This policy may change", "Telephone links open your device’s calling function. WhatsApp links open WhatsApp or WhatsApp Web. This page is general website information and should be reviewed and updated by the business before public launch.", [])]
    },
    "terms-and-conditions": {
        "nav": "Terms & Conditions", "title": "Terms & Conditions | MYLCPL.com",
        "description": "Terms for using MYLCPL.com, a loan assistance and private funding enquiry website serving Delhi NCR.",
        "eyebrow": "SITE TERMS", "h1": "Clear terms for using this website.",
        "lead": "By using this site, you understand that its information is general and that a lender makes all credit decisions.",
        "image": "private-funding.png", "image_alt": "MYLCPL private funding terms information poster",
        "stats": [("Enquiry brand", "Business identity"), ("No guarantee", "Of approval"), ("Delhi NCR", "Intended coverage")],
        "blocks": [("split", "Use of information", "Promotional details are indicative", "Loan amounts, rates, categories and other promotional details are subject to verification and may not reflect a current offer. Confirm all product terms in writing with the lender before proceeding.", ["No lending agreement is created by browsing", "Approval is subject to lender assessment", "Use official sources for scheme rules"]), ("note", "Third-party lenders", "Lender contracts govern any facility", "If you proceed with a lender, the lender’s application, sanction letter and signed agreements govern the facility. MYLCPL does not represent itself as a bank or lender.", [])]
    },
    "disclaimer": {
        "nav": "Disclaimer", "title": "Financial Disclaimer | MYLCPL.com",
        "description": "Important financial disclaimer for MYLCPL.com loan assistance and private funding information.",
        "eyebrow": "PLEASE READ", "h1": "Understand the offer before you decide.",
        "lead": "MYLCPL.com shares loan assistance and funding enquiry information. It does not guarantee funding or make lender decisions.",
        "image": "business-mudra-loan.png", "image_alt": "MYLCPL financial information and business loan poster",
        "stats": [("No guarantee", "Of funding"), ("Lender-led", "Approval decision"), ("Written offer", "Always review")],
        "blocks": [("split", "Financial information", "General and indicative only", "All amounts, rates, categories and examples shown on this site or in supplied promotional posters are indicative. Actual interest, APR, EMI, tenure, fees, security, eligibility and repayment obligations must be confirmed in a written lender quotation.", ["No approval is guaranteed", "Lender assessment and documentation apply", "Review total cost and repayment capacity"]), ("note", "Brand identity", "Loan assistance and private funding enquiries", "MYLCPL does not claim RBI registration, NBFC status, bank authorization, government affiliation or official MUDRA partnership. Government scheme information should be verified using current official sources.", [])]
    }
}

NAV = [("Home", "/"), ("About Us", "/about-us/"), ("Personal Loan", "/personal-loan/"), ("Business Loan", "/business-loan/"), ("Property Loan", "/property-loan/"), ("Car Loan", "/car-loan/"), ("Private Funding", "/private-funding/"), ("Cheque Based Loan", "/cheque-based-loan/"), ("Mudra Loan", "/mudra-loan/"), ("Loan Against Property", "/loan-against-property/"), ("Apply Now", "/apply-now/"), ("Contact Us", "/contact/"), ("FAQ", "/faq/")]

def header():
    links = ''.join(f'<a href="{u}">{escape(t)}</a>' for t, u in NAV[2:10])
    return f'''<div class="topline"><span>Loan assistance in Delhi NCR · Since 2016</span><a href="tel:+917827854441">Call 782-785-4441 <b>↗</b></a></div><header class="header"><a class="brand" href="/" aria-label="MYLCPL.com home"><span class="brand-mark">M</span><span><b>MYLCPL<span>.com</span></b><small>MY LOW CIBIL PERSONAL LOAN</small></span></a><button class="menu-toggle" aria-expanded="false" aria-controls="main-nav" aria-label="Open navigation"><i></i><i></i></button><nav id="main-nav" class="nav"><a href="/">Home</a><a href="/about-us/">About</a><details class="nav-dropdown"><summary>Loan solutions <span>⌄</span></summary><div>{links}</div></details><a href="/faq/">FAQ</a><a href="/contact/">Contact</a><a class="nav-apply" href="/apply-now/">Apply now <span>↗</span></a></nav></header>'''

def footer():
    services = ''.join(f'<a href="{u}">{escape(t)}</a>' for t, u in NAV[2:10])
    legal = ''.join(f'<a href="/{slug}/">{label}</a>' for slug, label in [("privacy-policy", "Privacy policy"), ("terms-and-conditions", "Terms & conditions"), ("disclaimer", "Disclaimer")])
    return f'''<footer class="footer"><div class="footer-grid wrap"><div><a class="brand brand-light" href="/"><span class="brand-mark">M</span><span><b>MYLCPL<span>.com</span></b><small>MY LOW CIBIL PERSONAL LOAN</small></span></a><p>Loan assistance and private funding enquiries for Delhi NCR, with a personal approach since 2016.</p></div><div><b class="footer-label">LOAN SOLUTIONS</b>{services}</div><div><b class="footer-label">CONTACT</b><a href="tel:+917827854441">782-785-4441</a><a href="tel:+917827754441">782-775-4441</a><a href="tel:+917290878171">729-087-8171</a><span>Delhi NCR, India</span></div><div><b class="footer-label">INFORMATION</b><a href="/about-us/">About us</a><a href="/faq/">FAQs</a>{legal}</div></div><div class="footer-bottom wrap"><span>© 2026 MYLCPL.com</span><span>Loan assistance and private funding enquiry brand. No loan approval is guaranteed. Offers are subject to lender assessment, eligibility, documentation and written terms.</span></div></footer><div class="mobile-cta"><a href="tel:+917827854441">Call us</a><a href="/apply-now/">Enquire now <b>↗</b></a></div>'''

def block_html(block):
    kind, eyebrow, heading, text, items = block
    if kind == "note":
        return f'<section class="content-block note-block"><div class="block-kicker">{escape(eyebrow)}</div><div><h2>{escape(heading)}</h2><p>{escape(text)}</p></div></section>'
    if kind == "split":
        lis = ''.join(f'<li><span>✓</span>{escape(x)}</li>' for x in items)
        return f'<section class="content-block split-block"><div><div class="block-kicker">{escape(eyebrow)}</div><h2>{escape(heading)}</h2></div><div><p>{escape(text)}</p><ul class="check-list">{lis}</ul></div></section>'
    if kind == "steps":
        cards = ''.join(f'<article><b>0{i+1}</b><span>{escape(x)}</span></article>' for i, x in enumerate(items))
        return f'<section class="content-block"><div class="block-head"><div class="block-kicker">{escape(eyebrow)}</div><h2>{escape(heading)}</h2><p>{escape(text)}</p></div><div class="step-cards">{cards}</div></section>'
    if kind == "faqs":
        entries = []
        for item in items:
            q, a = item.split("::", 1)
            entries.append(f'<details><summary>{escape(q)}<b>+</b></summary><p>{escape(a)}</p></details>')
        return f'<section class="content-block"><div class="block-head"><div class="block-kicker">{escape(eyebrow)}</div><h2>{escape(heading)}</h2><p>{escape(text)}</p></div><div class="faq-list">{"".join(entries)}</div></section>'
    if kind == "photo":
        return f'<section class="content-block photo-block"><div><div class="block-kicker">{escape(eyebrow)}</div><h2>{escape(heading)}</h2><p>{escape(text)}</p></div><figure><img src="/assets/{escape(items[0], quote=True)}" alt="{escape(items[1], quote=True)}" loading="lazy"><figcaption>Image displayed as supplied. Any certification or rating shown has not been independently verified.</figcaption></figure></section>'
    cards = ''.join(f'<article><span class="card-index">0{i+1}</span><h3>{escape(x)}</h3><i>↗</i></article>' for i, x in enumerate(items))
    return f'<section class="content-block"><div class="block-head"><div class="block-kicker">{escape(eyebrow)}</div><h2>{escape(heading)}</h2><p>{escape(text)}</p></div><div class="info-cards">{cards}</div></section>'

def form():
    loan_types = ''.join(f'<option>{x}</option>' for x in ["Personal Loan", "Business Loan", "Property Loan", "Car Loan"])
    yes_no = '<option>Yes</option><option>No</option>'
    fields = '''<div class="form-subhead wide">APPLICANT DETAILS</div>
    <label>Loan Type<select name="loan_type" required><option value="" selected disabled>Select loan type</option>LOAN_TYPES</select></label>
    <label>Name<input name="name" required autocomplete="name" placeholder="Full name"></label>
    <label>Mobile Number<input name="phone" type="tel" inputmode="numeric" pattern="[6-9][0-9]{9}" required autocomplete="tel" placeholder="10-digit mobile number"></label>
    <label>Gender<select name="gender" required><option value="" selected disabled>Select</option><option>Male</option><option>Female</option></select></label>
    <label>Location<input name="location" required placeholder="City / area"></label>
    <label>Age<input name="age" type="number" min="18" max="100" required placeholder="Your age"></label>
    <label>Own House<select name="own_house" required><option value="" selected disabled>Select</option>YES_NO</select></label>
    <label>Required Loan Amount<input name="loan_amount" required inputmode="text" placeholder="₹ amount"></label>
    <div class="form-conditional" data-loan="Business Loan" hidden><div class="form-subhead wide">BUSINESS DETAILS</div>
    <label>Business<input name="business" placeholder="Business name"></label>
    <label>Turnover<input name="turnover" inputmode="text" placeholder="₹ annual turnover"></label>
    <label class="wide">Nature of Business<input name="nature_business" placeholder="Business activity"></label></div>
    <div class="form-subhead wide">JOB DETAILS (IF APPLICABLE)</div>
    <label>Job<input name="job" placeholder="Company / employer"></label>
    <label>Monthly Salary<input name="monthly_salary" inputmode="text" placeholder="₹ monthly salary"></label>
    <label class="wide">Job Profile<input name="job_profile" placeholder="Role / designation"></label>
    <label>Other Family Income<input name="family_income" inputmode="text" placeholder="₹ monthly income"></label>
    <div class="form-conditional" data-loan="Property Loan" hidden><div class="form-subhead wide">PROPERTY LOAN DETAILS</div>
    <label>Property Value<input name="property_value" inputmode="text" placeholder="₹ property value"></label>
    <label>Property Loan Amount<input name="property_loan_amount" inputmode="text" placeholder="₹ loan amount"></label></div>
    <div class="form-conditional" data-loan="Car Loan" hidden><div class="form-subhead wide">CAR LOAN DETAILS</div>
    <label>Car Value<input name="car_value" inputmode="text" placeholder="₹ car value"></label>
    <label>Car Loan Amount<input name="car_loan_amount" inputmode="text" placeholder="₹ loan amount"></label></div>
    <div class="form-subhead wide">TWO REFERENCES</div>
    <label>Reference 1 Name<input name="ref1_name" placeholder="Reference name"></label>
    <label>Reference 1 Mobile Number<input name="ref1_mobile" type="tel" inputmode="tel" placeholder="Mobile number"></label>
    <label>Reference 1 Salary<input name="ref1_salary" inputmode="text" placeholder="₹ salary"></label>
    <label>Reference 2 Name<input name="ref2_name" placeholder="Reference name"></label>
    <label>Reference 2 Mobile Number<input name="ref2_mobile" type="tel" inputmode="tel" placeholder="Mobile number"></label>
    <label>Reference 2 Salary<input name="ref2_salary" inputmode="text" placeholder="₹ salary"></label>'''
    fields = fields.replace("LOAN_TYPES", loan_types).replace("YES_NO", yes_no)
    return f'''<form class="enquiry-form"><div class="form-grid">{fields}</div><button class="button" type="submit">Continue to WhatsApp <span>↗</span></button><p class="form-note">Submit opens WhatsApp to +91 72908 78172 with all form details prepared. Review and tap Send. Share reference details only with their permission.</p></form>'''

def shell(title, description, main, route="/"):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#071b49"><meta name="description" content="{escape(description, quote=True)}"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}"><title>{escape(title)}</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="/styles.css"></head><body>{header()}<main>{main}</main>{footer()}<script src="/site.js"></script></body></html>'''

def inner_page(slug, data):
    image_src = f"/assets/{data['image']}"
    stats = ''.join(f'<div><b>{escape(a)}</b><span>{escape(b)}</span></div>' for a, b in data["stats"])
    blocks = ''.join(block_html(x) for x in data["blocks"])
    extra_form = '' if slug in ("apply-now", "contact") else f'<section class="apply-panel"><div><div class="block-kicker">TALK TO OUR TEAM</div><h2>Take the next step with clarity.</h2><p>Share your loan enquiry details. Lender eligibility and approval apply.</p><a class="button button-gold" href="tel:+917827854441">Call 782-785-4441 <span>↗</span></a></div>{form()}</section>'
    hero = f'''<section class="page-hero wrap"><div class="page-hero-copy"><div class="crumb"><a href="/">Home</a><span>/</span>{escape(data['nav'])}</div><div class="eyebrow"><i></i>{escape(data['eyebrow'])}</div><h1>{escape(data['h1'])}</h1><p>{escape(data['lead'])}</p><div class="hero-actions"><a class="button" href="/apply-now/">Make an enquiry <span>↗</span></a><a class="button button-outline" href="tel:+917827854441">Call our team</a></div></div><div class="page-hero-visual"><div class="visual-outline"></div><img src="{image_src}" alt="{escape(data['image_alt'], quote=True)}"><span class="visual-caption">MYLCPL.COM · DELHI NCR</span></div></section><div class="statbar"><div class="wrap">{stats}</div></div>'''
    main = hero + f'<div class="wrap page-content">{blocks}{extra_form}</div>'
    return shell(data["title"], data["description"], main, f"/{slug}/")

def home():
    service_cards = [("Personal Loan", "Explore personal loan assistance across different credit profiles.", "/personal-loan/", "01", "low-cibil-personal-loan.png"), ("Business Loan", "Funding enquiries for startups, shops and growing businesses.", "/business-loan/", "02", "business-mudra-loan.png"), ("Property Loan", "Residential and commercial property finance enquiries.", "/property-loan/", "03", "gpa-property-loan.png"), ("Car Loan", "Understand vehicle financing options and requirements.", "/car-loan/", "04", "business-mudra-loan.png"), ("Private Funding", "EMI-based funding enquiries with written lender terms.", "/private-funding/", "05", "private-funding-emi.png"), ("Loan Against Property", "GPA and property-backed funding, subject to lender valuation.", "/loan-against-property/", "06", "gpa-property-loan.png")]
    cards = ''.join(f'<a class="service-tile" href="{u}"><small>{n} / MYLCPL</small><i>↗</i><img class="service-tile-image" src="/assets/{img}" alt="" loading="lazy"><h3>{escape(t)}</h3><p>{escape(d)}</p><span>Explore solution <b>↗</b></span></a>' for t, d, u, n, img in service_cards)
    posters = ''.join(f'<button class="poster-slide" data-poster="/assets/{img}" aria-label="View {escape(label, quote=True)}"><img src="/assets/{img}" alt="{escape(label, quote=True)}" loading="lazy"><span>{escape(label)} <b>↗</b></span></button>' for label, img in [("Business & Mudra Loan", "business-mudra-loan.png"), ("Cheque-Based Private Funding", "private-funding.png"), ("Personal Loan Assistance", "low-cibil-personal-loan.png"), ("Private Funding on EMI", "private-funding-emi.png"), ("GPA Property Loan", "gpa-property-loan.png")])
    main = f'''<section class="home-hero wrap"><div class="home-copy"><div class="eyebrow"><i></i> LOAN ASSISTANCE · DELHI NCR</div><h1>Your financial dreams.<br><em>Our funding guidance.</em></h1><p>Personal loans, business funding, property finance and more—explore options that fit your goals with MYLCPL.com.</p><p class="fineprint">Funding options from ₹1 Lakh to ₹5 Crore, subject to eligibility, lender approval and applicable terms.</p><div class="hero-actions"><a class="button" href="/apply-now/">Apply for assistance <span>↗</span></a><a class="button button-outline" href="tel:+917827854441">Call 782-785-4441</a></div><div class="mini-proof"><b>Established 2016</b><span>Personal guidance for Delhi NCR</span></div></div><div class="home-visual"><div class="home-circle"></div><img src="/assets/low-cibil-personal-loan.png" alt="MYLCPL personal loan promotional poster" fetchpriority="high"><span>PERSONAL · BUSINESS · PROPERTY</span></div></section>
    <section class="intro-band"><div class="wrap intro-inner"><span class="block-kicker">A HELPFUL PLACE TO START</span><p>MYLCPL.com is a loan assistance and private funding enquiry brand helping people explore potential funding routes since 2016.</p><a href="/about-us/">Meet MYLCPL <b>↗</b></a></div></section>
    <section class="home-services wrap"><div class="section-head"><div><div class="eyebrow"><i></i> EXPLORE YOUR OPTIONS</div><h2>Support for what<br>you’re <em>building.</em></h2></div><p>Browse our funding assistance pages to learn about requirements, eligibility and next steps.</p></div><div class="service-tiles">{cards}<a class="service-tile more-tile" href="/cheque-based-loan/"><small>MORE OPTIONS / 07</small><i>↗</i><img class="service-tile-image" src="/assets/private-funding.png" alt="" loading="lazy"><h3>Cheque Based Loan</h3><p>Enquire about terms, repayment and lender requirements.</p><span>Understand the details <b>↗</b></span></a><a class="service-tile more-tile" href="/mudra-loan/"><small>SCHEME INFO / 08</small><i>↗</i><img class="service-tile-image" src="/assets/business-mudra-loan.png" alt="" loading="lazy"><h3>Mudra Loan</h3><p>Review advertised categories and verify current official rules.</p><span>Explore scheme information <b>↗</b></span></a></div></section>
    <section class="why-band"><div class="wrap why-inner"><div><div class="eyebrow light"><i></i> WHY MYLCPL</div><h2>Guidance that starts<br>with <em>listening.</em></h2><p>We help you understand where to begin, which details matter and what to confirm before making a decision.</p></div><div class="why-points"><article><b>01</b><span><strong>Multiple funding routes</strong><small>Explore options for personal and business needs.</small></span></article><article><b>02</b><span><strong>Support for different profiles</strong><small>Enquiries welcome; lender eligibility applies.</small></span></article><article><b>03</b><span><strong>Clear terms matter</strong><small>Review written rates, fees, EMI and tenure.</small></span></article></div></div></section>
    <section class="overview wrap"><div><div class="eyebrow"><i></i> FUNDING OVERVIEW</div><h2>Room for your<br><em>next big move.</em></h2><p>Promotional materials show general funding options from ₹1 Lakh to ₹5 Crore. Actual amounts and terms vary by product, lender, eligibility, security and documentation. MUDRA scheme categories are shown separately on the relevant page.</p><a class="text-link" href="/disclaimer/">Read the financial disclaimer <b>↗</b></a></div><div class="amount-box"><small>ADVERTISED FUNDING RANGE</small><div><b>₹1 Lakh</b><i></i><b>₹5Cr</b></div><span>Subject to eligibility and lender assessment</span></div></section>
    <section class="coverage"><div class="wrap coverage-inner"><span class="coverage-pin">⌖</span><div><div class="block-kicker">CURRENT SERVICE AREA</div><h2>Focused on <em>Delhi NCR.</em></h2><p>Our current loan assistance and funding enquiry services are intended for customers in Delhi NCR.</p></div><a class="button button-gold" href="/contact/">Contact our team <span>↗</span></a></div></section>
    <section class="home-posters wrap"><div class="section-head"><div><div class="eyebrow"><i></i> PROMOTIONAL GUIDES</div><h2>Explore the <em>details.</em></h2></div><div class="slider-controls"><button class="slide-prev" aria-label="Previous posters">←</button><button class="slide-next" aria-label="Next posters">→</button></div></div><div class="poster-track">{posters}</div><p class="fineprint">Promotional information is indicative. Products, amounts, rates and eligibility are subject to lender confirmation and applicable terms.</p></section>
    <section class="home-faq"><div class="wrap faq-preview"><div><div class="eyebrow"><i></i> QUICK ANSWERS</div><h2>A few things<br>to <em>know.</em></h2><p>Understand the basics before you enquire.</p><a href="/faq/" class="text-link">Visit all FAQs <b>↗</b></a></div><div class="faq-list"><details><summary>Does MYLCPL guarantee loan approval?<b>+</b></summary><p>No. Approval is decided by the lender after assessing eligibility, documents and repayment capacity.</p></details><details><summary>Is income verification required?<b>+</b></summary><p>Lenders may require income verification and supporting documents depending on the product.</p></details><details><summary>Is the advertised 1% monthly rate confirmed?<b>+</b></summary><p>No. It is indicative only. Request written terms showing rate, APR, EMI, tenure, fees and repayment conditions.</p></details></div></div></section>
    <section class="home-cta"><div class="wrap home-cta-inner"><div><div class="eyebrow light"><i></i> YOUR NEXT STEP</div><h2>Looking for financial<br><em>assistance?</em></h2><p>Tell us what you need or call the team directly.</p></div><div><a class="button button-gold" href="/apply-now/">Start an enquiry <span>↗</span></a><a class="cta-phone" href="tel:+917827854441">782-785-4441</a></div></div></section>'''
    return shell("MYLCPL.com | Loan Assistance & Private Funding in Delhi NCR", "Explore personal, business, property and private funding assistance from MYLCPL.com, serving Delhi NCR since 2016. Funding is subject to eligibility and lender approval.", main)

def main():
    (ROOT / "index.html").write_text(home(), encoding="utf-8")
    for slug, data in PAGES.items():
        directory = ROOT / slug
        directory.mkdir(parents=True, exist_ok=True)
        doc = inner_page(slug, data)
        if slug == "apply-now":
            marker = '<div class="wrap page-content">'
            doc = doc.replace(marker, marker + '<section class="apply-page-form"><div class="block-kicker">LOAN ENQUIRY</div><h2>Share your enquiry details.</h2><p>Submit opens WhatsApp with your information prepared for our team.</p>' + form() + '</section>')
        if slug == "contact":
            marker = '<div class="wrap page-content">'
            doc = doc.replace(marker, marker + '<section class="apply-page-form"><div class="block-kicker">CONTACT ENQUIRY</div><h2>How can we help?</h2>' + form() + '</section>')
        (directory / "index.html").write_text(doc, encoding="utf-8")

if __name__ == "__main__":
    main()
