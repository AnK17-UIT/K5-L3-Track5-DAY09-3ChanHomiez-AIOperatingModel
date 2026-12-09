#!/usr/bin/env bash
# Cài OPA bản mới nhất cho Codespaces/Linux (x86_64 hoặc arm64).
set -euo pipefail
case "$(uname -m)" in aarch64|arm64) f=opa_linux_arm64_static ;; *) f=opa_linux_amd64_static ;; esac
curl -fsSL -o /tmp/opa "https://openpolicyagent.org/downloads/latest/$f"
sudo install /tmp/opa /usr/local/bin/opa
opa version | head -1
