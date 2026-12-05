"""Text message terms and conditions: the terms of the practice's text messages, which ChiroTouch
sends and receives for the office.

Phone carriers approve a business's texting only if it has public links to a privacy policy and
to terms like these, and their reviewers read both pages. The terms have to give the program's
name and what it sends, how often, that message and data rates may apply, how to stop the texts
(in bold) and how to get help, that carriers aren't liable for delayed or undelivered messages,
and a link to the privacy policy.

Every statement here must stay true of the texts as the office sends them. Today that is
appointment reminders and confirmations, and replies to patients who text first, with no
promotional texts. Sending anything else, such as specials or newsletters, needs its own
agreement from patients, new terms here and a new texting registration. The privacy policy's
"Text messages" section (privacy.py) describes the same texts: keep the two in step, and update
both LAST_UPDATED dates.
"""
from ..helpers import esc, page_href
from ..layout import V, page, page_hero
from . import privacy, privacy_notice

FILENAME = 'terms.html'
LAST_UPDATED = 'December 2026'
# The program's name. The texting registration in ChiroTouch should use the same name.
PROGRAM = 'Lifepointe Patient Texts'


def render(site):
    p = site.practice
    name = esc(p.name)
    tel = esc('tel:' + p.phone.tel)
    phone = esc(p.phone.display)
    email = esc(p.email)
    email_link = esc('mailto:' + p.email)
    privacy_texts_link = esc(page_href(privacy.FILENAME) + '#text-messages')
    notice_link = esc(page_href(privacy_notice.FILENAME))

    body = page_hero('Text messages', 'Text message terms and conditions',
                     'We text patients appointment reminders and confirmations, and we answer texts you send '
                     'us. These terms explain what to expect, and how to stop the texts at any time.',
                     f'Last updated {LAST_UPDATED}') + f'''
<div class="rail-wrap">

<section class="section" aria-labelledby="program-h">
  {V}
  <div class="wrap">
    <span class="eyebrow">Our texts</span>
    <h2 id="program-h" class="display-2">{esc(PROGRAM)}</h2>
    <div class="measure mt-15">
      <p>These terms cover {esc(PROGRAM)}, the text messages from {name} (legal name {esc(p.legal_name)}), called &ldquo;we&rdquo; or &ldquo;us&rdquo; here. By agreeing to get texts from us, or by texting us first, you agree to these terms.</p>

      <h3 class="display-3 mt-2">What we send</h3>
      <ul class="list-tight">
        <li>Reminders of your upcoming appointments</li>
        <li>Appointment confirmations</li>
        <li>Answers when you text us a question</li>
      </ul>
      <p>We don&rsquo;t send advertising or promotional texts.</p>

      <h3 class="display-3 mt-2">Who gets them</h3>
      <p>We send appointment texts only to patients who have given us their mobile number and agreed to get texts from us. If you text us first, we&rsquo;ll answer by text. You don&rsquo;t have to agree to texts to be our patient or to book a visit.</p>

      <h3 class="display-3 mt-2">How often</h3>
      <p>Message frequency varies. It depends on how many appointments you have and how often you text us.</p>

      <h3 class="display-3 mt-2">Cost</h3>
      <p>Message and data rates may apply. We don&rsquo;t charge for our texts, but your mobile carrier&rsquo;s usual rates for texts and data apply.</p>

      <h3 class="display-3 mt-2">Delivery</h3>
      <p>Carriers are not liable for delayed or undelivered messages. If your mobile number changes, please tell us, so our texts don&rsquo;t go to someone else.</p>
    </div>
  </div>
</section>

<section class="section section--card" aria-labelledby="stop-h">
  {V}
  <div class="wrap">
    <span class="eyebrow">Stop or get help</span>
    <h2 id="stop-h" class="display-2">How to stop texts or get help</h2>
    <div class="measure mt-15">
      <p><strong>To stop getting texts, reply STOP to any text from us.</strong> We&rsquo;ll send one last text to confirm, and then no more. You can also ask us to stop by calling, emailing, or telling our front desk. Stopping texts doesn&rsquo;t cancel your appointments.</p>
      <p>If you change your mind later, call us and we&rsquo;ll help you start getting texts again.</p>
      <p>For help, reply HELP to any text from us, or contact us:</p>
      <ul class="list-tight">
        <li>Call <a href="{tel}">{phone}</a></li>
        <li>Email <a href="{email_link}">{email}</a></li>
        <li>Write to {name}, {esc(p.address)}</li>
      </ul>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="privacy-h">
  {V}
  <div class="wrap">
    <span class="eyebrow">Your privacy</span>
    <h2 id="privacy-h" class="display-2">Your privacy</h2>
    <div class="measure mt-15">
      <p>We don&rsquo;t share your mobile number or your agreement to get texts with anyone else for marketing or promotional purposes. The <a href="{privacy_texts_link}">text messages section of our privacy policy</a> explains how we handle them, and our <a href="{notice_link}">Notice of Privacy Practices</a> covers your medical information.</p>
      <p>Text messages aren&rsquo;t a fully secure way to send health information. Please don&rsquo;t text us details about your health; call us instead.</p>

      <h3 class="display-3 mt-2">Changes to these terms</h3>
      <p>If we change these terms, we&rsquo;ll update this page and the &ldquo;Last updated&rdquo; date at the top.</p>
    </div>
  </div>
</section>

</div>'''

    return page(site, FILENAME,
                f'Text Message Terms and Conditions | {p.name}',
                f'The terms of {PROGRAM}: appointment reminders and confirmations, and answers to your texts. '
                f'Message frequency varies. Message and data rates may apply. Reply STOP to stop, HELP for help.',
                body)
