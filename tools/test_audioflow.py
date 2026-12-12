import tempfile
import unittest
from pathlib import Path
from audioflow_patch import replace_once, set_defaults, brand_config, patch_theme, privacy_policy

class PatchTests(unittest.TestCase):
    def test_anchor_missing_fails(self):
        with self.assertRaises(ValueError):
            replace_once('hello', 'absent', 'new')
    def test_anchor_duplicate_fails(self):
        with self.assertRaises(ValueError):
            replace_once('a a', 'a', 'b')
    def test_exact_replacement(self):
        self.assertEqual(replace_once('abc', 'b', 'x'), 'axc')
    def test_settings_keep_models_and_turn_off_telemetry(self):
        s='analytics: true, crashlytics: true, checkForUpdates: true, donationReminder: true, useSystemTheme: true, themePalette: "cyan", selectedModel: "deepfilternet3",'
        out=set_defaults(s)
        for key in ('analytics','crashlytics','checkForUpdates','donationReminder','useSystemTheme'):
            self.assertIn(f'{key}: false,',out)
        self.assertIn('themePalette: "ocean",',out)
        self.assertIn('selectedModel: "deepfilternet3",',out)
    def test_config_new_application_id(self):
        s='name: IS_DEV ? "DeepDenoiser (Dev)" : "DeepDenoiser", slug: "deepdenoiser", version: "1.5.1", package: IS_DEV ? "com.sayampy.deepdenoiser.dev" : "com.sayampy.deepdenoiser",'
        out=brand_config(s)
        self.assertIn('com.alwaysahmedansari.audioflow.dev',out)
        self.assertIn('com.alwaysahmedansari.audioflow"',out)
        self.assertNotIn('com.sayampy.deepdenoiser',out)
        self.assertIn('version: "0.1.0"',out)
    def test_theme_does_not_replace_other_palette(self):
        s='  ocean: {\n    dark: { primary: "#93CCEA" },\n    light: { primary: "#0B557D" },\n  },\n  emerald: { primary: "#0B557D" }'
        out=patch_theme(s)
        self.assertIn('#1A73E8',out)
        self.assertIn('emerald: { primary: "#0B557D" }',out)
    def test_policy_has_both_repos_and_discloses_network(self):
        s=privacy_policy()
        self.assertIn('https://github.com/alwaysahmedansari/AudioFlow',s)
        self.assertIn('https://github.com/sayampy/deepdenoiser',s)
        self.assertIn('download',s.lower())

if __name__ == '__main__': unittest.main()
