#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lake build Noetarium.Field.ArithmeticTensorFields
lake env lean AuditATF.lean
