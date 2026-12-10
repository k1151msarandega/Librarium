# Portfolio: open items

Structure now: Home (bio, parallax quote, highlights) and Eruca, with four sections: Research & Publications, Professional Experience, Builds & Hackathons, Scientific Engagement. The dated archive is /record/ (linked from Home and the section pages, not the menu). Urban Bush Woman is left out for now.

Add an entry: copy any folder in content/<section>/ . Front matter fields: title, date (sort order), org, role, period, advisor, summary, skills, tags, entry_links.

To confirm
- IPT: 2024 USA ranked 6th and reached the semifinals (ipt.science results); 2025 12th of 18. The 2023 and 2024 "silver" results are the national US IPT round, from your word; add a source link if you have one. Your certificate reads "to acknowledge their help and contribution to the team's participation", so the site says "member of Team USA", not "competitor".
- The Impact 50 graphic (record/impact-50-2026) says "Two-time Physics Olympian". That is the consortium's wording, shown as their graphic. Ask them to correct it, or remove the figure.
- Quantum Nhodo: project story, a picture, and what the code does.
- Springer paper: full author list and exact date (date is a placeholder).
- Spin qubit tuning, Quantum + Chips: skills inferred from the pages; edit freely.
- Auto-MOKE: link to the Gaussian splat scene (not on the site yet).
- Download CV: add when the new CV exists (button goes in content/_index.md, resume-biography-3).
- Home "Highlights": set `featured: true` in an entry to show it.
- Images not placed (no clear home): foam cups with straws (3eecacfe), copper-clad bar in holder (c44f82e8), two women outside a fence (5b87050f), portrait photos (5bbbd1ea / b665e467), INOV and QuantrolOx logos.

Site setup
- baseURL in config/_default/hugo.yaml (currently https://example.com/). Set to https://kmusara.com/ once DNS is ready: 4 A records (185.199.108.153 to 185.199.111.153) and a www CNAME.
- Hugo Blox footer line ("Made with Hugo Blox") cannot be hidden by `hide_attribution` without a paid licence key (HUGO_BLOX_LICENSE). The code is MIT, so removing it by overriding layouts/_partials/site_footer.html is permitted, but the template asks you not to. Decision pending.
- Memberships (IEEE, APS, Wildcat Mentor Society) not yet on the site.
