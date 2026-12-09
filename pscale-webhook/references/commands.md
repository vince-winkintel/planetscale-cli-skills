## Source-backed event discovery and compatibility

Minimum CLI **v0.361.0** for `webhook event-types [database]`; this does not raise the minimum of existing webhook lifecycle commands or authorization-header support (already captured with v0.329.0). Confirm `pscale version` reports v0.361.0 or later and `pscale webhook event-types --help` shows usage `pscale webhook event-types [database] [flags]`, not parent-group help. Some older binaries print parent help and exit successfully for unknown subcommands: exit status alone does not establish support, and help text is not a JSON catalog. An older client cannot run this command; select an approved v0.361.0-or-later binary explicitly rather than assuming an unpinned installation has it. No webhook payload-version selection flag or version field is exposed by the reviewed create/update request models; CLI version selection is separate from server payload compatibility.

```bash
# Organization catalog, including engine support
pscale webhook event-types --org <org> --format json
# Use this database-specific catalog before selecting subscriptions
pscale webhook event-types <database> --org <org> --format json
```

These authenticated GET requests discover event types; they do not create/update a webhook or send a test event. No database argument returns organization-wide names, descriptions and optional `database_kinds` arrays in JSON (comma-joined in human/CSV); a database argument filters to events that database supports and uses name/description table columns. JSON preserves the API event model, including optional fields. Empty results are `[]` in JSON and an explanatory message in human output. A not-found error distinguishes organization from database scope; auth/network errors are not empty catalogs. Do not guess engine support from an organization-wide name or a historical static list.

Create/update only point their `--events` help at discovery; they do not fetch or validate the catalog automatically. Required arguments, required create `--url`, update's at-least-one-change check, and mutually exclusive header flags are CLI validation. URL validity, event eligibility and delivery remain server/receiver concerns. A validation error is not a successful write, and discovery is not approval to mutate. Obtain exact-target approval for creation, updates and delivery tests, then verify persisted non-secret state and receiver behavior separately.

Omission below means absent from both argv and effective environment/user-config defaults. The [root flag preset](https://github.com/planetscale/cli/blob/e6631dcd1e67c3cf0154502f7120fe0a6049547b/internal/cmd/root.go) can mark inherited values changed; explicit argv takes precedence. Review non-secret effective settings without reading credential stores, and explicitly select approved enabled/events/header intent rather than infer it from omitted argv.

Create omits `enabled` unless `--enabled` is explicitly selected: the displayed default `true` is not a promise that the client sends true. Use explicit `--enabled=true` or `--enabled=false` for approved intent. Omitted/empty create events are omitted from JSON, leaving server subscription defaults in control. Update sends only selected fields; omitted enabled preserves server state, explicit false disables delivery. A nonempty `--events` list replaces subscriptions; an empty list is omitted by `omitempty`, so `--events=""` does not reliably clear subscriptions. Confirm resulting state rather than infer an empty subscription set. Create's empty authorization header is omitted; update rejects an explicitly empty header and requires `--clear-authorization-header` to clear it. `--clear-authorization-header=false` alone performs no change and fails update validation.

Sources: [command](https://github.com/planetscale/cli/blob/e6631dcd1e67c3cf0154502f7120fe0a6049547b/internal/cmd/webhook/event_types.go), [create](https://github.com/planetscale/cli/blob/e6631dcd1e67c3cf0154502f7120fe0a6049547b/internal/cmd/webhook/create.go), [update](https://github.com/planetscale/cli/blob/e6631dcd1e67c3cf0154502f7120fe0a6049547b/internal/cmd/webhook/update.go), [GET routes and request models](https://github.com/planetscale/cli/blob/e6631dcd1e67c3cf0154502f7120fe0a6049547b/internal/planetscale/webhooks.go). This is source-backed prose; historical help below retains its original bytes and provenance. No new binary capture is claimed.

## Historical help (v0.329.0 capture)

All help fences below are exact output from the official, checksum-verified PlanetScale CLI v0.329.0 macOS arm64 release binary after normalizing only trailing whitespace. The archive SHA-256 is `2cc70050c1f7397ed1a5c272a5d1bbe1217803966717991466057ffc806c2f7b`.

## `pscale webhook`

```text
Create, list, and manage webhooks

Usage:
  pscale webhook [command]

Available Commands:
  create      Create a webhook for a database
  delete      Delete a webhook for a database
  list        List webhooks for a database
  show        Show a webhook for a database
  test        Send a test event to a webhook
  update      Update a webhook for a database

Flags:
  -h, --help         help for webhook
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale webhook [command] --help" for more information about a command.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## `pscale webhook create`

```text
Create a webhook for a database

Usage:
  pscale webhook create <database> [flags]

Flags:
      --authorization-header string   The complete Authorization header value, for example Bearer token
      --enabled                       Whether the webhook is enabled (default true)
      --events strings                Comma-separated list of events to subscribe to
  -h, --help                          help for create
      --url string                    The URL to send webhook events to (required) (required)

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## `pscale webhook update`

```text
Update a webhook for a database

Usage:
  pscale webhook update <database> <webhook-id> [flags]

Flags:
      --authorization-header string   The complete Authorization header value, for example Bearer token
      --clear-authorization-header    Remove the configured Authorization header
      --enabled                       Whether the webhook is enabled (default true)
      --events strings                Comma-separated list of events to subscribe to
  -h, --help                          help for update
      --url string                    The URL to send webhook events to

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## `pscale webhook list`

```text
List webhooks for a database

Usage:
  pscale webhook list <database> [flags]

Flags:
  -h, --help   help for list

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## `pscale webhook show`

```text
Show a webhook for a database

Usage:
  pscale webhook show <database> <webhook-id> [flags]

Flags:
  -h, --help   help for show

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## `pscale webhook delete`

```text
Delete a webhook for a database

Usage:
  pscale webhook delete <database> <webhook-id> [flags]

Flags:
  -h, --help   help for delete

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## `pscale webhook test`

```text
Send a test event to a webhook

Usage:
  pscale webhook test <database> <webhook-id> [flags]

Flags:
  -h, --help   help for test

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```
