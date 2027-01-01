# Fills in the Visit page with Rachel's answers of Jan 1, 2027 (all marked as plans). Run once.
import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "visit.html"
s = p.read_text()
old_open = '''    <h2>We're not open yet</h2>
    <p>Dark Holler is being built now. Hours and tickets will be posted here when we have an opening date.</p>
  </section>
'''
new_open = '''    <h2>Opening in 2027</h2>
    <p>Dark Holler is being built now. We hope to open in spring or summer 2027.</p>
    <p class="note">Everything on this page is our plan so far. Some of it may change, so check back before you come.</p>
  </section>
  <section class="sec">
    <h2>Hours</h2>
    <ul class="places">
      <li><b>Summer</b><span>Tuesday through Sunday, 11 am to 7 pm.</span></li>
      <li><b>Winter</b><span>Shorter hours, likely Thursday through Sunday.</span></li>
    </ul>
    <p class="note" style="margin-top:12px">Hours are not final yet.</p>
  </section>
  <section class="sec">
    <h2>Tickets</h2>
    <ul class="places">
      <li><b>Adults</b><span>$15</span></li>
      <li><b>Ages 4 to 17</b><span>$12.50</span></li>
      <li><b>Ages 3 and under</b><span>Free</span></li>
      <li><b>The Pepperoni Roll Museum</b><span>Free for everyone. No ticket needed.</span></li>
    </ul>
    <p class="note" style="margin-top:12px">Prices are not final yet.</p>
  </section>
  <section class="sec">
    <h2>How scary is it?</h2>
    <p>No jump scares. No actors. Nothing grabs you.</p>
    <p>The rooms are dark, with moody lighting, and some of the stories are creepy. Some are sad and true.</p>
    <p>All ages are welcome. There is a lot to read, so very young children may get less out of it.</p>
    <p>Plan on about two hours.</p>
  </section>
  <section class="sec">
    <h2>Good to know</h2>
    <ul class="places">
      <li><b>Parking</b><span>Plenty, right at the building.</span></li>
      <li><b>Wheelchairs</b><span>We are still working out wheelchair access. We will post the details here before we open.</span></li>
      <li><b>Schools and bus groups</b><span>Please call ahead. Our phone number is coming soon.</span></li>
      <li><b>Phone and email</b><span>Coming soon.</span></li>
    </ul>
  </section>
'''
old_todo = '''  <section class="sec">
    <h2>Still to fill in</h2>
    <div class="todo"><b>Hours and season.</b> Not decided.</div>
    <div class="todo"><b>Tickets and prices.</b> Not decided.</div>
    <div class="todo"><b>How scary is it, and what ages is it for?</b> To write.</div>
    <div class="todo"><b>Parking, wheelchair access, groups.</b> To write.</div>
    <div class="todo"><b>Phone and email.</b> To add.</div>
  </section>
'''
assert s.count(old_open) == 1 and s.count(old_todo) == 1
p.write_text(s.replace(old_open, new_open).replace(old_todo, ""))
print("ok")
