# Publishing checklist

Run through this before every push to `main`. The site is public the moment GitHub Pages rebuilds (about a minute).

## 1. Confidentiality (Cisco, silicon vendors, past employers)

Keep each case study at the level of detail on your resume, or less.

- [ ] No program names, codenames, board names, part numbers or supplier names that aren't already public.
- [ ] No vendor documents, document numbers, pass/fail limits or margining-tool output formats copied from NDA material.
- [ ] No real measurement data, screenshots, logs or plots from work. Plots on this site come from your own hardware, public reference data or synthetic data.
- [ ] No internal hostnames, IP addresses, URLs, ticket or bug IDs, serial numbers.
- [ ] No names of colleagues, managers or vendor contacts.
- [ ] Numbers you cite (for example "worst-edge read margin up 50%") are ones you are comfortable explaining in detail and have already shared publicly.
- [ ] If unsure, generalize ("a silicon vendor's server platform") or leave it out. Check your employee agreement before publishing anything new about current work.

## 2. Personal details

- [ ] Resume PDFs in `assets/pdf/` have no phone number or home address.
- [ ] `_data/profile.yml`: the email address in `links.email` is one you are happy to have scraped.

## 3. Quality

- [ ] Preview locally (`bundle exec jekyll serve`, see README.md step 3) and click through every page you changed.
- [ ] Open TODO boxes are expected in preview, but check the sentences around them read complete without them, because TODO boxes are hidden on the live site.
- [ ] List what is still open: `grep -rn "todo.html" _work _projects _posts about index.html`
- [ ] Spelling check on new text.
- [ ] Phone check: open the page on your phone after it goes live.
