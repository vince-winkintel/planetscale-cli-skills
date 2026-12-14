# Vitess keyspace resize contract

`pscale keyspace resize <database> <branch> <keyspace>` accepts `--cluster-size`, `--additional-replicas`, and **CLI v0.363.0+** `--rdonly-replicas <uint>`. Only the new flag and read-only-count output require this minimum; existing resize/status/cancel commands retain their earlier compatibility. This is an authored source contract, not a captured help inventory.

## Target, eligibility, and effective values

`--rdonly-replicas` sets read-only replicas **per shard in the primary region**, for `@rdonly` traffic. It is distinct from `--additional-replicas` (extra ordinary replicas per shard, above the help's two included production replicas), remote `keyspace read-only-regions ... --replicas`, PostgreSQL dedicated read replicas, and Neki `--read-only-replicas`. The keyspace parent describes Vitess-only support; the new flag's help restricts it to production branches without read-only regions. The resize handler does not fetch the database/branch/keyspace to enforce those conditions locally: confirm eligibility before submission and respect API rejection. Do not use these internal-keyspace replica flags for external keyspaces, or remove regions to work around an eligibility error. Sources: [parent registration](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/keyspace.go#L11-L36), [resize handler and flag help](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize.go#L35-L111).

| Effective flag state | Request field | Meaning |
| --- | --- | --- |
| Not marked changed | `rdonly_replicas` omitted | Preserve the existing count; the declared zero default is not sent |
| `--rdonly-replicas 0` | `"rdonly_replicas": 0` | Request removal of all primary-region read-only replicas on this keyspace |
| `--rdonly-replicas 2` | `"rdonly_replicas": 2` | Request two read-only replicas per shard |

`--rdonly-replicas` is a `uint`: negative, fractional, nonnumeric and out-of-range unsigned values fail parsing. This type check does not establish a service-supported maximum, capacity, production eligibility, or readiness. The handler contains no at-least-one-change check and can send an empty object; do not use an empty resize as a probe.

Changed `--additional-replicas` and `--cluster-size` can be combined with the new count, becoming `extra_replicas` and `cluster_size`. `--additional-replicas` is a signed `int` cast to `uint` without a range check: a negative count wraps instead of being rejected locally. Require an approved nonnegative value whenever set, including through environment or configuration. Approve the entire effective request. Sources: [changed-flag handling](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize.go#L35-L111), [request model](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/planetscale/keyspaces.go#L178-L208).

Shell omission alone is insufficient. Root initialization presets nonempty environment/user-config values via `Flags().Set`, which marks a flag `Changed`. Review only the relevant nonsecret effective values: `PLANETSCALE_RDONLY_REPLICAS` / `rdonly-replicas`, `PLANETSCALE_ADDITIONAL_REPLICAS` / `additional-replicas`, and `PLANETSCALE_CLUSTER_SIZE` / `cluster-size`, plus exact organization and trusted API/config selection. An inherited zero can request removal. Explicit argv wins; to preserve a count, deliberately neutralize unapproved defaults so the flag remains unchanged—do not pass zero as a neutral value or dump credential-bearing configuration. Sources: [root environment setup](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/root.go#L461-L511), [presetRequiredFlags](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/root.go#L554-L579).

## Request and read-back

Before any write, confirm the exact organization/database/production branch/internal keyspace, current shard count, capacity, and absence of read-only regions. Inventory `@rdonly` users, dumps and routing dependencies; approve desired count per shard, total capacity/cost and availability impact. A reduction, especially zero, requires explicit removal authorization and a verified remaining read path. Changing client routing or removing regions is a separately approved operation. Resize and cancel have no local confirmation prompt.

```bash
# Inspect the exact target and region inventory first
pscale database show <database> --org <org> --format json
pscale branch show <database> <branch> --org <org> --format json
pscale keyspace show <database> <branch> <keyspace> --org <org> --format json
pscale keyspace read-only-regions <database> <branch> <keyspace> --org <org> --format json

# Only after effective-value review and exact-target/cost/routing approval
pscale keyspace resize <database> <branch> <keyspace> --org <org> --rdonly-replicas 2 --format json

# Follow the request, then verify actual capacity and application routing/health
pscale keyspace resize status <database> <branch> <keyspace> --org <org> --format json
pscale keyspace show <database> <branch> <keyspace> --org <org> --format json
```

For separately approved removal after checking replacement read capacity and routing, use `--rdonly-replicas 0` on that same exact resize target and repeat both read-backs. Do not automatically retry an ambiguous submission or cancel another operator's request. For an explicitly approved cancellation of the identified queued request, use `pscale keyspace resize cancel <database> <branch> <keyspace> --org <org>` and re-read status and keyspace capacity; cancellation is not rollback of an already applied resize.

Require `--format json` on `keyspace resize`, `keyspace resize status` and `keyspace show` for this workflow:

- **Submit:** The client sends `PUT /v1/organizations/{org}/databases/{database}/branches/{branch}/keyspaces/{keyspace}/resizes` with only changed request fields. Save the `id` from the returned `KeyspaceResizeRequest`. Success means acceptance, not readiness. There is no wait flag or polling loop.
- **Match the request:** `status` sends `GET` to the same path and returns the **first item** of `data`, not a lookup by request ID. Require a nonempty `id` matching the submission before interpreting `state`. If either ID is missing or they differ, stop and reconcile; state alone may describe another request. An empty list maps to not-found, which the CLI reports as missing database/branch/keyspace; it does not prove the target is absent.
- **Verify the result:** `show` sends `GET` to the keyspace path. Check `rdonly_replicas` and any approved `extra_replicas` against the requested counts, require `resize_pending` and `resizing` to be false and `ready` true, and verify dependent health. Never infer completion from the human or CSV defaults below.
- **If canceling:** `cancel` sends `DELETE` to the resizes path with no body or request ID. Recheck the approved queued request immediately beforehand. Check the exit status and repeat both JSON read-backs; do not retry because stdout is empty.

Sources: [HTTP methods, paths and status selection](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/planetscale/keyspaces.go#L450-L519), [keyspace GET](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/planetscale/keyspaces.go#L330-L347), [keyspace model](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/planetscale/keyspaces.go#L12-L32), [status handling](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize_status.go#L12-L51).

## Output contract

| Command | Human | JSON | CSV |
| --- | --- | --- | --- |
| `keyspace resize` | `Successfully saved changes to keyspace ….`; no ID | Decoded resize model with `id` | Display wrapper with `ID` |
| `keyspace resize status` | `RDONLY REPLICAS` and `PREVIOUS RDONLY REPLICAS`; no ID column | Decoded resize model with `id` and `state` | Display wrapper with `ID` |
| `keyspace show` (also list conversion) | `RDONLY REPLICAS` populated; `PENDING RESIZE` and `EXTRA REPLICAS` unpopulated (`false` and `0`); no `ready` | Decoded keyspace model including `resize_pending`, `extra_replicas` and `ready` | `PendingResize` and `ExtraReplicas` unpopulated (`false` and `0`); no `Ready` |
| `keyspace resize cancel` | `Canceled resize for … keyspace` | Empty stdout on success; check exit status | Empty stdout on success; check exit status |

Cancel uses [human confirmation text](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize_cancel.go#L43-L46), not a resource. The [printer discards that text outside human mode](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/printer/printer.go#L96-L124).

In the resize/status wrapper, an unset `ReadOnlyReplicas` pointer becomes an empty string: human output renders **`n/a`**, CSV an empty field. An explicit zero renders **`0`** in both, meaning a requested removal, not an unset value. JSON marshals the original decoded model with `rdonly_replicas: null` for unset and numeric `0` for removal, not the wrapper's string. `previous_rdonly_replicas` is a plain `uint`: zero is displayed as zero, and an omitted/null API value decodes to zero, so it cannot distinguish unknown history from a measured zero. Keyspace show/list count is a plain `uint64`, with the same absence/null-to-zero limitation; interpret it alongside compatible server support and state. Sources: [resize wrapper](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize.go#L14-L32), [conversion and JSON/CSV methods](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize.go#L116-L146), [response types](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/planetscale/keyspaces.go#L190-L209), [keyspace conversion](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/keyspace.go#L40-L125).

JSON preserves the original **decoded model**, not arbitrary raw HTTP bytes or unknown fields. It includes raw cluster names, prior values, actor and timestamps. Human/CSV use display conversions (cluster slug and millisecond times); the current resize converter does not populate the wrapper's previous cluster size or ordinary previous-replica fields. Use JSON for those comparisons. A successful status command only means a record was fetched; it does not require a completed state. Sources: [resize result selection and conversion](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize.go#L91-L146), [status output](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/cmd/keyspace/resize_status.go#L36-L47), [printer format dispatch](https://github.com/planetscale/cli/blob/b30c55664beaf389c26ecd9712f14603a9ff1a20/internal/printer/printer.go#L205-L243).

## Troubleshooting

- Unknown `--rdonly-replicas`: verify CLI v0.363.0+ and direct resize help; retained historical inventories are not the current flag contract.
- Invalid unsigned value: correct only to the approved nonnegative integer; zero is removal, never a generic fallback.
- Eligibility or capacity rejection: recheck Vitess, production/internal target, read-only-region inventory, and service limits. Do not remove regions or alter routing as automatic remediation.
- `n/a`, null, or unexpected zero: distinguish request omission, explicit removal, and plain-count decoding; compare JSON request status with keyspace show and independent state evidence.
- Missing status or ambiguous write: inspect the exact keyspace and request identity before any retry. Empty history can produce the missing-target message. Do not treat a success sentence or exit zero as readiness.
