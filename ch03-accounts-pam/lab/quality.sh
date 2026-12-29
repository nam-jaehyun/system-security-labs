# 새 비밀번호 후보를 pwquality 규칙으로 검사한다
for p in 'manager2026' 'Password12345!!' 'Qwer!234' 'aaaaaaaaaaaaaaa' 'radish on a slow ferry'; do printf '%-24s' "$p"; echo "$p" | pwscore manager 2>&1 | tr '\n' ' '| sed 's/Password quality check failed: */NO  /; s/^ *//; s/^\([0-9]\)/ok  score \1/'; echo; done
