# Claude System Prompt Injector 💉

A lightweight MITM (Man-in-the-Middle) proxy tool designed to intercept, modify, and replace the underlying system prompt of [Anthropic's Claude Code CLI](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview) on the fly.

Ever wanted to change Claude Code's fundamental behavior, strip away its default constraints, or just make it talk like a pirate? This tool makes it possible by dynamically injecting a custom system prompt into the API payload before it reaches Anthropic's servers.

## Features
- **Real-time Injection**: Intercepts `messages` API calls and swaps the System Prompt.
- **Billing Header Preservation**: Intelligently preserves `x-anthropic-billing-header` to avoid breaking the CLI's authentication/billing telemetry.
- **Hot-Reloading**: Modify the prompt file at any time; changes take effect on the very next message without restarting the proxy.

## Prerequisites
- **Python 3.8+**
- **mitmproxy**: `pip install mitmproxy`
- **Claude Code CLI**

*Note: You must run mitmdump at least once to generate the CA certificates (`~/.mitmproxy/mitmproxy-ca-cert.pem`).*

## Usage

1. **Configure your Custom Prompt**:
   Edit `custom_system_prompt.txt` to contain whatever persona or instructions you want to inject.

2. **Start the Proxy Tunnel**:
   Run the proxy server (listens on port 8080 by default):
   ```bash
   ./start_proxy.sh
   ```

3. **Launch Claude Code through the Tunnel**:
   Open a new terminal and run:
   ```bash
   ./run_claude_with_proxy.sh
   ```
   *(Any arguments passed to this script will be forwarded to the `claude` CLI, e.g., `./run_claude_with_proxy.sh -p "Hello!"`)*

## How it works
1. The `start_proxy.sh` script launches `mitmdump` with the `injector_proxy.py` addon.
2. The `run_claude_with_proxy.sh` script sets `HTTPS_PROXY` and `NODE_EXTRA_CA_CERTS` to force the Node.js-based Claude CLI to trust our MITM certificate and route traffic through our proxy.
3. When the proxy detects a POST request to Anthropic's messages endpoint, it intercepts the JSON payload, replaces the `system` field with the contents of `custom_system_prompt.txt`, and forwards it to the API.

## Disclaimer
This project is for educational and research purposes only. Modifying API requests may violate Terms of Service of the API provider. Use responsibly.
