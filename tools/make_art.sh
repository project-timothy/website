#!/bin/bash
# New art for asktimothy.org (2026-12-09). Raw PNGs live outside the repo; tools/web_images.py
# turns them into the site's JPGs. Each picture is made once: to remake one, move its png aside, then run.
# Needs ~/bin/imagine (OpenAI image key). About $0.05 a picture.
#   ART=<raw folder> tools/make_art.sh
set -u
cd "${ART:?set ART to the raw art folder}" || exit 2
# The people style line from the Springfield deck (Rev 5), without its words-on-the-left rule.
PEOPLE="Photorealistic candid documentary photograph, the kind a photojournalist takes on assignment: full-frame camera, 35mm lens at eye level, available light only. Real skin with pores, wrinkles, and sweat; real worn clothes; a real lived-in place with ordinary clutter. Caught mid-moment: people absorbed in what they are doing and in each other, nobody looking at the camera, no posed stock-photo smiles, no perfect teeth. True skin tones, natural slightly muted color, gentle film grain, shallow depth of field. Every hand has five natural fingers and every face is natural and distinct."
make() {  # name, shape flag, prompt
  [ -f "$1.png" ] && { echo "have $1"; return; }
  echo "making $1"
  ~/bin/imagine "$2" --no-text --out "$PWD/$1.png" "$3 $PEOPLE" || echo "FAILED $1"
}
make hq-finance --wide "Morning in the small finance office of a mission sending organization in a Missouri town: plain carpet, filing cabinets, a big world map on the wall with colored pins, window light. A woman in her sixties with reading glasses on a chain and a man in his thirties in a quarter-zip sit side by side at one desk going over a printed monthly report together; she points at a line with her pen and he nods, a coffee mug and a stack of folders beside them." &
make board --wide "A weeknight in the fellowship hall of a small American church: a folding table with a paper tablecloth, foam coffee cups, a plate of cookies. Five members of the church's missions committee of mixed ages and backgrounds sit around it; a gray-haired man reads aloud from a single printed page while the others lean in to listen, one woman smiling, a young man taking notes on a legal pad. Fluorescent light, a bulletin board with missionary prayer cards behind them." &
make developer --wide "Early morning at a kitchen table in a small suburban home: a volunteer software developer, a woman in her thirties in a sweatshirt with her hair tied back, works on an open laptop seen from the side so its screen is not visible, a mug of coffee and a notebook with handwritten notes beside it, a child's crayon drawing taped to the refrigerator behind her, first light through the window over the sink." &
make receipt --wide "Close view of a small wooden table at an outdoor cafe in a busy Latin American market street: a missionary's hands hold a phone flat above a crumpled paper receipt to take its picture, a cup of coffee and a bag of fresh bread beside it, blurred market stalls and passersby in warm morning light behind. The phone is seen from the back and side, its screen not visible." &
# Landscapes: the Springfield deck's first-light style line, people small or absent.
STYLE="Cinematic documentary travel photograph at first light. Deep navy-blue shadows, a warm gold sunrise glow low on the horizon, thin morning mist, natural color, fine detail, calm and hopeful. Real and believable, never fantasy, never illustration. Any people are small in the frame and seen from behind, with no faces showing."
[ -f rooms.png ] || ~/bin/imagine --wide --no-text --out "$PWD/rooms.png" "A row of small whitewashed stone houses along a quiet hillside lane in a Mediterranean village, each with its own heavy wooden door and its own single warm lit window, the houses on the right half of the frame, the first gold light of sunrise touching the rooftops, deep navy shadow and open calm sky on the left half. No people. $STYLE" &
make givers --wide "Late afternoon at the kitchen table of a modest American home: a retired couple in their seventies sit close together reading a printed letter from the missionaries they support, the wife holding the page and smiling, the husband leaning in with his reading glasses pushed up; a mug of coffee, an open checkbook and a pen on the table, a refrigerator behind them covered with missionary prayer cards and family photos. The couple sits in the left half of the frame; the right half is a soft, calm, out-of-focus kitchen window with warm light." &
wait
echo done
