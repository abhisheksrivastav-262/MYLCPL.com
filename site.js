const nav = document.querySelector('#main-nav');
const menuButton = document.querySelector('.menu-toggle');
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
    const success = document.createElement('div');
    success.className = 'form-success';
    success.innerHTML = '<h3>Your details are ready.</h3><p>This site does not send enquiries yet. Call our team to share your request.</p><a class="button" href="tel:+917827854441">Call 782-785-4441 <span>↗</span></a>';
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
  modal.innerHTML = '<div class="modal-card"><button type="button" aria-label="Close enquiry form">×</button><div class="block-kicker">A GOOD PLACE TO START</div><h2>Tell us what you need.</h2><p>Share a few basic details and call our team to discuss your options.</p><form class="enquiry-form"><div class="form-grid"><label>Full name<input name="name" required autocomplete="name" placeholder="Your name"></label><label>Mobile number<input name="phone" type="tel" inputmode="numeric" pattern="[6-9][0-9]{9}" required autocomplete="tel" placeholder="10-digit mobile number"></label><label class="wide">Funding option<select name="loan" required><option value="" selected disabled>Select an option</option><option>Personal Loan</option><option>Business Loan</option><option>Car Loan</option><option>Property Loan</option><option>Loan Against Property</option><option>Private Funding</option><option>Cheque Based Loan</option><option>Mudra Loan</option><option>Other</option></select></label><label class="wide">How can we help? <small>Optional</small><textarea name="message" rows="2" placeholder="Briefly describe what you need"></textarea></label></div><button class="button" type="submit">Continue <span>↗</span></button><p class="form-note">Do not include Aadhaar, PAN, OTPs, passwords or sensitive documents.</p></form></div>';
  document.body.append(modal);
  const close = () => { modal.classList.remove('open'); document.body.style.overflow = ''; };
  modal.querySelector('.modal-card>button').addEventListener('click', close);
  modal.addEventListener('click', event => { if (event.target === modal) close(); });
  modal.querySelector('form').addEventListener('submit', event => {
    event.preventDefault();
    const form = event.currentTarget;
    if (!form.reportValidity()) return;
    form.outerHTML = '<div class="form-success"><h3>Your details are ready.</h3><p>This site does not send enquiries yet. Call our team to share your request.</p><a class="button" href="tel:+917827854441">Call 782-785-4441 <span>↗</span></a></div>';
  });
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
