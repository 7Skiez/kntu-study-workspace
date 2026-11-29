from pathlib import Path
import csv
import hashlib
import re
import zipfile

root = Path.cwd()
slides = [
    (6724, "Course Overview", "Course Overview.pptx", "01 - Course Overview.pptx"),
    (6725, "اسلاید مقدمه ای بر معماری نرم افزار آقای Fairbank", "George Fairbank Slides-Intro-to-SA-CUBoulder-2012-09-18.pdf", "02 - Fairbank - Introduction to Software Architecture.pdf"),
    (6726, "sap3chapter1-130201115735-phpapp01", "sap3chapter1-130201115735-phpapp01.pptx", "03 - SAiP 3e - Ch 01 - What Is Software Architecture.pptx"),
    (6727, "sap4chapter3-Understanding  Quality Attributes", "sap4chapter3-Understanding  Quality Attributes.pptx", "04 - SAiP 4e - Ch 03 - Understanding Quality Attributes.pptx"),
    (6728, "sap4chapter4-Availability", "sap4chapter4-Availability.pptx", "05 - SAiP 4e - Ch 04 - Availability.pptx"),
    (6729, "sap4chapter5-Deployability", "sap4chapter5-Deployability.pptx", "06 - SAiP 4e - Ch 05 - Deployability.pptx"),
    (6730, "sap4chapter6-Energy Efficiency", "sap4chapter6-Energy Efficiency.pptx", "07 - SAiP 4e - Ch 06 - Energy Efficiency.pptx"),
    (6731, "sap4chapter7-Integrability", "sap4chapter7-Integrability.pptx", "08 - SAiP 4e - Ch 07 - Integrability.pptx"),
    (6732, "sap4chapter8-Modifiability", "sap4chapter8-Modifiability.pptx", "09 - SAiP 4e - Ch 08 - Modifiability.pptx"),
    (6733, "sap4chapter9-Performance", "sap4chapter9-Performance.pptx", "10 - SAiP 4e - Ch 09 - Performance.pptx"),
    (6734, "sap4chapter11-Security", "sap4chapter11-Security.pptx", "11 - SAiP 4e - Ch 11 - Security.pptx"),
    (6735, "sap4chapter12-Testability", "sap4chapter12-Testability.pptx", "12 - SAiP 4e - Ch 12 - Testability.pptx"),
    (6736, "sap4chapter13-Usability", "sap4chapter13-Usability.pptx", "13 - SAiP 4e - Ch 13 - Usability.pptx"),
    (6737, "sap4chapter14-Other Quality Attributes", "sap4chapter14-Other Quality Attributes.pptx", "14 - SAiP 4e - Ch 14 - Other Quality Attributes.pptx"),
    (6738, "sap3chapter13-Patterns", "sap3chapter13-Patterns.pptx", "15 - SAiP 3e - Ch 13 - Patterns and Tactics.pptx"),
    (6739, "Clean Architecture", "Clean Architecture.pptx", "16 - Clean Architecture.pptx"),
    (6740, "Microservice Patterns", "Microservice Patterns.pptx", "17 - Microservice Patterns.pptx"),
    (6741, "Cloud Design Patterns", "Cloud Design Patterns.pptx", "18 - Cloud Design Patterns.pptx"),
    (6742, "sap3chapter15-130201115820-phpapp01", "sap3chapter15-130201115820-phpapp01.pptx", "19 - SAiP 3e - Ch 15 - Architectures in Agile Projects.pptx"),
    (6743, "sap4chapter19-Architecturally Significant Requirements", "sap4chapter19-Architecturally Significant Requirements.pptx", "20 - SAiP 4e - Ch 19 - Architecturally Significant Requirements.pptx"),
    (6744, "sap4chapter20-Designing an Architecture", "sap4chapter20-Designing an Architecture.pptx", "21 - SAiP 4e - Ch 20 - Designing an Architecture.pptx"),
    (6745, "sap4chapter21-Evaluating an Architecture", "sap4chapter21-Evaluating an Architecture.pptx", "22 - SAiP 4e - Ch 21 - Evaluating an Architecture.pptx"),
    (6746, "sap4chapter22-Documenting an Architecture", "sap4chapter22-Documenting an Architecture.pptx", "23 - SAiP 4e - Ch 22 - Documenting an Architecture.pptx"),
    (6747, "sap4chapter23-Managing Architecture Debt", "sap4chapter23-Managing Architecture Debt.pptx", "24 - SAiP 4e - Ch 23 - Managing Architecture Debt.pptx"),
    (6748, "sap3chapter25-140630124457-phpapp02", "sap3chapter25-140630124457-phpapp02.pptx", "25 - SAiP 3e - Ch 25 - Architecture and Product Lines.pptx"),
    (6749, "sap3chapter27-130201115737-phpapp02", "sap3chapter27-130201115737-phpapp02.pptx", "26 - Ch 27 - Architectures for the Edge.pptx"),
]
references = [
    (6750, "2017-Clean Architecture", "2017-Clean Architecture_ A Craftsman - Robert C. Martin.pdf", "01 - 2017 - Clean Architecture.pdf"),
    (6751, "2013-Softwar Architecture in Practice-3rd Edition", "softwar architecture in practice (2).pdf", "02 - 2013 - Software Architecture in Practice - 3rd Edition.pdf"),
    (6752, "2012-Software Architecture for Developers", "2012-Software Architecture for Developers.pdf", "03 - 2012 - Software Architecture for Developers.pdf"),
    (6753, "2010-Just Enough Software Architecture", "2010-Just Enough Software Architecture.pdf", "04 - 2010 - Just Enough Software Architecture.pdf"),
    (6754, "1996-Software Architecture Perspectives on an Emerging Discipline", "1996-Software Architecture Perspectives on an Emerging Discipline.djvu", "05 - 1996 - Software Architecture - Perspectives on an Emerging Discipline.djvu"),
    (6755, "Microservice.Patterns", "Microservice.Patterns.pdf", "06 - Microservice Patterns.pdf"),
    (6756, "2010-softwar architecture foundation Theory and Practice", "2010-softwar_architecture_foundation_Theory_and_Practice.pdf", "07 - 2010 - Software Architecture - Foundations Theory and Practice.pdf"),
    (6757, "2023-Cloud Design Patterns", "2023-Cloud Design Patterns.pdf", "08 - 2023 - Cloud Design Patterns.pdf"),
    (6758, "2021-Software Architecture in Practice, 4th Edition-Addison-Wesley", "2021-Software Architecture in Practice, 4th Edition-Addison-Wesley .pdf", "09 - 2021 - Software Architecture in Practice - 4th Edition.pdf"),
]
exams = [
    (6763, "امتحان پایان ترم-961", "امتحان پایان ترم-961.pdf", "01 - 1396-1 - Final Exam.pdf"),
    (6764, "امتحان پایان ترم-971", "امتحان پایان ترم-971.pdf", "02 - 1397-1 - Final Exam.pdf"),
    (6765, "پاسخ سؤالات پایان ترم 971", "پاسخ سؤالات.pdf", "03 - 1397-1 - Final Exam - Answers.pdf"),
    (6766, "پاسخ سؤالات پایان ترم 971-نمودارها", "پاسخ سؤالات-نمودارها.pdf", "04 - 1397-1 - Final Exam - Answer Diagrams.pdf"),
    (6767, "امتحان پایان ترم-981", "امتحان پایان ترم-981.pdf", "05 - 1398-1 - Final Exam.pdf"),
    (6768, "امتحان پایان ترم-991", "امتحان پایان ترم-991.pdf", "06 - 1399-1 - Final Exam.pdf"),
    (6769, "پاسخ به سوالات-991", "پاسخ به سوالات-991.pdf", "07 - 1399-1 - Final Exam - Answers.pdf"),
    (6770, "امتحان پایان ترم-4001", "امتحان پایان ترم-4001.pdf", "08 - 1400-1 - Final Exam.pdf"),
    (6771, "امتحان پایان ترم-4011", "امتحان پایان ترم-4011.pdf", "09 - 1401-1 - Final Exam.pdf"),
    (6772, "امتحان پایان ترم-4021", "امتحان پایان ترم-4021.pdf", "10 - 1402-1 - Final Exam.pdf"),
    (6773, "پاسخ به سوالات-4021", "پاسخ به سوالات-4021.pdf", "11 - 1402-1 - Final Exam - Answers.pdf"),
]

records = []
for category, folder, section, items in [
    ("Slides", "01 - Slides", 3, slides),
    ("References", "02 - References", 4, references),
    ("Exams", "03 - Exams", 8, exams),
]:
    for order, (source_id, title, original, renamed) in enumerate(items, 1):
        records.append(dict(category=category, section=section, order=order, source_id=source_id,
                            title=title, original=original, folder=folder, renamed=renamed))

assert len(records) == 46
originals = {r["original"] for r in records}
actual = {p.name for p in root.iterdir() if p.is_file() and p.suffix.lower() in {".pdf", ".pptx", ".djvu"}}
assert actual == originals, f"Inventory mismatch: unmapped={sorted(actual-originals)}, absent={sorted(originals-actual)}"
assert len({(r["folder"], r["renamed"]) for r in records}) == 46
for record in records:
    assert (root / record["original"]).is_file(), record["original"]
    assert not (root / record["folder"] / record["renamed"]).exists(), record["renamed"]
source_root = root / "99 - Source"
assert not source_root.exists(), "99 - Source already exists; stopping to avoid overwriting anything"

for folder in ("01 - Slides", "02 - References", "03 - Exams"):
    (root / folder).mkdir()
source_root.mkdir()
for record in records:
    (root / record["original"]).rename(root / record["folder"] / record["renamed"])

html_name = "درس_ معماري نرم افزار [4051] _ سامانه آموزش الکترونیکی دانشگاه صنعتی خواجه نصیرالدین طوسی.html"
assets_name = "درس_ معماري نرم افزار [4051] _ سامانه آموزش الکترونیکی دانشگاه صنعتی خواجه نصیرالدین طوسی_files"
for name in [html_name, "view-source_https___vc.kntu.ac.ir_course_view.php_id=301.html", assets_name]:
    assert (root / name).exists(), name
    (root / name).rename(source_root / name)

for record in records:
    path = root / record["folder"] / record["renamed"]
    with path.open("rb") as file:
        head = file.read(16)
        file.seek(max(0, path.stat().st_size - 2048))
        tail = file.read()
    slide_count = ""
    if path.suffix.lower() == ".pdf":
        assert head.startswith(b"%PDF-") and b"%%EOF" in tail, path
        check = "PDF header and EOF marker OK"
    elif path.suffix.lower() == ".pptx":
        with zipfile.ZipFile(path) as archive:
            assert archive.testzip() is None, path
            names = set(archive.namelist())
            assert {"[Content_Types].xml", "ppt/presentation.xml"}.issubset(names), path
            slide_count = str(sum(bool(re.fullmatch(r"ppt/slides/slide\d+\.xml", name)) for name in names))
        check = "PPTX ZIP, required structure, and all archive members OK"
    else:
        assert head.startswith(b"AT&TFORM"), path
        check = "DJVU AT&TFORM signature OK"
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    record.update(size=path.stat().st_size, sha256=digest.hexdigest(), check=check, slide_count=slide_count)

manifest = source_root / "course-manifest.csv"
fields = ["category", "section", "order", "source_id", "source_url", "title", "original",
          "organized_path", "size", "slide_count", "sha256", "check", "download_status"]
with manifest.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    for record in records:
        writer.writerow({
            "category": record["category"], "section": record["section"], "order": record["order"],
            "source_id": record["source_id"],
            "source_url": f"https://vc.kntu.ac.ir/mod/resource/view.php?id={record['source_id']}",
            "title": record["title"], "original": record["original"],
            "organized_path": f"{record['folder']}/{record['renamed']}", "size": record["size"],
            "slide_count": record["slide_count"], "sha256": record["sha256"], "check": record["check"],
            "download_status": "Present locally; no download required",
        })

print(f"Organized resources: {len(records)} ({len(slides)} slides, {len(references)} references, {len(exams)} exams/answers)")
print("Source snapshots moved: 2 HTML files + 1 asset directory")
print(f"Manifest: {manifest.relative_to(root)} ({len(records)} rows)")
print(f"Resource bytes: {sum(record['size'] for record in records)}")
print(f"Unique SHA-256 hashes: {len({record['sha256'] for record in records})}")
