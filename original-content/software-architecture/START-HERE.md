# Software Architecture [4051] — KNTU Study Hub

**Course:** معماری نرم‌افزار [4051], Khajeh Nasir al-Din Tusi University  
**Moodle course:** <https://vc.kntu.ac.ir/course/view.php?id=301>  
**Organized:** 2026-11-18, using the supplied saved page and page source.

## Inventory status

| Section | Listed on saved page | Present locally | Missing |
|---|---:|---:|---:|
| Course slides | 26 | 26 | 0 |
| Reference books | 9 | 9 | 0 |
| Exams and supplied answers | 11 | 11 | 0 |
| **Total** | **46** | **46** | **0** |

- **No downloads were needed:** every resource listed in the supplied snapshot has exactly one local counterpart.
- All 46 files have distinct SHA-256 hashes; there are no accidental duplicate copies.
- Total resource size: **256,001,566 bytes** (about **244.1 MiB**).
- This is a snapshot audit, not a live-course audit. The server redirects unauthenticated requests to its login page, so additions made after the saved page could not be checked.
- Verification is structural: PDF headers/EOF markers, PPTX archive CRCs and required presentation parts, and the DJVU signature passed. The documents were not rendered or checked page by page.

See [course-manifest.csv](<99 - Source/course-manifest.csv>) for original filenames, cleaned paths, Moodle IDs/URLs, file sizes, slide counts, hashes, and validation results.

## Folder guide

- **`01 - Slides/`** — lecture material, numbered **01–26 in the course page's order**.
- **`02 - References/`** — books, numbered **01–09 in the course page's order**; use the reading priorities below rather than reading every book cover to cover.
- **`03 - Exams/`** — seven exams plus four supplied answer/diagram files. Persian term codes were normalized: `961 → 1396-1`, `971 → 1397-1`, …, `4021 → 1402-1`.
- **`99 - Source/`** — the untouched saved HTML, its asset folder, view-source copy, audit manifest, and the one-time organization script.

## Efficient graduate-study workflow

Use **one substantial system** as a running case study throughout the course—for example, a high-traffic booking, payment, IoT, or learning platform. Do not merely summarize slides; repeatedly redesign that system as new concerns are introduced.

For each study session:

1. **Preview:** scan the slides and write three questions you expect the material to answer.
2. **Read selectively:** use SAiP 4e as the spine and consult other books only for the current problem.
3. **Retrieve:** close the material and reproduce the main models, tactics, and trade-offs from memory.
4. **Apply:** add one concrete artifact to your case study; record rejected alternatives, not just the final choice.
5. **Review:** revisit difficult items after roughly 1, 3, and 7 days. Keep an error log keyed by concept rather than rereading everything.

For every quality attribute, practice writing a complete scenario: **source, stimulus, environment, artifact, response, and response measure**. Then connect it to tactics, patterns, measurable results, and costs.

## Recommended 10-session sequence

The filenames preserve Moodle order; this sequence adds practical outputs and groups the material into a manageable study procedure.

| Session | Material | Required output before moving on |
|---:|---|---|
| **1 — Foundations** | Slides **01–03**; skim SAiP 4e and *Just Enough Software Architecture* | One-page concept map; chosen case study; initial drivers, stakeholders, and context diagram |
| **2 — Quality-attribute basics** | Slides **04–06**: quality attributes, availability, deployability | Three measurable scenarios; availability and deployment decisions with explicit trade-offs |
| **3 — System quality attributes** | Slides **07–10**: energy efficiency, integrability, modifiability, performance | Scenario–tactic matrix; one modifiability-versus-performance analysis; integration decision |
| **4 — Cross-cutting qualities** | Slides **11–14**: security, testability, usability, other qualities | Threat/abuse cases; test strategy; usability scenario; prioritized quality-attribute utility tree |
| **5 — Patterns and Clean Architecture** | Slides **15–16**; *Clean Architecture* as needed | Pattern-versus-tactic comparison; three architecture decision records (context, forces, decision, consequences) |
| **6 — Distributed architecture** | Slides **17–18**; *Microservice Patterns* and *Cloud Design Patterns* selectively | Communication and data-consistency decision; deployment diagram; justification for using—or rejecting—microservices |
| **7 — Agile, requirements, and design** | Slides **19–21**; SAiP 4e and *Just Enough* | Architecturally significant requirements; utility tree; one documented Attribute-Driven Design iteration |
| **8 — Evaluation, documentation, and debt** | Slides **22–24**; *Software Architecture for Developers* for views | Mini-ATAM evaluation; risks/sensitivities/trade-offs; compact view packet; architecture-debt register |
| **9 — Advanced contexts and synthesis** | Slides **25–26**: product lines and edge; *Foundations, Theory, and Practice* for deeper theory | Variability analysis; edge trade-offs; consolidated architecture package for the case study |
| **10 — Exam performance** | Exams below, oldest first; reserve **1402-1** as the final mock | Timed attempts, answer comparison where supplied, error log, targeted revision, final closed-book mock |

### Reading priorities

1. **Primary spine:** [Software Architecture in Practice, 4e](<02 - References/09 - 2021 - Software Architecture in Practice - 4th Edition.pdf>) — read the chapters associated with the current slides.
2. **Practical companion:** [Just Enough Software Architecture](<02 - References/04 - 2010 - Just Enough Software Architecture.pdf>) — use for risk-driven design and right-sized documentation.
3. **View/documentation companion:** [Software Architecture for Developers](<02 - References/03 - 2012 - Software Architecture for Developers.pdf>).
4. **Pattern deep dives:** *Clean Architecture*, *Microservice Patterns*, and *Cloud Design Patterns*—only when Session 5 or 6 requires them.
5. **Theory and history:** *Foundations, Theory, and Practice* for alternative/deeper treatment; the 1996 Shaw–Garlan book for historical foundations.
6. **Legacy edition:** use SAiP 3e for the older slide chapters and for comparison, not as a second cover-to-cover assignment.

### Exam protocol

- Attempt each exam **closed-book and under a self-imposed time limit** before opening any answers.
- Supplied answers exist only for **1397-1, 1399-1, and 1402-1**; 1397-1 also has a separate diagram file. Do not invent answer keys for the other years.
- Use **1402-1 last** as the final mock. After grading, classify every miss as a knowledge, scenario-writing, tactic-selection, trade-off, documentation, or timing error.
- Rework the weakest case-study artifacts instead of passively rereading an entire deck.

---

## Complete inventory — slides

Slide counts were read from the PPTX package structure. The Fairbank PDF's page count was not inspected.

| # | Material | Length | Moodle |
|---:|---|---:|---:|
| 01 | [Course Overview](<01 - Slides/01 - Course Overview.pptx>) | 5 slides | [6724](https://vc.kntu.ac.ir/mod/resource/view.php?id=6724) |
| 02 | [Fairbank — Introduction to Software Architecture](<01 - Slides/02 - Fairbank - Introduction to Software Architecture.pdf>) | PDF | [6725](https://vc.kntu.ac.ir/mod/resource/view.php?id=6725) |
| 03 | [SAiP 3e Ch. 01 — What Is Software Architecture?](<01 - Slides/03 - SAiP 3e - Ch 01 - What Is Software Architecture.pptx>) | 49 slides | [6726](https://vc.kntu.ac.ir/mod/resource/view.php?id=6726) |
| 04 | [SAiP 4e Ch. 03 — Understanding Quality Attributes](<01 - Slides/04 - SAiP 4e - Ch 03 - Understanding Quality Attributes.pptx>) | 23 slides | [6727](https://vc.kntu.ac.ir/mod/resource/view.php?id=6727) |
| 05 | [SAiP 4e Ch. 04 — Availability](<01 - Slides/05 - SAiP 4e - Ch 04 - Availability.pptx>) | 27 slides | [6728](https://vc.kntu.ac.ir/mod/resource/view.php?id=6728) |
| 06 | [SAiP 4e Ch. 05 — Deployability](<01 - Slides/06 - SAiP 4e - Ch 05 - Deployability.pptx>) | 36 slides | [6729](https://vc.kntu.ac.ir/mod/resource/view.php?id=6729) |
| 07 | [SAiP 4e Ch. 06 — Energy Efficiency](<01 - Slides/07 - SAiP 4e - Ch 06 - Energy Efficiency.pptx>) | 12 slides | [6730](https://vc.kntu.ac.ir/mod/resource/view.php?id=6730) |
| 08 | [SAiP 4e Ch. 07 — Integrability](<01 - Slides/08 - SAiP 4e - Ch 07 - Integrability.pptx>) | 12 slides | [6731](https://vc.kntu.ac.ir/mod/resource/view.php?id=6731) |
| 09 | [SAiP 4e Ch. 08 — Modifiability](<01 - Slides/09 - SAiP 4e - Ch 08 - Modifiability.pptx>) | 32 slides | [6732](https://vc.kntu.ac.ir/mod/resource/view.php?id=6732) |
| 10 | [SAiP 4e Ch. 09 — Performance](<01 - Slides/10 - SAiP 4e - Ch 09 - Performance.pptx>) | 20 slides | [6733](https://vc.kntu.ac.ir/mod/resource/view.php?id=6733) |
| 11 | [SAiP 4e Ch. 11 — Security](<01 - Slides/11 - SAiP 4e - Ch 11 - Security.pptx>) | 16 slides | [6734](https://vc.kntu.ac.ir/mod/resource/view.php?id=6734) |
| 12 | [SAiP 4e Ch. 12 — Testability](<01 - Slides/12 - SAiP 4e - Ch 12 - Testability.pptx>) | 23 slides | [6735](https://vc.kntu.ac.ir/mod/resource/view.php?id=6735) |
| 13 | [SAiP 4e Ch. 13 — Usability](<01 - Slides/13 - SAiP 4e - Ch 13 - Usability.pptx>) | 26 slides | [6736](https://vc.kntu.ac.ir/mod/resource/view.php?id=6736) |
| 14 | [SAiP 4e Ch. 14 — Other Quality Attributes](<01 - Slides/14 - SAiP 4e - Ch 14 - Other Quality Attributes.pptx>) | 13 slides | [6737](https://vc.kntu.ac.ir/mod/resource/view.php?id=6737) |
| 15 | [SAiP 3e Ch. 13 — Patterns and Tactics](<01 - Slides/15 - SAiP 3e - Ch 13 - Patterns and Tactics.pptx>) | 89 slides | [6738](https://vc.kntu.ac.ir/mod/resource/view.php?id=6738) |
| 16 | [Clean Architecture](<01 - Slides/16 - Clean Architecture.pptx>) | 64 slides | [6739](https://vc.kntu.ac.ir/mod/resource/view.php?id=6739) |
| 17 | [Microservice Patterns](<01 - Slides/17 - Microservice Patterns.pptx>) | 66 slides | [6740](https://vc.kntu.ac.ir/mod/resource/view.php?id=6740) |
| 18 | [Cloud Design Patterns](<01 - Slides/18 - Cloud Design Patterns.pptx>) | 37 slides | [6741](https://vc.kntu.ac.ir/mod/resource/view.php?id=6741) |
| 19 | [SAiP 3e Ch. 15 — Architectures in Agile Projects](<01 - Slides/19 - SAiP 3e - Ch 15 - Architectures in Agile Projects.pptx>) | 18 slides | [6742](https://vc.kntu.ac.ir/mod/resource/view.php?id=6742) |
| 20 | [SAiP 4e Ch. 19 — Architecturally Significant Requirements](<01 - Slides/20 - SAiP 4e - Ch 19 - Architecturally Significant Requirements.pptx>) | 26 slides | [6743](https://vc.kntu.ac.ir/mod/resource/view.php?id=6743) |
| 21 | [SAiP 4e Ch. 20 — Designing an Architecture](<01 - Slides/21 - SAiP 4e - Ch 20 - Designing an Architecture.pptx>) | 28 slides | [6744](https://vc.kntu.ac.ir/mod/resource/view.php?id=6744) |
| 22 | [SAiP 4e Ch. 21 — Evaluating an Architecture](<01 - Slides/22 - SAiP 4e - Ch 21 - Evaluating an Architecture.pptx>) | 30 slides | [6745](https://vc.kntu.ac.ir/mod/resource/view.php?id=6745) |
| 23 | [SAiP 4e Ch. 22 — Documenting an Architecture](<01 - Slides/23 - SAiP 4e - Ch 22 - Documenting an Architecture.pptx>) | 55 slides | [6746](https://vc.kntu.ac.ir/mod/resource/view.php?id=6746) |
| 24 | [SAiP 4e Ch. 23 — Managing Architecture Debt](<01 - Slides/24 - SAiP 4e - Ch 23 - Managing Architecture Debt.pptx>) | 13 slides | [6747](https://vc.kntu.ac.ir/mod/resource/view.php?id=6747) |
| 25 | [SAiP 3e Ch. 25 — Architecture and Product Lines](<01 - Slides/25 - SAiP 3e - Ch 25 - Architecture and Product Lines.pptx>) | 21 slides | [6748](https://vc.kntu.ac.ir/mod/resource/view.php?id=6748) |
| 26 | [Ch. 27 — Architectures for the Edge](<01 - Slides/26 - Ch 27 - Architectures for the Edge.pptx>) | 28 slides | [6749](https://vc.kntu.ac.ir/mod/resource/view.php?id=6749) |

## Complete inventory — references

| # | Reference | Best use | Moodle |
|---:|---|---|---:|
| 01 | [Clean Architecture (2017)](<02 - References/01 - 2017 - Clean Architecture.pdf>) | Component boundaries, dependencies, practical design | [6750](https://vc.kntu.ac.ir/mod/resource/view.php?id=6750) |
| 02 | [Software Architecture in Practice, 3e (2013)](<02 - References/02 - 2013 - Software Architecture in Practice - 3rd Edition.pdf>) | Legacy chapters and comparison with 4e | [6751](https://vc.kntu.ac.ir/mod/resource/view.php?id=6751) |
| 03 | [Software Architecture for Developers (2012)](<02 - References/03 - 2012 - Software Architecture for Developers.pdf>) | Lightweight views and documentation | [6752](https://vc.kntu.ac.ir/mod/resource/view.php?id=6752) |
| 04 | [Just Enough Software Architecture (2010)](<02 - References/04 - 2010 - Just Enough Software Architecture.pdf>) | Risk-driven, practical architecture | [6753](https://vc.kntu.ac.ir/mod/resource/view.php?id=6753) |
| 05 | [Software Architecture: Perspectives on an Emerging Discipline (1996)](<02 - References/05 - 1996 - Software Architecture - Perspectives on an Emerging Discipline.djvu>) | Historical foundations; DJVU format | [6754](https://vc.kntu.ac.ir/mod/resource/view.php?id=6754) |
| 06 | [Microservice Patterns](<02 - References/06 - Microservice Patterns.pdf>) | Microservice communication, data, and decomposition | [6755](https://vc.kntu.ac.ir/mod/resource/view.php?id=6755) |
| 07 | [Software Architecture: Foundations, Theory, and Practice (2010)](<02 - References/07 - 2010 - Software Architecture - Foundations Theory and Practice.pdf>) | Deeper and alternative theoretical treatment | [6756](https://vc.kntu.ac.ir/mod/resource/view.php?id=6756) |
| 08 | [Cloud Design Patterns (2023)](<02 - References/08 - 2023 - Cloud Design Patterns.pdf>) | Cloud reliability, data, messaging, and deployment patterns | [6757](https://vc.kntu.ac.ir/mod/resource/view.php?id=6757) |
| 09 | [Software Architecture in Practice, 4e (2021)](<02 - References/09 - 2021 - Software Architecture in Practice - 4th Edition.pdf>) | **Primary course spine** | [6758](https://vc.kntu.ac.ir/mod/resource/view.php?id=6758) |

## Complete inventory — exams and answers

| # | Local file | Type | Moodle |
|---:|---|---|---:|
| 01 | [1396-1 — Final Exam](<03 - Exams/01 - 1396-1 - Final Exam.pdf>) | Questions | [6763](https://vc.kntu.ac.ir/mod/resource/view.php?id=6763) |
| 02 | [1397-1 — Final Exam](<03 - Exams/02 - 1397-1 - Final Exam.pdf>) | Questions | [6764](https://vc.kntu.ac.ir/mod/resource/view.php?id=6764) |
| 03 | [1397-1 — Final Exam Answers](<03 - Exams/03 - 1397-1 - Final Exam - Answers.pdf>) | Answers | [6765](https://vc.kntu.ac.ir/mod/resource/view.php?id=6765) |
| 04 | [1397-1 — Final Exam Answer Diagrams](<03 - Exams/04 - 1397-1 - Final Exam - Answer Diagrams.pdf>) | Answer diagrams | [6766](https://vc.kntu.ac.ir/mod/resource/view.php?id=6766) |
| 05 | [1398-1 — Final Exam](<03 - Exams/05 - 1398-1 - Final Exam.pdf>) | Questions | [6767](https://vc.kntu.ac.ir/mod/resource/view.php?id=6767) |
| 06 | [1399-1 — Final Exam](<03 - Exams/06 - 1399-1 - Final Exam.pdf>) | Questions | [6768](https://vc.kntu.ac.ir/mod/resource/view.php?id=6768) |
| 07 | [1399-1 — Final Exam Answers](<03 - Exams/07 - 1399-1 - Final Exam - Answers.pdf>) | Answers | [6769](https://vc.kntu.ac.ir/mod/resource/view.php?id=6769) |
| 08 | [1400-1 — Final Exam](<03 - Exams/08 - 1400-1 - Final Exam.pdf>) | Questions | [6770](https://vc.kntu.ac.ir/mod/resource/view.php?id=6770) |
| 09 | [1401-1 — Final Exam](<03 - Exams/09 - 1401-1 - Final Exam.pdf>) | Questions | [6771](https://vc.kntu.ac.ir/mod/resource/view.php?id=6771) |
| 10 | [1402-1 — Final Exam](<03 - Exams/10 - 1402-1 - Final Exam.pdf>) | Questions | [6772](https://vc.kntu.ac.ir/mod/resource/view.php?id=6772) |
| 11 | [1402-1 — Final Exam Answers](<03 - Exams/11 - 1402-1 - Final Exam - Answers.pdf>) | Answers | [6773](https://vc.kntu.ac.ir/mod/resource/view.php?id=6773) |

## Source links

- [Saved course page](<99 - Source/درس_ معماري نرم افزار [4051] _ سامانه آموزش الکترونیکی دانشگاه صنعتی خواجه نصیرالدین طوسی.html>)
- [Audit manifest](<99 - Source/course-manifest.csv>)
- Course announcements, virtual-class link, and Telegram link remain available through Moodle's general section; they are course activities rather than downloadable study resources and therefore are not counted among the 46 files.
