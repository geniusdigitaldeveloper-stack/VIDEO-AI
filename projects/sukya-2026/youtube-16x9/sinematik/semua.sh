export NODE_PATH=$(npm root -g)
for w in 0 1 2; do (node jana.js intro bing/i $w 3 810; node jana.js outro bing/o $w 3 480) > bing/log$w 2>&1 & done; wait
ls bing | grep -c '^i-'; ls bing | grep -c '^o-'; cat bing/log*
