import ast
from pathlib import Path
import unittest

from modules.command_parser import CommandParser


class YouTubeCommands(unittest.TestCase):
    def setUp(self):
        self.parser = CommandParser()

    def test_opens_youtube_without_searching_for_the_verb(self):
        for command in ("Abre YouTube", "abrir YouTube", "Inicia YouTube", "YouTube"):
            with self.subTest(command=command):
                self.assertEqual(self.parser.parse(command), ("open_youtube", None))

    def test_keeps_search_text_without_command_words(self):
        for command, query in (
            ("Busca Python en YouTube", "Python"),
            ("Busca en YouTube Python", "Python"),
            ("Reproduce Jazz en YouTube", "Jazz"),
        ):
            with self.subTest(command=command):
                self.assertEqual(self.parser.parse(command), ("search_youtube", query))

    def test_other_local_command_is_unchanged(self):
        self.assertEqual(self.parser.parse("Abre Calculadora"), ("open_app", "calculadora"))


class GUIInitialization(unittest.TestCase):
    def test_voice_state_initializes_before_creating_widgets(self):
        gui_path = Path(__file__).resolve().parents[1] / "jarvis_gui.py"
        module = ast.parse(gui_path.read_text(encoding="utf-8"))
        gui = next(node for node in module.body if isinstance(node, ast.ClassDef) and node.name == "JarvisGUI")
        init = next(node for node in gui.body if isinstance(node, ast.FunctionDef) and node.name == "__init__")
        attributes = [node.attr for stmt in init.body for node in ast.walk(stmt) if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "self"]
        self.assertLess(attributes.index("voice_enabled"), attributes.index("create_widgets"))


if __name__ == "__main__":
    unittest.main()
