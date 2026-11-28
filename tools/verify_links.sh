#!/bin/bash
# Checks every outside link in index.html with curl -sIL. Only 200, or a redirect that ends on a 200 page on an official .gov host, passes.
# Some agency sites (samhsa.gov) answer curl with a 202 bot challenge from time to time: those are listed as CHALLENGE and must be opened in a browser.
cd "$(dirname "$0")/.."
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
grep -o 'href="https\?://[^"]*"' index.html | sed 's/href="//;s/"$//;s/&amp;/\&/g' | grep -v 'brianallengit.github.io' | sort -u | while read -r u; do
  r=$(curl -sIL -A "$UA" -o /dev/null --max-time 30 -w "%{http_code} %{url_effective}" "$u")
  code=${r%% *}; final=${r#* }; host=$(echo "$final" | sed -E 's#https?://([^/]+).*#\1#')
  gov=no; [[ "$host" =~ \.gov$ ]] && gov=yes
  st=FAIL; [[ "$code" == 200 && $gov == yes ]] && st=PASS; [[ "$code" == 202 && $gov == yes ]] && st=CHALLENGE
  echo "$st $code $u -> $final"
done
