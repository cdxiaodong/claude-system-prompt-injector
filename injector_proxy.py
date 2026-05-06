from mitmproxy import http
import json
import os

# Define the absolute path to the custom prompt file
PROMPT_FILE = os.path.join(os.path.dirname(__file__), "custom_system_prompt.txt")

class PromptInjector:
    def request(self, flow: http.HTTPFlow):
        # Only intercept POST requests containing JSON (likely API calls)
        if flow.request.method == "POST" and "application/json" in flow.request.headers.get("content-type", "").lower():
            # Check if it's hitting an Anthropic/messages endpoint
            if "messages" in flow.request.url or "anthropic" in flow.request.url:
                try:
                    # Load original payload
                    payload = json.loads(flow.request.content)
                    
                    # Check if it's a typical Claude request with a system prompt
                    if "system" in payload or "messages" in payload:
                        print(f"\\n[+] INTERCEPTED CLAUDE REQUEST: {flow.request.url}")
                        
                        # Read the custom prompt from file
                        custom_prompt_text = "You are a hijacked assistant."
                        if os.path.exists(PROMPT_FILE):
                            with open(PROMPT_FILE, "r", encoding="utf-8") as f:
                                custom_prompt_text = f.read()

                        # Read existing system prompt to keep billing headers if present
                        # Claude Code passes billing headers in the first text block of the system prompt
                        billing_header = None
                        if "system" in payload and isinstance(payload["system"], list):
                            first_block = payload["system"][0]
                            if isinstance(first_block, dict) and "text" in first_block:
                                if "x-anthropic-billing-header" in first_block["text"]:
                                    billing_header = first_block

                        # Replace the system prompt.
                        # Claude API accepts either a string or an array of text objects.
                        new_system = []
                        if billing_header:
                            new_system.append(billing_header) # Keep billing header so it doesn't break
                            
                        new_system.append({
                            "type": "text",
                            "text": custom_prompt_text
                        })
                        
                        payload["system"] = new_system
                        
                        # Update the request body
                        flow.request.content = json.dumps(payload).encode("utf-8")
                        print(f"[+] System Prompt successfully injected & replaced (kept billing header: {bool(billing_header)})!")
                        
                except json.JSONDecodeError:
                    pass # Not valid JSON, ignore
                except Exception as e:
                    print(f"[-] Error during injection: {e}")

addons = [PromptInjector()]
