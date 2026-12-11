# Dedicated read replica major-version upgrade

Source-backed **CLI v0.362.0 minimum**; this is authored guidance, not captured runtime help. Existing detach remains v0.349.0+, visible in parent help from v0.359.0. API eligibility remains separate from CLI availability.

## Command contract

`pscale dedicated-read-replica upgrade <database> <branch> <name> --major-version <version> --org <org>` identifies the source database, source branch and dedicated replica name in that order. The argument validator requires at least three positional values; the handler uses the first three and does not reject extras. Supply exactly those three. The shared group requires organization and authentication, and the handler rejects non-PostgreSQL databases before the upgrade request.

| Input | Declared default and behavior |
| --- | --- |
| `--major-version <version>` | Required string; declared default empty. Omission can inherit `PLANETSCALE_MAJOR_VERSION` or user-config `major-version`, satisfying the required-flag check; confirm both are unset before relying on a missing-flag failure. Always pass the approved version explicitly. The handler forwards it as `postgres_major_version`. There is no local numeric, nonempty, supported-version, or higher-than-current check beyond the required-flag mechanism. Confirm the supported target with the service; an example such as `18` is not an eligibility guarantee. |
| `--force` | Boolean, declared default false. Skips confirmation only. Omission can inherit `PLANETSCALE_FORCE` or user-config `force`; `true` bypasses the prompt. Confirm both are unset before relying on omission for confirmation, or explicitly override with `--force=false`. With effective force false, human output on a TTY requires typing `database/branch/name`; non-human output (including JSON/CSV) or a non-TTY refuses. Pass only approved flags. |
| `--org <org>` | Inherited organization selection; always pass the approved organization explicitly. |
| `--format json` | Inherited output selection (human by default). JSON returns the original Postgres **branch** model, not the dedicated-replica model; CSV uses the branch view. Human output reports the returned branch name and suggests `branch show`. |

There are no upgrade-specific size, replica-count, region, parameter, wait or rollback flags. The client makes one `POST /v1/organizations/{org}/databases/{database}/branches/{branch}/dedicated-read-replicas/{name}/upgrade` with JSON body `{"postgres_major_version":"<version>"}` and decodes a Postgres branch response. It does not call detach and branch upgrade separately or poll to completion. The deprecated `read-only-replica` group registers the same upgrade implementation and warns on stderr; it still uses the canonical `dedicated-read-replicas` API route, not an old `read-only-replicas/.../upgrade` endpoint. Prefer the canonical command. Direct discovery commands are `pscale dedicated-read-replica upgrade --help` and compatibility `pscale read-only-replica upgrade --help`; no new help capture is claimed.

## Effects, approval and read-back

The source-described server operation irreversibly detaches the replica into a standalone branch in the same database, retaining its name, region, cluster size, replica count, storage configuration and parameters, copying the source branch's roles, then upgrading the new branch. These are server-side expectations, not transformations enforced or independently verified by the client. The source branch itself is not the upgrade target. The dedicated replica ceases to exist after detachment, reducing the source branch's dedicated read capacity and changing routing/access context. Review retained capacity and ongoing cost, copied roles and writable standalone-branch access, application compatibility, remaining read paths and recovery before authorizing this operational write. This is not in-place replica maintenance or a read-only inspection. The client does not establish a specific service-token permission slug; confirm server authorization without broadening credentials to bypass refusal.

Apply the standalone skill's existing destructive-operation gates and all preconditions in [Detach into a standalone branch](../SKILL.md#detach-into-a-standalone-branch) to the exact organization/database/source branch/replica, destination name and target major version. Confirm the replica is ready with no pending changes and its name is suitable and does not collide with an existing branch. Attached dedicated PgBouncers must be absent; stop on uncertainty rather than deleting dependencies. The branch-wide `pgbouncer list` is inventory only: the CLI's PgBouncer/replica JSON models do not expose a dedicated-replica attachment identifier. For nonempty inventory, establish absence from an authoritative exact-replica control-plane record or PlanetScale support; do not infer it from names, regions or generic `target` values. The upgrade handler does not locally enforce those preconditions, nor does its help enumerate detach's PgBouncer rules; these are conservative operational gates, not a claim of local upgrade validation. Require a recovery path that survives detachment and the version transition. `--force` requires separate explicit approval up front for headless/JSON use and is never permission by itself.

```bash
# Inspect the exact source target and capacity before proposing a write
pscale dedicated-read-replica show <database> <branch> <name> --org <org> --format json
pscale branch show <database> <branch> --org <org> --format json
# Branch-wide inventory only: establish exact-replica attachment absence or stop
pscale pgbouncer list <database> <branch> --org <org> --format json

# Only after approval for irreversible detach-and-upgrade and these exact flags
# Operator confirms in their own terminal; explicit flags override ambient defaults
# Never automate the response; do not run a second form of this write
pscale dedicated-read-replica upgrade <database> <branch> <name> \
  --major-version <version> --org <org> --force=false --format human

# Use the actual returned branch name, not the source branch
pscale branch show <database> <returned-branch> --org <org> --format json
pscale dedicated-read-replica list <database> <branch> --org <org> --format json
```

For approved headless execution, replace `--force=false --format human` with separately approved `--force --format json` in the single upgrade invocation. Never supply prompt responses via pipes, redirected input, expect scripts or automated terminal input. The upgrade continues after return. Until it finishes, the new branch refuses backups, role creation and new dedicated read replicas according to the source contract. Do not attempt those writes as readiness probes.

Use bounded read-only `branch show` checks for exact returned-branch identity, `state` and `ready`. That CLI's Postgres model exposes no major-version field or distinct upgrade-completion indicator. A response, success message, `state: ready` or `ready: true` alone cannot prove the intended version and finished upgrade; the upstream HTTP fixture even returns `state: ready` with `ready: false`. Obtain exact-returned-branch version and completion evidence from the PlanetScale dashboard or PlanetScale support. Alternatively, run `SHOW server_version` through an existing approved connection to the returned branch's primary (not a replica endpoint), compare the actual major version with the approved target, and independently confirm upgrade completion with the service. A successful version query alone does not prove all upgrade work has finished. `pscale sql` creates an ephemeral role before running a read-only query and deletes it afterward; it is not a non-mutating completion probe during the role-creation restriction. Do not create credentials or weaken TLS as a workaround. If version/completion evidence is missing or ambiguous, report pending/unverified and stop rather than inventing a JSON field or retrying the write. Also verify copied access, routing, dependent health and remaining source capacity before reporting completion.

A not-found response is translated to either a missing named replica **or upgrades unavailable for the branch**; it does not prove absence. Other service errors use the shared error handler. On refusal or uncertain response, stop and inspect the returned/destination branch and source inventory before deciding what happened. Do not retry the irreversible write automatically or claim rollback of a partially completed server operation.

## Immutable evidence

- [CLI upgrade implementation](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/cmd/dedicatedreadreplica/upgrade.go)
- [Canonical and deprecated group registration](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/cmd/dedicatedreadreplica/dedicatedreadreplica.go)
- [HTTP request and response model](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/planetscale/postgres_read_only_replicas.go)
- [CLI tests (read as evidence, not executed here)](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/cmd/dedicatedreadreplica/dedicatedreadreplica_test.go)
- [HTTP client test and pending fixture](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/planetscale/postgres_read_only_replicas_test.go)
- [Confirmation behavior](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/printer/printer.go)
- [Branch rendering and original JSON model](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/cmd/branch/branch.go)
- [Postgres branch model (no major-version or upgrade-completion field)](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/planetscale/postgres_branches.go#L12-L30)
- [Environment/user-config loading and effective flag presets](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/cmd/root.go#L481-L577)
- [SQL connection role creation and cleanup](https://github.com/planetscale/cli/blob/9f872a7aa263a23e2490647ad5cd91d41938baa2/internal/sqlquery/sqlquery.go#L335-L410)
