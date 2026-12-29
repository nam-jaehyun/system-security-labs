FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    krb5-user ldap-utils libsasl2-modules-gssapi-mit smbclient bind9-host python3 && rm -rf /var/lib/apt/lists/*
COPY krb5.conf /etc/krb5.conf
ENV KRB5CCNAME=FILE:/tmp/ticket
RUN mkdir -p /etc/ldap && echo "SASL_NOCANON on" >> /etc/ldap/ldap.conf
