FROM fedora:43
RUN dnf -y -q install setools-console selinux-policy-targeted libselinux-utils policycoreutils-python-utils >/dev/null 2>&1 && dnf clean all >/dev/null
COPY avc.txt ask.sh /
