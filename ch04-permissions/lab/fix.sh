# 점검에서 찾은 권한을 용도에 맞게 고친다: 누가 읽고 누가 고치는지 정한 뒤 바꾼다
chown root:web /srv/shop/config.ini; chmod 640 /srv/shop/config.ini
chown root:root /srv/shop/nightly.sh; chmod 755 /srv/shop/nightly.sh
chown root:shipping /srv/upload; chmod 2770 /srv/upload
chmod 600 /srv/keys/deploy.key
stat -c '%a %U:%G %n' /srv/shop/config.ini /srv/shop/nightly.sh /srv/upload /srv/keys/deploy.key
