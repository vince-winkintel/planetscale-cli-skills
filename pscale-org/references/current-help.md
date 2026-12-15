# Current affected help

Historical help below remains attributed to its captured release and is not a current command inventory. See [sso-changes](sso-changes.md) for the source-backed v0.364.0 additions; no new binary capture is claimed.

Complete help from the official checksum-verified PlanetScale CLI v0.359.0 macOS arm64 binary, commit `6584f46570b419dfadf57e20ffcdf0293615a89a`. Captured with empty credential-free HOME/XDG/cwd, `NO_COLOR=1` and `TERM=dumb`; only help/version were run. Nested network-denial sandbox was unavailable; these captures do not claim network isolation or live API acceptance. Only trailing horizontal padding is removed. Older help in [commands.md](commands.md) retains its historical bytes and provenance. Captured examples are upstream reference text, not permission to run mutations or bypass local gates.

[Official release](https://github.com/planetscale/cli/releases/tag/v0.359.0); archive `pscale_0.359.0_macOS_arm64.tar.gz` SHA-256 `b5fdba31bf7448ff694ff5936a2600bbb36641e2d86e859a4ed343779932754c`; binary SHA-256 `4ae54b4ea4b536b5918f277d577f54613c8512390b266d29b331121030280d25`. The archive matches the published `pscale_0.359.0_checksums.txt` and release asset digest.

## pscale org --help

<!-- capture: org__help.stdout -->
```text
Manage organizations

Usage:
  pscale org [command]

Available Commands:
  custom-role Manage organization custom roles
  list        List the currently active organizations
  member      List, show, update, and remove organization members
  show        Display the currently active organization
  sso         Manage organization SSO
  switch      Switch the currently active organization
  team        Manage organization teams
  update      Update an organization's settings

Flags:
  -h, --help[=true|false]   help for org

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale org [command] --help" for more information about a command.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale org update --help

<!-- capture: org__update__help.stdout -->
```text
Update an organization's settings

Usage:
  pscale org update [flags]

Flags:
      --billing-email string                                          The billing email for the organization
  -h, --help[=true|false]                                             help for update
      --idp-managed-roles[=true|false]                                Whether the identity provider manages organization roles through directory sync
      --idp-sso-managed-roles[=true|false]                            Whether the identity provider manages organization roles through SSO
      --multiple-admins-required-for-database-deletion[=true|false]   Require approval from two admins to delete any database in the organization
      --org string                                                    The organization for the current user (required)
      --spend-alert[=true|false]                                      Enable or disable billing spend alerts
      --spend-alert-amount int                                        Monthly spend amount that triggers spend alerts

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```

## pscale org show --help

<!-- capture: org__show__help.stdout -->
```text
Display the currently active organization

Usage:
  pscale org show [flags]

Flags:
  -h, --help[=true|false]   help for show

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug[=true|false]        Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color[=true|false]     Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Agents: run "pscale --skill" to print the installable agent skill, "pscale agent-guide --format json" for machine-readable guidance, or "pscale help agents" to read the full guide.
```
