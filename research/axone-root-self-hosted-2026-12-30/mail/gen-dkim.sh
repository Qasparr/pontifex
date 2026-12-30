#!/bin/sh
# Generate DKIM keypair ON THE HOST. Private key never leaves the host,
# never enters git. Publish only the TXT line it prints.
set -eu
mkdir -p /etc/axone/dkim && chmod 700 /etc/axone/dkim
openssl genrsa -out /etc/axone/dkim/axone.private 2048
chmod 600 /etc/axone/dkim/axone.private
PUB=$(openssl rsa -in /etc/axone/dkim/axone.private -pubout -outform DER 2>/dev/null | openssl base64 -A)
echo "axone._domainkey IN TXT \"v=DKIM1; k=rsa; p=$PUB\""
