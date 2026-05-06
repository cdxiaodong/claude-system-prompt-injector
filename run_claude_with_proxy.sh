#!/bin/bash

# Path to the MITM Proxy CA Certificate
CA_CERT=~/.mitmproxy/mitmproxy-ca-cert.pem

if [ ! -f "$CA_CERT" ]; then
    echo "Error: MITM Proxy CA cert not found at $CA_CERT"
    echo "Please make sure you have run 'start_proxy.sh' at least once."
    exit 1
fi

echo "================================================="
echo "   Launching Claude through Proxy Tunnel 🚀     "
echo "================================================="

# Set proxy variables and run claude
# We use node's extra ca certs feature so it trusts the MITM certificate
HTTPS_PROXY=http://127.0.0.1:8080 HTTP_PROXY=http://127.0.0.1:8080 NODE_EXTRA_CA_CERTS="$CA_CERT" /Users/cdxd/.local/bin/claude "$@"
