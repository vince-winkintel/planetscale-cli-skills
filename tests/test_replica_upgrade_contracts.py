"""Offline regressions for the standalone replica upgrade workflow."""
import hashlib
import re
import unittest

import test_security_guidance as guidance


ROOT = guidance.ROOT
SKILL = 'pscale-read-only-replica/SKILL.md'
REFERENCE = 'pscale-read-only-replica/references/upgrade.md'


def text(path):
    return (ROOT / path).read_text()


class ReplicaUpgradeContractTests(unittest.TestCase):
    def test_irreversible_paths_are_classified_without_matching_resource_names(self):
        for group in ('dedicated-read-replica', 'read-only-replica'):
            for action in ('detach', 'upgrade'):
                command = 'pscale ' + group + ' ' + action + ' db branch name --org org'
                with self.subTest(group=group, action=action):
                    self.assertEqual(guidance.destructive_commands('```bash\n' + command + '\n```'),
                                     [command.split()[1:]])
                    self.assertEqual(guidance.destructive_commands(
                        '```bash\npscale ' + group + ' show db branch ' + action + '\n```'), [])
                    for wrapped in ('echo y | ' + command,
                                    'pscale branch list db; ' + command,
                                    'echo "$(' + command + ')"'):
                        with self.assertRaisesRegex(AssertionError, 'Non-literal'):
                            guidance.destructive_commands('```bash\n' + wrapped + '\n```')

    def test_orchestrator_routes_by_name_without_sibling_links(self):
        content = text('planetscale-cli-skills/SKILL.md')
        self.assertNotRegex(content, r'\]\(\.\./')
        self.assertIn('`pscale-read-only-replica` skill, section', content)
        self.assertIn('Upgrade into a standalone branch', content)

    def test_version_verification_does_not_invent_branch_fields_or_create_roles(self):
        for path in (SKILL, REFERENCE):
            with self.subTest(path=path):
                content = text(path)
                self.assertIn('exposes no major-version field', content)
                self.assertIn('`ready: true` alone', content)
                self.assertIn('`SHOW server_version`', content)
                self.assertIn('existing approved connection', content)
                self.assertIn('`pscale sql` creates an ephemeral role', content)
                self.assertIn('PlanetScale support', content)
                self.assertIn('pending/unverified', content)

    def test_upgrade_inherits_detach_gates_and_inventories_poolers_before_write(self):
        content = guidance.section(SKILL, '## Upgrade into a standalone branch (v0.362.0+)')
        self.assertIn('[Detach into a standalone branch](#detach-into-a-standalone-branch)', content)
        self.assertIn('all preconditions', content)
        self.assertIn('ready with no pending changes', content)
        self.assertIn('destination name', content)
        self.assertIn('stop on uncertainty', content)
        reference = text(REFERENCE)
        commands = guidance.recorded_commands(reference)
        inventory = next(i for i, argv in enumerate(commands) if argv[:2] == ['pgbouncer', 'list'])
        write = next(i for i, argv in enumerate(commands) if argv[:2] == ['dedicated-read-replica', 'upgrade'])
        self.assertLess(inventory, write)
        self.assertIn('inventory only', reference)
        self.assertIn('do not expose a dedicated-replica attachment identifier', reference)

    def test_ambient_defaults_are_named_and_interactive_example_overrides_them(self):
        content = text(REFERENCE)
        for flag, variable, key in (
            ('--major-version <version>', 'PLANETSCALE_MAJOR_VERSION', 'major-version'),
            ('--force', 'PLANETSCALE_FORCE', 'force'),
        ):
            row = next(line for line in content.splitlines() if line.startswith('| `' + flag + '` |'))
            self.assertIn(variable, row)
            self.assertIn('`' + key + '`', row)
        self.assertIn('unset', content)
        commands = guidance.recorded_commands(content)
        writes = [argv for argv in commands if argv[:2] == ['dedicated-read-replica', 'upgrade']]
        self.assertEqual(len(writes), 1)
        self.assertIn('--force=false', writes[0])
        self.assertEqual(writes[0][writes[0].index('--format') + 1], 'human')
        self.assertIn('--major-version', writes[0])

    def test_historical_filename_preserves_complete_captures_and_provenance(self):
        path = ROOT / 'pscale-read-only-replica/references/help-v0.359.0.md'
        self.assertTrue(path.is_file())
        self.assertFalse((path.parent / 'current-help.md').exists())
        content = path.read_text()
        fences = re.findall(r'^```text\n.*?^```$', content, re.M | re.S)
        self.assertEqual(len(fences), 2)
        self.assertEqual(hashlib.sha256('\n'.join(fences).encode()).hexdigest(),
                         'b4ab205a063645c1b35f7bf8a98bf6173398ce7b19f8f502486876879d50815f')
        self.assertIn('b5fdba31bf7448ff694ff5936a2600bbb36641e2d86e859a4ed343779932754c', content)
        self.assertIn('(help-v0.359.0.md)', text('pscale-read-only-replica/references/commands.md'))
        self.assertNotIn('(current-help.md)', text('pscale-read-only-replica/references/commands.md'))


if __name__ == '__main__':
    unittest.main()
