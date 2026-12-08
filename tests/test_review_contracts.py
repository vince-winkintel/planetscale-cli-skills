"""Offline regressions for engine, credential and inspection guidance."""
import os
from pathlib import Path
import re
import unittest


ROOT = Path(os.environ.get('PSCALE_SKILLS_ROOT', Path(__file__).resolve().parents[1]))


def text(path):
    return (ROOT / path).read_text()


class ReviewContractTests(unittest.TestCase):
    def test_organization_policy_uses_independent_read_path(self):
        for path in ('pscale-org/references/commands.md',
                     'pscale-database/references/commands.md'):
            with self.subTest(path=path):
                content = text(path)
                self.assertIn('GET /v1/organizations/{org}', content)
                self.assertIn('separately approved read-only API', content)
                self.assertIn('rejects `--org`', content)
                self.assertNotIn('org show --org <org>', content)
                self.assertIn('`org list` omits', content)
                self.assertRegex(content, r'(?:absent|missing) field.*not.*false')
        org = text('pscale-org/references/commands.md')
        self.assertIn('do not run an update merely to inspect it', org)
        self.assertIn('approved independent read path', org)

    def test_seed_data_is_scoped_to_vitess_mysql(self):
        for path in ('pscale-branch/SKILL.md', 'planetscale-cli-skills/SKILL.md'):
            with self.subTest(path=path):
                content = text(path)
                self.assertIn('`--seed-data` is a Vitess/MySQL Data Branching workflow', content)
                self.assertRegex(content, r'populated PostgreSQL/Neki branch.*`--restore`.*`--restore-point`')
                self.assertNotIn('explicit seed-data workflows when contents are needed', content)
        branch = text('pscale-branch/SKILL.md')
        self.assertIn('without sending seed data', branch)
        self.assertIn('`PS-10` default instead of `PS_DEV`', branch)

    def test_dpop_mixed_version_warning_does_not_authorize_recovery(self):
        content = text('pscale-auth/references/dpop.md')
        for phrase in ('every `pscale` binary sharing that credential store',
                       '**v0.360.0 or later**', 'not backward compatible',
                       'including private-key material',
                       'If revocation errors', 'possible cause, not proof',
                       'Do not automatically re-login/logout',
                       'inspect or debug-dump credentials', 'user-controlled handling'):
            self.assertIn(phrase, content)
        skill = text('pscale-auth/SKILL.md')
        self.assertIn('every binary sharing the credential store', skill)
        self.assertIn('references/dpop.md', skill)

    def test_narrowing_any_rule_is_distinct_from_last_rule_deletion(self):
        content = text('pscale-database/SKILL.md')
        self.assertIn('Narrowing any rule, or removing a nonfinal rule, can block database access', content)
        self.assertIn('Deleting the last rule allows all IPs on all branches', content)
        self.assertNotIn('Removing or narrowing a nonfinal rule', content)

    def test_delete_has_complete_attributed_help(self):
        content = text('pscale-database/references/current-help.md')
        match = re.search(
            r'^## pscale database ip-restriction delete --help\n\n'
            r'<!-- capture: database__ip-restriction__delete__help.stdout -->\n'
            r'```text\n(.*?)^```$', content, re.M | re.S)
        if match is None:
            self.fail('Missing complete IP-restriction delete help capture')
        capture = match.group(1)
        for phrase in ('deleting the last remaining rule allows connections from all IPs on',
                       'delete <database> <entry-id> [flags]', 'Aliases:',
                       '--force[=true|false]', 'Global Flags:', 'Agents:'):
            self.assertIn(phrase, capture)
        self.assertIn('pscale_0.359.0_macOS_arm64.tar.gz', content)
        self.assertIn('b5fdba31bf7448ff694ff5936a2600bbb36641e2d86e859a4ed343779932754c', content)

    def test_expiry_warning_history_is_reference_only(self):
        content = text('pscale-service-token/references/commands.md')
        for phrase in ('**v0.356.0–v0.358.0:**', '**v0.359.0 onward:**',
                       'Service tokens will soon require an expiration. Pass --ttl with a number of seconds.',
                       'Service tokens need an expiration date. Pass --ttl with a number of seconds.',
                       'prefixes each with `Warning:`',
                       'do not rely on warning text as a stable machine-readable status'):
            self.assertIn(phrase, content)
        self.assertNotIn('Service tokens will soon require', text('pscale-service-token/SKILL.md'))

    def test_detach_discovery_preserves_historical_compatibility(self):
        skill = text('pscale-read-only-replica/SKILL.md')
        reference = text('pscale-read-only-replica/references/commands.md')
        for content in (skill, reference):
            self.assertIn('pscale dedicated-read-replica detach --help', content)
        self.assertIn('Parent-help absence alone does not prove it is unsupported', skill)
        self.assertIn('references/commands.md', skill)
        self.assertIn('v0.349.0 or later', reference)
        self.assertIn('**v0.349.0–v0.358.0**', reference)
        self.assertIn('hidden from parent help', reference)
        self.assertIn('**v0.359.0 makes it visible in parent help**', reference)
        self.assertIn('Visibility does not establish eligibility', reference)


if __name__ == '__main__':
    unittest.main()
