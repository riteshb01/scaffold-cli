import os
import subprocess
import tempfile
import unittest

from scaffold_cli.scaffolder import TEMPLATES, Scaffolder


class TestScaffolder(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_dir = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def test_all_templates_create_files_and_git_commit(self):
        for template_key in TEMPLATES:
            with self.subTest(template=template_key):
                name = f"my-{template_key}"
                scaffolder = Scaffolder(name, template_key, self.tmp_dir)
                scaffolder.run()

                root = os.path.join(self.tmp_dir, name)
                for rel_path in scaffolder.template.get_structure():
                    self.assertTrue(os.path.isfile(os.path.join(root, rel_path)))

                log = subprocess.run(
                    ["git", "log", "--oneline"],
                    cwd=root,
                    check=True,
                    capture_output=True,
                    text=True,
                )
                self.assertIn("initial commit via scaffold-cli", log.stdout)

    def test_unknown_template_raises(self):
        with self.assertRaises(ValueError):
            Scaffolder("my-app", "unknown-template", self.tmp_dir)

    def test_existing_directory_raises_without_overwriting(self):
        existing = os.path.join(self.tmp_dir, "my-app")
        os.makedirs(existing)
        marker = os.path.join(existing, "keep.txt")
        with open(marker, "w") as f:
            f.write("original")

        with self.assertRaises(ValueError):
            Scaffolder("my-app", "flask", self.tmp_dir)

        with open(marker) as f:
            self.assertEqual(f.read(), "original")

    def test_python_cli_hyphenated_name_uses_underscore_package(self):
        scaffolder = Scaffolder("my-tool", "python-cli", self.tmp_dir)
        structure = scaffolder.template.get_structure()

        self.assertIn("my_tool/__init__.py", structure)
        self.assertIn("my_tool/main.py", structure)
        self.assertIn('build-backend = "setuptools.build_meta"', structure["pyproject.toml"])
        self.assertIn('my-tool = "my_tool.main:main"', structure["pyproject.toml"])

    def test_flask_registers_routes_blueprint(self):
        scaffolder = Scaffolder("my-api", "flask", self.tmp_dir)
        init_py = scaffolder.template.get_structure()["app/__init__.py"]

        self.assertIn("from .routes import main", init_py)
        self.assertIn("app.register_blueprint(main)", init_py)


if __name__ == "__main__":
    unittest.main()
