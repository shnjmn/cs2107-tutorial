#!/bin/bash

openssl ecparam -name prime256v1 -genkey -noout -out server.key
openssl req -x509 -new -key server.key -sha3-256 -days 1 -subj "/CN=localhost" -out server.pem
openssl s_server -accept 8443 \
    -cert server.pem -key server.key \
    -tls1_2 -client_renegotiation -legacy_renegotiation \
    -msgfile session.log -quiet -brief
