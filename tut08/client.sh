#!/bin/bash

set -ex

exec openssl s_client -connect 127.0.0.1:8443 -tls1_2 -legacy_renegotiation
