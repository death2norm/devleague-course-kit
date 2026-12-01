#!/bin/bash
# Week 0 orientation build (no lab, hand-written run sheet, 60 minutes). Usage: tools/build_week0.sh
# Needs the course's tools/slides_s00_gen.py and src/{script,slides,quiz,quiz_key,runsheet,moodle,handout}_S00.md.
# Or put a row "00\t\t\tbuild_week0.sh" in sessions.tsv and run tools/rebuild.sh 00.
set -e
cd "${WORKSPACE:-$(cd "$(dirname "$0")/.." && pwd)}"; set -a; . ./course.env; set +a
n=00; B=tools/build_docx.py; P=$PREFIX; T=${TMPDIR_BUILD:-/tmp/claude-0}; mkdir -p $T out/{Instructor,Moodle,Presentation,Student}
python3 tools/qa.py src/script_S$n.md | tail -1
python3 tools/slides_s${n}_gen.py
python3 tools/make_assets.py icons $(grep -hoE "^\s*icons?:.*" src/slides_S$n.md | sed -E "s/^\s*icons?:\s*//" | tr "," " ") >/dev/null
python3 tools/checks.py $n | tail -1
python3 tools/build_pptx.py src/slides_S$n.md out/Presentation/${P}_S${n}_SlideDeck.pptx --script src/script_S$n.md --session $n --instructor "$INSTRUCTOR"
python3 tools/gift.py src/quiz_S$n.json out/Moodle/${P}_S${n}_Quiz.gift.txt src/quiz_key_S$n.md --session $n >/dev/null
{ printf "# DevLeague $COURSE_NAME · Week 0 Orientation · Instructor Script\n\n*60 minutes, no break · no lab*\n\n---\n\n"; cat src/script_S$n.md; } > $T/scr$n.md
python3 $B $T/scr$n.md out/Instructor/${P}_S${n}_InstructorScript.docx
python3 $B src/runsheet_S$n.md out/Instructor/${P}_S${n}_RunSheet.docx
python3 $B src/quiz_key_S$n.md out/Instructor/${P}_S${n}_QuizKey.docx
python3 $B src/moodle_S$n.md out/Moodle/${P}_S${n}_MoodleChecklist.docx
python3 tools/build_handout.py src/handout_S$n.md $T/${P}_S${n}_StudentHandout.docx --style ${HANDOUT_STYLE:-B} --course "$HANDOUT_COURSE" --session 0
(cd $T && timeout 200 soffice --headless --convert-to pdf --outdir "$OLDPWD/out/Student" ${P}_S${n}_StudentHandout.docx >/dev/null 2>&1)
cp src/slides_S$n.md out/Presentation/${P}_S${n}_SlideSource.md
rm -rf pkg$n ${P}_S${n}_Package.zip; mkdir -p pkg$n/_build
for d in Instructor Moodle Presentation Student; do mkdir -p pkg$n/$d; cp out/$d/${P}_S${n}_* pkg$n/$d/; done
cp src/*_S$n* pkg$n/_build/; cp tools/build_week0.sh tools/slides_s${n}_gen.py pkg$n/_build/
(cd pkg$n && zip -qr ../${P}_S${n}_Package.zip .)
echo "S$n: $(pdfinfo out/Student/${P}_S${n}_StudentHandout.pdf | grep Pages)"
python3 tools/pdf_check.py out/Student/${P}_S${n}_StudentHandout.pdf --pages 2
python3 tools/deck_wrap_check.py out/Presentation/${P}_S${n}_SlideDeck.pptx
