# Historical dedicated-replica help (v0.359.0)

This historical parent inventory predates v0.362.0 upgrade. See the [source-backed upgrade contract](upgrade.md) for canonical and deprecated `read-only-replica upgrade` linkage; no new binary capture is claimed.

Complete help from the official checksum-verified PlanetScale CLI v0.359.0 macOS arm64 binary, commit `6584f46570b419dfadf57e20ffcdf0293615a89a`. Captured with empty credential-free HOME/XDG/cwd, `NO_COLOR=1` and `TERM=dumb`; only help/version were run. Nested network-denial sandbox was unavailable; these captures do not claim network isolation or live API acceptance. Only trailing horizontal padding is removed. Older help in [commands.md](commands.md) retains its historical bytes and provenance. Captured examples are upstream reference text, not permission to run mutations or bypass local gates.

[Official release](https://github.com/planetscale/cli/releases/tag/v0.359.0); archive `pscale_0.359.0_macOS_arm64.tar.gz` SHA-256 `b5fdba31bf7448ff694ff5936a2600bbb36641e2d86e859a4ed343779932754c`; binary SHA-256 `4ae54b4ea4b536b5918f277d577f54613c8512390b266d29b331121030280d25`. The archive matches the published `pscale_0.359.0_checksums.txt` and release asset digest.

## pscale dedicated-read-replica --help

<!-- capture: dedicated-read-replica__help.stdout -->
```text
Manage dedicated read replicas for a PostgreSQL database branch.

Dedicated read replicas provide dedicated capacity for queries that can
tolerate replication lag. They accept read traffic only.

This command is only available for PostgreSQL databases.

Usage:
  pscale dedicated-read-replica [command]

Available Commands:
  create      Create a dedicated read replica
  delete      Delete a dedicated read replica
  detach      Detach a dedicated read replica into a standalone branch
  list        List dedicated read replicas for a Postgres branch
  show        Show a dedicated read replica
  update      Update a dedicated read replica

Flags:
  -h, --help[=true|false]   help for dedicated-read-replica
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

Use "pscale dedicated-read-replica [command] --help" for more information about a command.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale dedicated-read-replica detach --help

<!-- capture: dedicated-read-replica__detach__help.stdout -->
```text
Detach a dedicated read replica from its branch and promote it to a
standalone branch of the database.

The new branch keeps the replica's name, region, cluster size, replica count,
storage configuration, and parameters, and receives a copy of the source
branch's roles. The dedicated read replica no longer exists once it is
detached. This cannot be undone.

The replica must be ready with no pending changes, and any dedicated
PgBouncers attached to it must be deleted first.

This command is only available for PostgreSQL databases.

Usage:
  pscale dedicated-read-replica detach <database> <branch> <name> [flags]

Flags:
      --force[=true|false]   Detach a dedicated read replica without confirmation
  -h, --help[=true|false]    help for detach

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
