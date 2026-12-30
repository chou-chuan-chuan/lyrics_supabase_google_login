"""Exercise the seven former CLI gates without rebuilding production fonts."""

from contextlib import ExitStack, redirect_stdout
import hashlib
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import ANY, Mock, call, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_hiragana_master_v2 as master
import checks.japanese.verify_hiragana_metrics as metrics
import checks.japanese.verify_kana_kanji_scale_balance as balance


class HiraganaCases(unittest.TestCase):
    def test_historical_cases(self):
        cases = {
            'ke_u_optical': 'けうこわ', 'maintainer_batch': 'あいさきとり',
            'o': 'お', 'su': 'す', 'u': 'う', 'ya': 'や', 'yoon_position': 'やゆよ',
        }
        self.assertEqual(master.CASES, cases)
        hashes = {suffix: hashlib.sha256(suffix.encode()).hexdigest() for suffix in ('.ttf', '.woff2')}

        def git_show(command, cwd):
            self.assertEqual(command[:2], ['git', 'show'])
            self.assertTrue(command[2].startswith(master.CASE_COMMIT + ':'))
            return Path(command[2]).suffix.encode()

        for case, characters in cases.items():
            with self.subTest(case=case), ExitStack() as stack:
                checks = Mock()
                stack.enter_context(redirect_stdout(io.StringIO()))
                stack.enter_context(patch.object(master, 'CASE_HASHES', hashes))
                stack.enter_context(patch.object(master.subprocess, 'check_output', git_show))
                checks.sources.side_effect = master.verify_sources
                stack.enter_context(patch.object(master, 'verify_sources', checks.sources))
                stack.enter_context(patch.object(balance, 'verify_derivatives', checks.derivatives))
                stack.enter_context(patch.object(balance, 'verify_font_scope', checks.scope))
                stack.enter_context(patch.object(master, 'verify_determinism', checks.rebuild))
                self.assertEqual(master.main(['--case', case]), 0)
                self.assertEqual(checks.mock_calls, [
                    call.sources(characters, historical_case=True),
                    call.derivatives(ttf=ANY), call.scope(ttf=ANY, woff2=ANY),
                ])
                paths = checks.scope.call_args.kwargs
                self.assertNotEqual(paths['ttf'], master.TTF)
                self.assertEqual(paths['woff2'], paths['ttf'].with_suffix('.woff2'))
                self.assertFalse(paths['ttf'].exists())

    def test_full_check_and_skip_rebuild(self):
        with ExitStack() as stack:
            checks = Mock()
            stack.enter_context(redirect_stdout(io.StringIO()))
            for name in ('sources', 'derivatives', 'font_scope', 'fidelity', 'determinism'):
                stack.enter_context(patch.object(master, 'verify_' + name, getattr(checks, name)))
            stack.enter_context(patch.object(metrics, 'verify_metrics', checks.metrics))
            full = [call.sources(), call.derivatives(), call.font_scope(), call.fidelity(), call.metrics()]
            self.assertEqual(master.main([]), 0)
            self.assertEqual(checks.mock_calls, full + [call.determinism()])
            checks.reset_mock()
            self.assertEqual(master.main(['--skip-rebuild']), 0)
            self.assertEqual(checks.mock_calls, full)

    def test_case_rejects_source_drift_and_wrong_release(self):
        strokes = master.VERSION_1_025_KANA_STROKES
        with patch.dict(strokes, {'ヲ': strokes['ヲ'][:2]}):
            with self.assertRaisesRegex(AssertionError, 'ヲ recipe changed'):
                master.verify_sources('お', historical_case=True)
        with patch.object(master.subprocess, 'check_output', return_value=b'wrong baseline'):
            with self.assertRaisesRegex(AssertionError, 'Unexpected 1.036'), redirect_stdout(io.StringIO()):
                master.main(['--case', 'o'])


if __name__ == '__main__':
    unittest.main()
