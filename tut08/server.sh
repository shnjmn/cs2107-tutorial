#!/bin/bash

set -ex

openssl ecparam -name prime256v1 -genkey -noout -out server.key
openssl req -x509 -new -key server.key -sha3-256 -days 1 -subj "/CN=localhost" -out server.pem
exec openssl s_server -accept 8443 \
	-cert server.pem -key server.key \
	-keylogfile ~/sslkeylogfile.txt \
	-tls1_2 -client_renegotiation -legacy_renegotiation \
	-quiet -brief
