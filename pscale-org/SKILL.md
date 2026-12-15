---
name: pscale-org
description: Use when listing, showing, switching or updating PlanetScale organizations; reading SSO role/team history and cancelling approval requests; managing SSO, directory sync, domains, billing email, spend alerts or IdP-managed roles; inspecting or managing members, teams and custom roles; removing members; adding/removing team members; binding custom role slugs to members; or troubleshooting organization access. Triggers on pscale org, organization, switch org, list orgs, org update, SSO, SSO domain, domain verify, directory sync, spend alert, billing email, org member, member role, remove member, org team, team member, custom-role, custom-roles, custom role permissions, org role permissions, idp-sso-managed-roles.
---

# pscale org

CLI v0.364.0 adds scoped approval-request list/cancel. Read [approval requests](references/approval-requests.md) before cancelling a pending action; cancellation is a separately approved write, not approval of the underlying action.

CLI v0.364.0 adds sensitive SSO role/team history reads with endpoint-specific permissions. Read the [source-backed contract](references/sso-changes.md) for flags, formats, compatibility and approval boundaries. Historical help retains its original release; examples are not executed.

List, show, and switch organizations.

## Destructive-operation safety

These gates apply to every destructive example here, including deletion, demotion, protection removal, connection/transaction termination, deploy-request closure/revert, and cleanup. Command examples and CLI confirmation prompts are not authorization.

1. Inspect fresh state and confirm support for the target engine and installed CLI. Obtain explicit approval for the exact organization and, where applicable, database, branch, and resource ID/name, plus the operation and flags; use an explicit `--org` on every operation. Stop on unsupported operations or uncertain identity.
2. Check dependencies and availability: applications, active users, child resources, routing, pending changes, and the maintenance window. Do not infer that a stale, merged, or unused-looking resource is disposable.
3. Require a verified recovery path that survives the operation: confirm backup/export usability and retention, or tested replacement/recreation instructions, ownership, and recovery time. A backup name alone is not verification; stop if recovery cannot be established.
4. Execute only the approved action. Force flags, descendant deletion, demotion, and disabling protection require separate explicit approval; never add them to work around a refusal. For a known headless session, obtain approval for the required force flag up front, before attempting the operation; stop if that approval is absent or any attempt is refused.
5. Perform read-back verification of the exact target and dependent service health. Inspect pending/asynchronous outcomes before claiming completion. Authentication/network errors are not proof of absence; an ambiguous result requires investigation, not an automatic retry.

## Common Commands

```bash
# List all organizations
pscale org list

# Show current organization
pscale org show

# Switch organization
pscale org switch <org-name>

# List/show organization members
pscale org member list --org <org> --format json
pscale org member show <email-or-user-id> --org <org> --format json

# Update or remove a member only after explicit approval
pscale org member update <email-or-user-id> --org <org> --role member --format json
pscale org member remove <email-or-user-id> --org <org> --format json

# Update organization settings only after explicit approval
pscale org update --org <org> --billing-email billing@example.com --format json
pscale org update --org <org> --spend-alert --spend-alert-amount 2500 --format json

# Inspect SSO state and follow the returned next_steps deliberately
pscale org sso show --org <org> --format json
pscale org sso domain list --org <org> --format json

# Manage teams only after explicit approval for writes
pscale org team list --org <org> --format json
pscale org team show <team-id> --org <org> --format json
pscale org team create --org <org> --name <name> --description <description> --format json
pscale org team member add <team-id> <email-or-user-id> --org <org> --format json
```

## Database deletion policy

Before changing `--multiple-admins-required-for-database-deletion`, read the [two-admin policy contract](references/commands.md#two-admin-database-deletion-policy). CLI v0.359.0 adds this organization-wide requirement for approval from two admins; the update changes policy only. Use explicit boolean values, review inherited defaults, obtain exact-setting approval, and read back the result. Never disable it to work around a database deletion refusal.

## Workflows

### Switch Between Organizations

```bash
# View current org
pscale org show

# List available orgs
pscale org list

# Switch to different org
pscale org switch my-other-org

# Verify switch
pscale database list --org my-other-org
```

### Inspect organization members

`pscale org member list` is read-only and paginated. Use `--query` to filter by name or email prefix, and page through large organizations with `--page`/`--per-page`. `show`, `update`, and `remove` accept either an email address or the `USER_ID` from `list`.

```bash
pscale org member list --org <org> --page 1 --per-page 100 --format json
pscale org member list --org <org> --query <name-or-email-prefix> --format json
pscale org member show <email-or-user-id> --org <org> --format json
```

### Update or remove members

Only organization admins can update another member's role or remove someone else. Nobody can change their own role. A member can remove themselves from the organization, but the last admin cannot be removed. Assignable roles are built-in `admin`, `member`, `analyst`, or a custom-role slug (custom-role support requires CLI v0.357.0). Inspect the exact custom role before binding; flag acceptance does not validate the slug or grant permission.

```bash
# Inspect the target first
pscale org member show <email-or-user-id> --org <org> --format json

# After explicit approval for the exact member and role
pscale org member update <email-or-user-id> --org <org> --role analyst --format json

# After explicit approval for the exact member and cleanup flags
pscale org member remove <email-or-user-id> --org <org> \
  --delete-passwords \
  --delete-service-tokens \
  --format json

# Verify after the write
pscale org member show <email-or-user-id> --org <org> --format json
pscale org member list --org <org> --format json
```

Treat updates and removals as external access-control writes. `--force` on remove only skips the confirmation prompt; it is not approval. Do not use `--delete-passwords` or `--delete-service-tokens` when removing yourself.

### Leaving the organization

CLI v0.356.0 resolves self-removal via the current-user endpoint before member listing: exact user ID or case-insensitive current email skips listing; failed/nonmatching lookup falls back to the member resolver. This fixes leaving without member-list permission, not permission to remove other users. `org member remove` and alias `rm` still require explicit `--org`; the last admin cannot leave. Confirm identity, organization, access loss, remaining administration and recovery, and obtain explicit exact-scoped removal approval. Never use password/service-token cleanup flags on self-removal. Headless `--force` requires separate advance approval. Verify the returned organization/user ID and arrange independent read-back by an authorized remaining admin or approved UI, since the departed user can lose list/show access. An access error alone is not verification. See the [self-removal contract](references/commands.md#self-removal-resolution).

### Manage custom roles

The entire `org custom-role` group (`list`, `show`, `create`, `update`, `delete`) and member binding by custom-role slug require CLI v0.357.0. Use `org custom-role list/show` with explicit `--org` to discover exact slugs and full permission objects before writes; IDs and display names are not slug substitutes. Permission updates replace the complete set and must include `show_organization`; validation is server-side. Root initialization can supply unset flags from `PLANETSCALE_*` environment or user configuration, so omitted argv does not prove a field is omitted. Inspect effective nonsecret name/description/permissions/force values and neutralize unapproved defaults before approval; stop if the exact write cannot be established. Inspect existing member bindings and IdP role management, obtain explicit approval for every exact role/permission or member-binding change, and preserve administration/recovery. Create/update do not prompt. Deletion `--force` needs separate advance approval. Compare fresh role and member readbacks; access errors are not proof of deletion or successful binding. See the self-contained [custom-role contract](references/custom-roles.md) for flags, pagination, explicit-empty behavior, output and verification limits.

### Update organization settings

`pscale org update` selects update inputs from effective changed flags, not argv alone: root initialization can preset unset flags from `PLANETSCALE_*` environment or trusted user configuration and mark them changed. It can change billing email, identity-provider-managed-role behavior, and billing spend alerts, including the coupled effects described below. Inspect the effective nonsecret billing-email, IdP-role, spend-alert and amount settings; neutralize unapproved noncredential defaults with approval or stop. These are organization-wide settings; confirm the exact target organization and complete proposed diff, and obtain explicit approval before running the update. Never dump credential-bearing configuration or environment.

```bash
# Optional: confirms only the locally active organization name; it does not inspect settings
pscale org show --format json

# After approval for the exact org and values
pscale org update --org <org> \
  --billing-email billing@example.com \
  --spend-alert \
  --spend-alert-amount 2500 \
  --format json

# Verification: the update's JSON response above returns the resulting settings;
# `pscale org show` only prints the locally active org name and rejects --org
```

`--idp-sso-managed-roles` controls roles from the SSO profile; `--idp-managed-roles` controls roles from directory sync. They are mutually exclusive when enabled: enabling either one explicitly turns the other off, and enabling both in one command is rejected. Passing one as `false` leaves the other setting unchanged. `--spend-alert-amount` must be a valid monthly amount. Do not claim that disabling spend alerts clears the stored amount; the CLI validates contradictory combinations rather than silently dropping them.

### Manage organization SSO

Always pass an explicit `--org` for SSO commands instead of relying on the locally active organization. Start with the read-only status command and prefer JSON so resource IDs, `domain_verification_url`, and generated `next_steps` remain available. Treat `next_steps` as state-aware guidance to review, not as commands to execute without the same approval gates as direct requests.

```bash
# Read-only inventory
pscale org sso show --org <org> --format json
pscale org sso domain list --org <org> --format json
pscale org sso domain show <domain-id> --org <org> --format json

# After explicit approval, enable SSO
pscale org sso enable --org <org> --format json

# If enable returns domain_verification_url, open it in an approved browser flow.
# Prefer --wait: it waits for a new domain ID, then polls that domain to a terminal state.
pscale org sso domain verify --org <org> --format json \
  --wait --wait-timeout 10m

# Configure the identity provider only after a domain is verified
pscale org sso configure --org <org> --format json

# Enable directory sync only after the SSO profile is configured
pscale org sso directory enable --org <org> --format json

# Choose exactly one approved source for organization role management
pscale org update --org <org> --idp-sso-managed-roles=true --format json
pscale org update --org <org> --idp-managed-roles=true --format json
```

`configure`, `directory enable`, and `domain verify` return `portal_url`, `browser_opened`, and `next_steps`. If `browser_opened` is false, open `portal_url` through the approved browser flow; do not treat URL creation as proof that the portal work completed. With `domain verify --wait --format json`, capture the portal payload from stderr; stdout is reserved for the final domain object, while the non-waiting JSON flow prints the portal payload to stdout. `enable --format json` does not open the verification portal and instead includes `domain_verification_url` when one is available. After each portal step, re-run `sso show`; after domain verification, also re-run `domain list` and `domain show <domain-id>`.

Without `--wait`, `domain verify` cannot identify the new domain because the portal call returns only a URL. With `--wait`, the CLI snapshots the existing domains, waits for a new domain ID to appear, and then polls it until `verified` or `failed`; a timeout or interrupted command is an unconfirmed outcome, so inspect `domain list` before retrying.

### Disable or remove SSO resources

Disabling SSO, disabling directory sync, and deleting a domain are access-control writes. Confirm the exact organization/domain, expected user impact, recovery plan, and resulting role-management source before approval. JSON/non-interactive execution requires `--force`; that flag only skips the prompt and is not approval.

```bash
# Inspect first
pscale org sso show --org <org> --format json
pscale org sso domain show <domain-id> --org <org> --format json

# Run exactly the approved destructive action
pscale org sso directory disable --org <org> --format json --force
pscale org sso domain delete <domain-id> --org <org> --format json --force
pscale org sso disable --org <org> --format json --force

# Verify the exact target afterward
pscale org sso show --org <org> --format json
pscale org sso domain list --org <org> --format json
```

Directory-sync disable removes non-admin directory members. Domain deletion can invalidate the SSO setup path, and SSO disable changes organization-wide authentication behavior. Never chain these operations from returned `next_steps`; apply one approved write at a time and read back the resulting state.

### Manage organization teams

Team commands are organization-scoped and paginated. List and show teams before changing membership or deleting anything.

```bash
pscale org team list --org <org> --page 1 --per-page 100 --format json
pscale org team show <team-id> --org <org> --format json
pscale org team member list <team-id> --org <org> --format json

# Writes require explicit approval for the exact org, team, and user/member
pscale org team create --org <org> --name <name> --description <description> --format json
pscale org team update <team-id> --org <org> --name <new-name> --format json
pscale org team member add <team-id> <email-or-user-id> --org <org> --format json
pscale org team member remove <team-id> <email-or-user-id> --org <org> --format json
pscale org team delete <team-id> --org <org>
```

Deleting a team or removing a team member can remove access and optionally delete passwords created through the team. Avoid `--force` unless non-interactive execution was explicitly approved, and verify the team/member list afterward. Team-member JSON output omits password metadata; do not infer credential cleanup from hidden fields.

## Troubleshooting

### Cannot see expected databases

**Solution:** Check current organization

```bash
pscale org show
pscale org switch <correct-org>
```

## Related Skills

- **pscale-auth** - Authentication and account management
- **pscale-database** - Organization-scoped database operations

## References

See `references/commands.md` for captured organization, member, update, and team help. See [references/custom-roles.md](references/custom-roles.md) for the source-backed custom-role and member-binding contract, and `references/sso-commands.md` for historical organization SSO help; use `references/sso-changes.md` for current history reads.
