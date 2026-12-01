#!/bin/bash
# Session 18 build (special timing: no quiz, lab or run_sheet.py). Usage: tools/build_s18.sh (or tools/rebuild.sh 18)
# Uses course.env; the course supplies tools/slides_sNN_gen.py and the SNN sources.
# Courses whose last session isn't 18 set FINAL_SESSION in course.env (e.g. 12), plus EXAM_MIN, BRIEF_MIN,
# REVIEW_MIN, CLOSE_MIN and CLINICS if the night differs from the CompTIA one (15/90/10/45/20, 8 clinics).
set -e
cd "${WORKSPACE:-$(cd "$(dirname "$0")/.." && pwd)}"; set -a; . ./course.env; set +a
n=${FINAL_SESSION:-18}; EX=${EXAM_MIN:-90}; BR=${BRIEF_MIN:-15}; RV=${REVIEW_MIN:-45}; CL=${CLOSE_MIN:-20}; NC=${CLINICS:-8}; B=tools/build_docx.py; P=$PREFIX; T=${TMPDIR_BUILD:-/tmp/claude-0}; mkdir -p $T out/{Instructor,Moodle,Presentation,Student}
python3 tools/checks.py $n || { [ "$CHECKS" = warn ] && echo "S$n: checks failed, building anyway (CHECKS=warn)"; } || exit 1
python3 tools/qa.py src/script_S$n.md | tail -1
python3 tools/s18_timing.py src/script_S$n.md | tail -4
[ -f tools/slides_s${n}_gen.py ] && python3 tools/slides_s${n}_gen.py
python3 tools/make_assets.py icons $(grep -hoE "^\s*icons?:.*" src/slides_S$n.md | sed -E "s/^\s*icons?:\s*//" | tr "," " ") >/dev/null
python3 tools/build_pptx.py src/slides_S$n.md out/Presentation/${P}_S${n}_SlideDeck.pptx --script src/script_S$n.md --session $n --instructor "$INSTRUCTOR"
{ printf "# DevLeague $COURSE_NAME · Session $n · Instructor Script\n\n*Session $n timing · Briefing $BR · Practice Exam B $EX · Break 10 · Review $RV ($NC clinics) · Close $CL · Ends $(( (BR+EX+10+RV+CL)/60 )):$(printf %02d $(( (BR+EX+10+RV+CL)%60 )))*\n\n---\n\n"; cat src/script_S$n.md; } > $T/scr$n.md
python3 $B $T/scr$n.md out/Instructor/${P}_S${n}_InstructorScript.docx
python3 $B src/runsheet_S$n.md out/Instructor/${P}_S${n}_RunSheet.docx
python3 $B src/proctoring_S$n.md out/Instructor/${P}_S${n}_ProctoringChecklist.docx
python3 $B src/moodle_S$n.md out/Moodle/${P}_S${n}_MoodleChecklist.docx
HS=${HANDOUT_STYLE:-B}; HC=${HANDOUT_COURSE:-${EXAM#CompTIA }}
if [ "$HS" = plain ]; then python3 $B src/handout_S$n.md $T/${P}_S${n}_StudentHandout.docx --logo --compact
else python3 tools/build_handout.py src/handout_S$n.md $T/${P}_S${n}_StudentHandout.docx --style $HS --course "$HC" --session $n; fi
(cd $T && timeout 200 soffice --headless --convert-to pdf --outdir "$OLDPWD/out/Student" ${P}_S${n}_StudentHandout.docx >/dev/null 2>&1)
cp src/slides_S$n.md out/Presentation/${P}_S${n}_SlideSource.md
rm -rf pkg$n ${P}_S${n}_Package.zip; mkdir -p pkg$n/_build
for d in Instructor Moodle Presentation Student; do mkdir -p pkg$n/$d; cp out/$d/${P}_S${n}_* pkg$n/$d/; done
cp -r tools pkg$n/_build/; rm -rf pkg$n/_build/tools/__pycache__; cp src/*_S$n* pkg$n/_build/; cp course.env sessions.tsv pkg$n/_build/
(cd pkg$n && zip -qr ../${P}_S${n}_Package.zip .)
echo "S$n: $(pdfinfo out/Student/${P}_S${n}_StudentHandout.pdf | grep Pages) (style ${HS})"
python3 tools/pdf_check.py out/Student/${P}_S${n}_StudentHandout.pdf --pages 2 || exit 1
python3 tools/deck_wrap_check.py out/Presentation/${P}_S${n}_SlideDeck.pptx || exit 1
