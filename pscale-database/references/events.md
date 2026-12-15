# Stored database events

**CLI v0.364.0+**, source-backed; no new help capture or executed examples. `pscale database event list <database> --org <org> --type <event-type>` (`list` alias `ls`) reads newest-first stored events of one required nonempty type. Optional flags: `--branch <branch>`, `--starting-after <public-id>`, `--ending-before <public-id>`, and integer `--limit` (default 0, help maximum 100; positive values sent, server enforces eligibility/limits). Cursors are public IDs, not timestamps. There is no all-pages loop. Discover supported names with `pscale webhook event-types <database> --org <org>` (database event discovery requires v0.361.0+). [command](https://github.com/planetscale/cli/blob/454ff7f231bc18c71ff3918911a8c053ded059e2/internal/cmd/database/event.go) and [event-type discovery](https://github.com/planetscale/cli/blob/454ff7f231bc18c71ff3918911a8c053ded059e2/internal/cmd/webhook/event_types.go).

The client sends GET `/v1/organizations/<org>/databases/<database>/events`, forwarding type, optional branch and cursor filters, and returns only the response data array, not pagination metadata. JSON preserves each event's `id`, `occurred_at`, and `payload` (timestamp, event, organization, database, raw resource). Human/CSV show only ID, type and occurrence time; CSV timestamps are epoch milliseconds. Empty JSON is `[]`; human output explains no matching events. This is a sensitive read: resource payloads can contain private operational data. Keep scope and exports bounded; reading stored events does not create a webhook, redeliver an event or authorize acting on its payload. Not-found can also mean events are unavailable. [client and payload](https://github.com/planetscale/cli/blob/454ff7f231bc18c71ff3918911a8c053ded059e2/internal/planetscale/events.go).

```bash
# Read-only example, not executed
pscale database event list <database> --org <org> --type branch.ready --branch <branch> --limit 50 --format json
```
