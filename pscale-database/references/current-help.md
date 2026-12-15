# Current affected help

Historical help below remains attributed to its captured release and is not a current command inventory. See [events](events.md) for the source-backed v0.364.0 additions; no new binary capture is claimed.

Complete help from the official checksum-verified PlanetScale CLI v0.359.0 macOS arm64 binary, commit `6584f46570b419dfadf57e20ffcdf0293615a89a`. Captured with empty credential-free HOME/XDG/cwd, `NO_COLOR=1` and `TERM=dumb`; only help/version were run. Nested network-denial sandbox was unavailable; these captures do not claim network isolation or live API acceptance. Only trailing horizontal padding is removed. Older help in [commands.md](commands.md) retains its historical bytes and provenance. Captured examples are upstream reference text, not permission to run mutations or bypass local gates.

[Official release](https://github.com/planetscale/cli/releases/tag/v0.359.0); archive `pscale_0.359.0_macOS_arm64.tar.gz` SHA-256 `b5fdba31bf7448ff694ff5936a2600bbb36641e2d86e859a4ed343779932754c`; binary SHA-256 `4ae54b4ea4b536b5918f277d577f54613c8512390b266d29b331121030280d25`. The archive matches the published `pscale_0.359.0_checksums.txt` and release asset digest.

The added IP-restriction delete capture and re-verification of every fence in this file use that same checksum-verified v0.359.0 binary, empty credential-free HOME/XDG/cwd, `NO_COLOR=1`, `TERM=dumb` and `PSCALE_NO_UPDATE_NOTIFIER=1`. Only help/version were run; no live resource mutation or network-isolation claim is implied.

## pscale database --help

<!-- capture: database__help.stdout -->
```text
Create, read, update, delete, and dump/restore databases

Usage:
  pscale database [command]

Aliases:
  database, db

Available Commands:
  aggressive-cutover Show or change aggressive cutover for a database
  create             Create a database instance
  delete             Delete a database instance
  dump               Backup and dump your database (Vitess databases only)
  ip-restriction     Manage Postgres IP restrictions
  list               List databases
  read-only-regions  List read-only regions for a database
  regions            List regions available to a database
  restore-dump       Restore your database from a local dump directory (Vitess databases only)
  show               Retrieve information about a database, including settings
  throttler          Show or update database throttler configuration
  update             Update a database's settings

Flags:
  -h, --help[=true|false]   help for database
      --org string          The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale database [command] --help" for more information about a command.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database create --help

<!-- capture: database__create__help.stdout -->
```text
Create a database instance

Usage:
  pscale database create <database> [flags]

Flags:
      --cluster-size pscale size cluster list   cluster size for Scaler Pro databases. Use pscale size cluster list to see the valid sizes.
      --engine string                           The database engine for the database. Supported values: mysql, postgresql, neki. Defaults to mysql. (default "mysql")
  -h, --help[=true|false]                       help for create
      --major-version string                    For Postgres or Neki databases, the Postgres major version to use. Defaults to the latest available major version.
      --max-storage int                         Maximum storage size in bytes for autoscaling
      --min-storage int                         Minimum storage size in bytes
      --region string                           region for the database
      --replicas int                            number of replicas for Postgres or Neki databases. Use 0 for single-node Postgres or 2 or more for HA.
      --wait[=true|false]                       Wait until the database is ready

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database update --help

<!-- capture: database__update__help.stdout -->
```text
Update a database's settings.

Only flags you pass are sent to the API. Boolean flags must be set explicitly,
for example --insights-raw-queries=true or --insights-raw-queries=false.

Flags marked "Vitess only" are rejected for PostgreSQL databases.

Usage:
  pscale database update <database> [flags]

Flags:
      --allow-data-branching[=true|false]                    Allow seeding branches with data (Vitess only)
      --allow-foreign-key-constraints[=true|false]           Allow foreign key constraints (Vitess only)
      --automatic-migrations[=true|false]                    Copy migration data to new branches and deploy requests (Vitess only)
      --default-branch string                                The default branch of the database (PostgreSQL and Vitess)
  -h, --help[=true|false]                                    help for update
      --insights-raw-queries[=true|false]                    Collect full SQL queries for Insights (Vitess only; PostgreSQL uses pgconf.pginsights.raw_queries)
      --migration-framework string                           Migration framework for the database (Vitess only)
      --migration-table-name string                          Migration table name for the database (Vitess only)
      --multiple-admins-required-for-deletion[=true|false]   Require approval from two admins to delete the database (PostgreSQL and Vitess)
      --new-name string                                      Rename the database (PostgreSQL and Vitess)
      --production-branch-web-console[=true|false]           Allow the web console on the production branch (PostgreSQL and Vitess)
      --require-approval-for-deploy[=true|false]             Require admin approval for deploy requests (Vitess only)
      --restrict-branch-region[=true|false]                  Limit branch creation to the database region (PostgreSQL and Vitess)

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database show --help

<!-- capture: database__show__help.stdout -->
```text
Retrieve information about a database, including settings

Usage:
  pscale database show <database> [flags]

Flags:
  -h, --help[=true|false]   help for show
  -w, --web[=true|false]    Open in your web browser

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database ip-restriction --help

<!-- capture: database__ip-restriction__help.stdout -->
```text
Manage IP restrictions for a PostgreSQL database.

IP restrictions are an allowlist of IPv4 CIDR ranges. With no rules, all
connections are allowed. When one or more rules exist, each connection must
match at least one rule (client IP in a CIDR range, role empty or matching
the login role, and database empty or matching the connection database).

Rules apply to all branches of the database, including branches created later,
and cannot be scoped to a single branch. This command is only available for
PostgreSQL databases.

Usage:
  pscale database ip-restriction [command]

Aliases:
  ip-restriction, cidr, cidrs

Available Commands:
  create      Create an IP restriction entry
  delete      Delete an IP restriction entry
  list        List IP restriction entries for a Postgres database
  show        Show an IP restriction entry
  update      Update an IP restriction entry

Flags:
  -h, --help[=true|false]   help for ip-restriction

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale database ip-restriction [command] --help" for more information about a command.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database ip-restriction list --help

<!-- capture: database__ip-restriction__list__help.stdout -->
```text
List IP restriction allowlist rules for a PostgreSQL database.

Rules apply to all branches of the database. When no rules exist, all
connections are allowed.

Usage:
  pscale database ip-restriction list <database> [flags]

Flags:
  -h, --help[=true|false]   help for list

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database ip-restriction show --help

<!-- capture: database__ip-restriction__show__help.stdout -->
```text
Show an IP restriction entry

Usage:
  pscale database ip-restriction show <database> <entry-id> [flags]

Flags:
  -h, --help[=true|false]   help for show

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database ip-restriction create --help

<!-- capture: database__ip-restriction__create__help.stdout -->
```text
Create an IP restriction allowlist rule for a PostgreSQL database.

At least one IPv4 CIDR is required (e.g. 192.168.1.0/24 or 203.0.113.10/32).
Rules are an allowlist and apply to all branches of the database (including
branches created later); they cannot be scoped to a single branch. Once any
rule exists, every connection must match at least one rule.

Scoping a rule with --role allows that role from the given CIDRs and does not
allow other roles to connect unless another rule matches them. --schema matches
the PostgreSQL logical database name in the connection startup packet (not a
schema within a database). Omit --schema or --role to allow all databases or
roles.

Usage:
  pscale database ip-restriction create <database> [flags]

Flags:
      --cidrs strings        IPv4 CIDR ranges to allow (required, repeatable or comma-separated) (required)
      --description string   Optional description for the IP restriction entry
  -h, --help[=true|false]    help for create
      --role string          PostgreSQL role to allow (omit for all roles)
      --schema string        PostgreSQL logical database name to allow (matches the connection database, not a schema; omit for all databases)

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database ip-restriction delete --help

<!-- capture: database__ip-restriction__delete__help.stdout -->
```text
Delete an IP restriction allowlist rule from a PostgreSQL database.

Rules apply to all branches of the database. Deleting a rule removes the access
it granted; deleting the last remaining rule allows connections from all IPs on
all branches.

Usage:
  pscale database ip-restriction delete <database> <entry-id> [flags]

Aliases:
  delete, rm

Flags:
      --force[=true|false]   Delete an IP restriction entry without confirmation
  -h, --help[=true|false]    help for delete

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale database ip-restriction update --help

<!-- capture: database__ip-restriction__update__help.stdout -->
```text
Update an IP restriction allowlist rule for a PostgreSQL database.

Only provided flags are changed. Rules are an allowlist and apply to all
branches of the database (including branches created later). --schema matches
the PostgreSQL logical database name in the connection startup packet (not a
schema within a database). Pass an empty --schema or --role to match all
databases or roles. Pass an empty --description to clear it.

Usage:
  pscale database ip-restriction update <database> <entry-id> [flags]

Flags:
      --cidrs strings        IPv4 CIDR ranges to allow (replaces the existing list)
      --description string   Description for the IP restriction entry (empty to clear)
  -h, --help[=true|false]    help for update
      --role string          PostgreSQL role to allow (empty for all roles)
      --schema string        PostgreSQL logical database name to allow (matches the connection database, not a schema; empty for all databases)

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --org string                The organization for the current user
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```
