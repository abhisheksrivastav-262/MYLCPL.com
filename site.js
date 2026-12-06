const nav = document.querySelector('#main-nav');
const menuButton = document.querySelector('.menu-toggle');
const WHATSAPP_NUMBER = '917290878172';
if (menuButton && nav) {
  menuButton.addEventListener('click', () => {
    const open = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!open));
    menuButton.setAttribute('aria-label', open ? 'Open navigation' : 'Close navigation');
    nav.classList.toggle('open', !open);
  });
  nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
    nav.classList.remove('open');
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.setAttribute('aria-label', 'Open navigation');
  }));
}

function attachForm(form) {
  const loanType = form.elements.namedItem('loan_type');
  if (loanType) {
    const updateConditionalFields = () => form.querySelectorAll('.form-conditional').forEach(section => {
      section.hidden = section.dataset.loan !== loanType.value;
      if (section.hidden) section.querySelectorAll('input').forEach(input => { input.value = ''; });
    });
    loanType.addEventListener('change', updateConditionalFields);
    updateConditionalFields();
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const value = name => form.elements.namedItem(name)?.value?.trim() || '—';
    const money = name => value(name) === '—' ? '—' : `₹${value(name).replace(/^₹\s*/, '')}`;
    const message = [
      '*🏦 PRIVATE FUNDING | LOAN ENQUIRY*',
      '',
      'कृपया नीचे दी गई जानकारी साझा करें, ताकि हम आपकी प्रोफाइल को बेहतर समझ सकें और आपके लोन के लिए आवश्यक डॉक्यूमेंट्स की जानकारी दे सकें। 👍',
      '',
      `*1️⃣ Loan Type:* ${value('loan_type')}`,
      `*2️⃣ Name:* ${value('name')}`,
      `*3️⃣ Mobile Number:* ${value('phone')}`,
      `*4️⃣ Gender:* ${value('gender')}`,
      `*5️⃣ Business:* ${value('business')}`,
      `*Turnover:* ${money('turnover')}`,
      `*Nature of Business:* ${value('nature_business')}`,
      `*6️⃣ Job:* ${value('job')}`,
      `*Monthly Salary:* ${money('monthly_salary')}`,
      `*Job Profile:* ${value('job_profile')}`,
      `*7️⃣ Other Family Income:* ${money('family_income')}`,
      `*8️⃣ Required Loan Amount:* ${money('loan_amount')}`,
      `*9️⃣ Location:* ${value('location')}`,
      `*🔟 Age:* ${value('age')}`,
      `*1️⃣1️⃣ Own House:* ${value('own_house')}`,
      '',
      '*🏠 Note :- Property Loan लेने के लिए:*',
      `*Property वैल्यू बताये :* ${money('property_value')}`,
      `और लोन अमाउंट ${money('property_loan_amount')}`,
      '',
      '*Note :- Car Loan लेने के लिए:*',
      `*Car वैल्यू बताये :* ${money('car_value')}`,
      `*और लोन अमाउंट :* ${money('car_loan_amount')}`,
      '',
      '*2 References:*',
      `*Reference 1 Name:* ${value('ref1_name')}`,
      `*Reference 1 Mobile Number:* ${value('ref1_mobile')}`,
      `*Reference 1 Salary:* ${money('ref1_salary')}`,
      `*Reference 2 Name:* ${value('ref2_name')}`,
      `*Reference 2 Mobile Number:* ${value('ref2_mobile')}`,
      `*Reference 2 Salary:* ${money('ref2_salary')}`,
      '',
      '*MYLCPL.com*'
    ].join('\n');
    const whatsappUrl = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;
    const whatsappTab = window.open(whatsappUrl, '_blank');
    if (whatsappTab) whatsappTab.opener = null;
    else window.location.assign(whatsappUrl);
    const success = document.createElement('div');
    success.className = 'form-success';
    success.innerHTML = '<h3>WhatsApp is ready.</h3><p>Your enquiry details are prefilled for +91 72908 78172. Review the message and tap Send in WhatsApp to share it with our team.</p><a class="button" href="tel:+917827854441">Call 782-785-4441 <span>↗</span></a>';
    form.replaceWith(success);
  });
}
document.querySelectorAll('.enquiry-form').forEach(attachForm);

function enquiryFormMarkup() {
  return `<form class="enquiry-form"><div class="form-grid">
    <div class="form-subhead wide">APPLICANT DETAILS</div>
    <label>Loan Type<select name="loan_type" required><option value="" selected disabled>Select loan type</option><option>Personal Loan</option><option>Business Loan</option><option>Property Loan</option><option>Car Loan</option></select></label>
    <label>Name<input name="name" required autocomplete="name" placeholder="Full name"></label>
    <label>Mobile Number<input name="phone" type="tel" inputmode="numeric" pattern="[6-9][0-9]{9}" required autocomplete="tel" placeholder="10-digit mobile number"></label>
    <label>Gender<select name="gender" required><option value="" selected disabled>Select</option><option>Male</option><option>Female</option></select></label>
    <label>Location<input name="location" required placeholder="City / area"></label>
    <label>Age<input name="age" type="number" min="18" max="100" required placeholder="Your age"></label>
    <label>Own House<select name="own_house" required><option value="" selected disabled>Select</option><option>Yes</option><option>No</option></select></label>
    <label>Required Loan Amount<input name="loan_amount" required placeholder="₹ amount"></label>
    <div class="form-conditional" data-loan="Business Loan" hidden><div class="form-subhead wide">BUSINESS DETAILS</div>
    <label>Business<input name="business" placeholder="Business name"></label>
    <label>Turnover<input name="turnover" placeholder="₹ annual turnover"></label>
    <label class="wide">Nature of Business<input name="nature_business" placeholder="Business activity"></label></div>
    <div class="form-subhead wide">JOB DETAILS (IF APPLICABLE)</div>
    <label>Job<input name="job" placeholder="Company / employer"></label>
    <label>Monthly Salary<input name="monthly_salary" placeholder="₹ monthly salary"></label>
    <label class="wide">Job Profile<input name="job_profile" placeholder="Role / designation"></label>
    <label>Other Family Income<input name="family_income" placeholder="₹ monthly income"></label>
    <div class="form-conditional" data-loan="Property Loan" hidden><div class="form-subhead wide">PROPERTY LOAN DETAILS</div>
    <label>Property Value<input name="property_value" placeholder="₹ property value"></label>
    <label>Property Loan Amount<input name="property_loan_amount" placeholder="₹ loan amount"></label></div>
    <div class="form-conditional" data-loan="Car Loan" hidden><div class="form-subhead wide">CAR LOAN DETAILS</div>
    <label>Car Value<input name="car_value" placeholder="₹ car value"></label>
    <label>Car Loan Amount<input name="car_loan_amount" placeholder="₹ loan amount"></label></div>
    <div class="form-subhead wide">TWO REFERENCES</div>
    <label>Reference 1 Name<input name="ref1_name" placeholder="Reference name"></label>
    <label>Reference 1 Mobile Number<input name="ref1_mobile" type="tel" inputmode="tel" placeholder="Mobile number"></label>
    <label>Reference 1 Salary<input name="ref1_salary" placeholder="₹ salary"></label>
    <label>Reference 2 Name<input name="ref2_name" placeholder="Reference name"></label>
    <label>Reference 2 Mobile Number<input name="ref2_mobile" type="tel" inputmode="tel" placeholder="Mobile number"></label>
    <label>Reference 2 Salary<input name="ref2_salary" placeholder="₹ salary"></label>
  </div><button class="button" type="submit">Continue to WhatsApp <span>↗</span></button><p class="form-note">Submit opens WhatsApp to +91 72908 78172 with all details prepared. Review and tap Send. Share reference details only with their permission.</p></form>`;
}

// Show the enquiry form on the first page visit in this browser tab.
if (!sessionStorage.getItem('mylcpl-enquiry-seen')) {
  const modal = document.createElement('div');
  modal.className = 'modal';
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');
  modal.setAttribute('aria-label', 'Loan enquiry form');
  modal.innerHTML = `<div class="modal-card"><button type="button" aria-label="Close enquiry form">×</button><div class="block-kicker">🏦 PRIVATE FUNDING | LOAN ENQUIRY</div><h2>Loan enquiry form</h2><p>कृपया नीचे दी गई जानकारी साझा करें, ताकि हम आपकी प्रोफाइल को बेहतर समझ सकें और आपके लोन के लिए आवश्यक डॉक्यूमेंट्स की जानकारी दे सकें। 👍</p>${enquiryFormMarkup()}</div>`;
  document.body.append(modal);
  attachForm(modal.querySelector('form'));
  const close = () => { modal.classList.remove('open'); document.body.style.overflow = ''; };
  modal.querySelector('.modal-card>button').addEventListener('click', close);
  modal.addEventListener('click', event => { if (event.target === modal) close(); });
  window.setTimeout(() => { modal.classList.add('open'); document.body.style.overflow = 'hidden'; sessionStorage.setItem('mylcpl-enquiry-seen', '1'); }, 700);
  document.addEventListener('keydown', event => { if (event.key === 'Escape') close(); });
}

const track = document.querySelector('.poster-track');
if (track) {
  document.querySelector('.slide-prev')?.addEventListener('click', () => track.scrollBy({left: -track.clientWidth, behavior: 'smooth'}));
  document.querySelector('.slide-next')?.addEventListener('click', () => track.scrollBy({left: track.clientWidth, behavior: 'smooth'}));
  const lightbox = document.createElement('div');
  lightbox.className = 'lightbox';
  lightbox.innerHTML = '<button type="button" aria-label="Close poster">×</button><img src="/assets/business-mudra-loan.png" alt="MYLCPL promotional poster">';
  document.body.append(lightbox);
  const close = () => lightbox.classList.remove('open');
  lightbox.querySelector('button').addEventListener('click', close);
  lightbox.addEventListener('click', event => { if (event.target === lightbox) close(); });
  track.querySelectorAll('.poster-slide').forEach(button => button.addEventListener('click', () => {
    const image = lightbox.querySelector('img');
    image.src = button.dataset.poster;
    image.alt = button.querySelector('img').alt;
    lightbox.classList.add('open');
  }));
  document.addEventListener('keydown', event => { if (event.key === 'Escape') close(); });
}
