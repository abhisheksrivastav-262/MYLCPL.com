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
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const fieldLabels = {
      name: 'Full Name', phone: 'Mobile Number', email: 'Email Address', city: 'City',
      employment: 'Employment Type', loan: 'Funding Option', amount: 'Required Amount',
      income: 'Monthly Income', cibil: 'CIBIL Score Range', property: 'Property Ownership',
      message: 'Additional Message'
    };
    const details = [...new FormData(form).entries()]
      .filter(([, value]) => String(value).trim())
      .map(([key, value]) => `${fieldLabels[key] || key}: ${String(value).trim()}`);
    const message = ['New MYLCPL.com loan enquiry', '', ...details].join('\n');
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

// Show the enquiry form on the first page visit in this browser tab.
if (!sessionStorage.getItem('mylcpl-enquiry-seen')) {
  const modal = document.createElement('div');
  modal.className = 'modal';
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');
  modal.setAttribute('aria-label', 'Loan enquiry form');
  modal.innerHTML = '<div class="modal-card"><button type="button" aria-label="Close enquiry form">×</button><div class="block-kicker">A GOOD PLACE TO START</div><h2>Tell us what you need.</h2><p>Share your enquiry details. Submit opens WhatsApp to +91 72908 78172.</p><form class="enquiry-form"><div class="form-grid"><label>Full name<input name="name" required autocomplete="name" placeholder="Your name"></label><label>Mobile number<input name="phone" type="tel" inputmode="numeric" pattern="[6-9][0-9]{9}" required autocomplete="tel" placeholder="10-digit mobile number"></label><label>Email address<input name="email" type="email" autocomplete="email" placeholder="name@example.com"></label><label>City<input name="city" required autocomplete="address-level2" placeholder="Your city"></label><label>Employment type<select name="employment" required><option value="" selected disabled>Select type</option><option>Salaried</option><option>Self-employed</option><option>Business owner</option><option>Other</option></select></label><label>Funding option<select name="loan" required><option value="" selected disabled>Select an option</option><option>Personal Loan</option><option>Business Loan</option><option>Car Loan</option><option>Property Loan</option><option>Loan Against Property</option><option>Private Funding</option><option>Cheque Based Loan</option><option>Mudra Loan</option><option>Other</option></select></label><label>Required amount<input name="amount" placeholder="e.g. ₹5,00,000"></label><label>Monthly income<input name="income" placeholder="Optional"></label><label>CIBIL score range <small>Optional</small><select name="cibil"><option value="" selected>Prefer not to say</option><option>Below 600</option><option>600–649</option><option>650–699</option><option>700–749</option><option>750+</option><option>Not sure</option></select></label><label>Property ownership<select name="property"><option value="" selected>Select if applicable</option><option>Yes</option><option>No</option><option>Not applicable</option></select></label><label class="wide">Additional message <small>Optional</small><textarea name="message" rows="2" placeholder="Briefly describe your requirement"></textarea></label></div><button class="button" type="submit">Continue to WhatsApp <span>↗</span></button><p class="form-note">Submit opens WhatsApp with these details prepared. Review and tap Send. Do not include Aadhaar, PAN, OTPs, bank passwords or sensitive documents.</p></form></div>';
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
