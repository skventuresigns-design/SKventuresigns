import re, sys, os

FORMSPARK_ID = os.environ.get("FORMSPARK_ID", "RLZsnyrXI")

p = "Contact.html"
s = open(p, encoding="utf-8").read()

# 1. extra CSS for selects and date inputs
css_anchor = "        #form-status { display: none;"
assert s.count(css_anchor) == 1
extra_css = """        select.input-text-single, input[type="date"].input-text-single {
            height: auto;
            min-height: 38px;
            padding: 8px;
            line-height: normal;
        }
        input[type="date"].input-text-single { height: var(--field-box-height); }
        .booking-cta { margin-top: 50px; }

"""
s = s.replace(css_anchor, extra_css + css_anchor)

# 2. replace the form
start = s.index('<form id="contact-scott-form"')
end = s.index('</form>', start) + len('</form>')
new_form = f'''<form id="contact-scott-form" action="https://submit-form.com/{FORMSPARK_ID}" method="POST">
                        <input type="checkbox" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">
                        <div class="form-field-group">
                            <label class="field-label" for="cf-name">Your Name</label>
                            <input type="text" id="cf-name" name="name" class="input-text-single" autocomplete="name" required>
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-email">Your Email</label>
                            <input type="email" id="cf-email" name="email" class="input-text-single" autocomplete="email" required>
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-phone">Phone Number</label>
                            <input type="tel" id="cf-phone" name="phone" class="input-text-single" autocomplete="tel" required>
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-service">What are you looking for?</label>
                            <select id="cf-service" name="service" class="input-text-single" required>
                                <option value="">Choose one...</option>
                                <option>Digital billboard advertising</option>
                                <option>Mobile digital sign trailer rental</option>
                                <option>Event or festival advertising</option>
                                <option>Effingham County Fair advertising</option>
                                <option>Buy an LED sign (indoor or outdoor)</option>
                                <option>Sign repair or maintenance</option>
                                <option>Computer or IT services</option>
                                <option>Something else</option>
                            </select>
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-date">Event or display date (optional)</label>
                            <input type="date" id="cf-date" name="event_date" class="input-text-single">
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-location">Event or display city (optional)</label>
                            <input type="text" id="cf-location" name="location" class="input-text-single" placeholder="City or town">
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-source">How did you hear about us?</label>
                            <select id="cf-source" name="lead_source" class="input-text-single">
                                <option value="">Choose one...</option>
                                <option>Google search</option>
                                <option>Facebook</option>
                                <option>Referral from a friend or client</option>
                                <option>Saw one of our digital signs</option>
                                <option>Drove past our office</option>
                                <option>Chamber or community event</option>
                                <option>Other</option>
                            </select>
                        </div>
                        <div class="form-field-group">
                            <label class="field-label" for="cf-message">Your message (optional)</label>
                            <textarea id="cf-message" name="message" class="input-text-msg"></textarea>
                        </div>
                        <input type="submit" id="submit-btn" class="btn-submit-contact" value="Submit">
                        <div id="form-status" role="status" aria-live="polite"></div>
                    </form>'''
s = s[:start] + new_form + s[end:]

# 3. replace the JS submit handler (Formspree -> Formspark)
h_start_marker = "            // Contact Form Spree Handler Logic Integration"
h_end_marker = "            const cookies = document.cookie.split('; ')"
hs = s.index(h_start_marker)
he = s.index(h_end_marker)
new_handler = '''            // Contact Form Handler: Formspark
            const contactForm = document.getElementById('contact-scott-form');
            const status = document.getElementById('form-status');
            const btn = document.getElementById('submit-btn');

            function showFormStatus(message, ok) {
                status.innerText = message;
                status.style.display = "block";
                status.style.background = ok ? "#28a745" : "#dc3545";
                status.style.color = "white";
            }

            if (contactForm) {
                contactForm.addEventListener('submit', async function(ev) {
                    ev.preventDefault();
                    btn.disabled = true;
                    btn.value = "SENDING...";
                    const formData = new FormData(contactForm);
                    const body = {};
                    formData.forEach((value, key) => { body[key] = value; });

                    try {
                        const res = await fetch(contactForm.action, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
                            body: JSON.stringify(body)
                        });
                        if (res.ok) {
                            showFormStatus("SENT SUCCESSFULLY! SCOTT WILL REACH OUT.", true);
                            contactForm.reset();
                        } else {
                            showFormStatus("SOMETHING WENT WRONG. PLEASE CALL 844-907-4450.", false);
                        }
                    } catch (e) {
                        showFormStatus("NETWORK ERROR. PLEASE CALL 844-907-4450.", false);
                    }
                    btn.value = "Submit";
                    btn.disabled = false;
                });
            }

'''
s = s[:hs] + new_handler + s[he:]

# 4. move the booking CTA box down, below the narrative section (near the form)
b_start = s.index('        <!-- Appointment Booking CTA -->')
b_end = s.index('        <!-- Precision Narrative Section')
booking_block = s[b_start:b_end]
s = s[:b_start] + s[b_end:]
main_end = s.index('    </main>')
s = s[:main_end] + booking_block.rstrip() + '\n\n' + s[main_end:]

open(p, "w", encoding="utf-8").write(s)
print("contact form replaced with Formspark; booking box moved below the form")
