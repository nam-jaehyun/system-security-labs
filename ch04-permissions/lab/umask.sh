# umask를 바꿔 가며 파일과 디렉터리를 만들고 권한을 본다
cd /tmp; for m in 022 027 077; do (umask $m; touch f$m; mkdir d$m; printf 'umask %s   file %s   dir %s\n' $m $(stat -c '%a %A' f$m | tr ' ' '=') $(stat -c '%a %A' d$m | tr ' ' '=')); rm -rf f$m d$m; done
