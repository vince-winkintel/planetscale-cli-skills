---
name: pscale-audit-log
description: Inspect PlanetScale organization audit events, read authentication-attempt pages/streams, and download filtered export archives. Use when investigating account activity, allowed or denied database logins, IP allowlist failures, usernames, branches, backend routes, or authentication timelines. Triggers on audit log, auth attempts, login failures, denied database connections, authentication export.
---

# pscale audit-log

CLI v0.364.0 adds sensitive authentication-attempt listing/following; export downloads remain private job and file writes. Read the [source-backed contract](references/auth-attempts-list.md) for flags, formats, compatibility and approval boundaries. Historical help retains its original release; examples are not executed.

Inspect organization audit events, read authentication-attempt pages/streams, and create private authentication-attempt exports.

## Common commands

```bash
# Existing organization audit events
pscale audit-log list --org <org> --format json

# After scope/path approval, export denied attempts for an explicit UTC interval
pscale audit-log auth-attempts download --org <org> \
  --start-at 2026-08-10T00:00:00Z --end-at 2026-08-11T00:00:00Z \
  --outcome deny --export-format jsonl \
  --output ./auth-attempts.zip
```

## Authentication-attempt exports

Download, including `--since`, named/local/date-only values and artifact formats, is available from CLI v0.313.0. Prefer explicit RFC3339 start/end for repeatable exports. [original download implementation](https://github.com/planetscale/cli/blob/18931e9b55281bb35894523c60e58e48bb6a1fe2/internal/cmd/auditlog/auth_attempts.go). See [compatibility and output boundaries](references/auth-attempts-list.md).

Choose exactly one time-window style:

- `--since <duration>` ending now, such as `24h`, `7d`, or `2w`; or
- `--start-at <time>` with optional exclusive `--end-at <time>`.

Named values (`now`, `today`, `yesterday`) and zone-less timestamps use the local timezone; the API request is normalized to UTC. For repeatable automation across hosts, prefer RFC3339 timestamps with an explicit offset.

```bash
# Explicit UTC interval
pscale audit-log auth-attempts download --org <org> \
  --start-at 2026-08-10T00:00:00Z \
  --end-at 2026-08-11T00:00:00Z \
  --outcome deny \
  --failure-reason bad_password \
  --export-format csv \
  --output ./denied-auth-attempts.zip

# Narrow to selected branches and source networks
pscale audit-log auth-attempts download --org <org> \
  --start-at 2026-08-04T00:00:00Z --end-at 2026-08-11T00:00:00Z \
  --branch <branch-public-id> \
  --source-ip 203.0.113.0/24 \
  --backend-route postgres \
  --output ./filtered-auth-attempts.zip
```

Supported export formats are `jsonl`, `csv`, and `parquet`. Human/CSV CLI output defaults the artifact to CSV; JSON CLI output defaults it to JSONL. Filters include outcome (`allow`, `deny`), failure reason, source IP/CIDR, branch, username, startup database, and backend route (`postgres`, `pgbouncer`, `unknown`). Most list filters repeat or accept comma-separated values; `--username` is repeatable and preserves commas as part of the username.

The command creates an export, waits for readiness, and downloads a ZIP archive. Authentication data can contain usernames, IP addresses, and operational evidence: write it only to an approved path, do not print raw ZIP bytes with `--output -` into chat/logs, and share it only through approved channels. Confirm organization, interval, and filters before requesting a broad export.

## References

See `references/commands.md` for the command and flag surface.
