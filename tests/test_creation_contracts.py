"""Offline creation-workflow regressions; commands only reach a recording stub."""
import unittest

import test_security_guidance as guidance


ROOT = guidance.ROOT


class CreationContractTests(unittest.TestCase):
    def test_agent_creation_examples_require_confirmation_capable_cli(self):
        for path in ('pscale-insights/SKILL.md',
                     'pscale-insights/references/agent-commands.md'):
            text = (ROOT / path).read_text()
            with self.subTest(path=path):
                self.assertIn('pscale version', text)
                self.assertIn('pscale insights agent runs create --help', text)
                self.assertIn('v0.354.0–v0.357.x', text)
                self.assertIn('upgrade', text)
                self.assertIn('v0.358.0 or later', text)
        text = guidance.section('pscale-insights/SKILL.md',
                                '## Insights Agent runs and schedules')
        creates = [argv for argv in guidance.recorded_commands(text)
                   if argv[:4] == ['insights', 'agent', 'runs', 'create']]
        self.assertEqual(len(creates), 2)
        for argv in creates:
            self.assertIn('--force=false', argv)
            self.assertEqual(argv[argv.index('--format') + 1], 'human')
            self.assertEqual(argv[argv.index('--org') + 1], 'fixture-org')

    def test_headless_creation_hands_off_without_automating_confirmation(self):
        for path in ('pscale-insights/SKILL.md',
                     'pscale-insights/references/agent-commands.md'):
            text = (ROOT / path).read_text()
            with self.subTest(path=path):
                for phrase in ('headless', 'own terminal', 'stdin', 'stdout',
                               'stderr', 'Do not manufacture a TTY', 'expect scripts',
                               'keystrokes', 'human handoff', 'independently'):
                    self.assertIn(phrase, text)

    def test_create_output_contract_does_not_authorize_force(self):
        for path in ('pscale-insights/SKILL.md',
                     'pscale-insights/references/agent-commands.md'):
            text = (ROOT / path).read_text()
            with self.subTest(path=path):
                self.assertIn('JSON/CSV creation requires effective `force=true`', text)
                self.assertIn('runs show --format json', text)
                self.assertIn('human-terminal creation', text)

    def test_recommended_deployment_reads_exact_cutover_intent_before_deploy(self):
        text = guidance.section('pscale-deploy-request/SKILL.md',
                                '### Complete Schema Migration (Recommended)')
        commands = guidance.recorded_commands(text)
        create = next(argv for argv in commands if argv[:2] == ['deploy-request', 'create'])
        self.assertIn('--enable-auto-apply=true', create)
        self.assertIn('--disable-auto-apply=false', create)
        self.assertEqual(create[create.index('--into') + 1], 'main')
        show = ['deploy-request', 'show', 'my-database', 'fixture-number',
                '--org', 'fixture-org', '--format', 'json']
        deploy = ['deploy-request', 'deploy', 'my-database', 'fixture-number',
                  '--org', 'fixture-org']
        self.assertLess(commands.index(create), commands.index(show))
        self.assertLess(commands.index(show), commands.index(deploy))
        self.assertIn('require deployment.auto_cutover=true', text)
        for argv in commands:
            self.assertEqual(argv[argv.index('--org') + 1], 'fixture-org')

    def test_other_deployment_workflows_keep_the_readback_gate(self):
        for heading in ('### Review Before Deploy', '## Integration with Drizzle'):
            text = guidance.section('pscale-deploy-request/SKILL.md', heading)
            commands = list(guidance.command_lines(text))
            show = next(i for i, cmd in enumerate(commands)
                        if 'deploy-request show' in cmd and '--format json' in cmd)
            deploy = next(i for i, cmd in enumerate(commands) if 'deploy-request deploy' in cmd)
            with self.subTest(heading=heading):
                self.assertLess(show, deploy)
                self.assertIn('approved cutover intent', text)

    def test_false_cutover_needs_dashboard_corroboration(self):
        for path in ('pscale-deploy-request/SKILL.md',
                     'pscale-deploy-request/references/commands.md'):
            text = (ROOT / path).read_text()
            with self.subTest(path=path):
                for phrase in ('plain', 'boolean' if path.endswith('SKILL.md') else 'bool',
                               'true is a definite mismatch',
                               'corroborate false', 'dashboard',
                               'For intended automatic cutover, require true',
                               'corroboration is unavailable'):
                    self.assertIn(phrase, text)
                self.assertRegex(text, r'omitted/null|omits or nulls')

    def test_filewide_capture_provenance_precedes_operational_sections(self):
        for path, declaration, heading in (
            ('pscale-deploy-request/references/commands.md',
             'The v0.344.0 help captures', '## Creation auto-apply semantics'),
            ('pscale-insights/references/commands.md',
             'Unless a section says otherwise', '## Human-output Insights Agent suggestions'),
        ):
            text = (ROOT / path).read_text()
            with self.subTest(path=path):
                self.assertLess(text.index(declaration), text.index(heading))
                self.assertEqual(text.count(declaration), 1)


if __name__ == '__main__':
    unittest.main()
