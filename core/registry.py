import importlib
import os
from pathlib import Path

class ServiceRegistry:
    def __init__(self):
        self._services = {}

    def register(self, name, service):
        self._services[name] = service

    def get(self, name):
        return self._services.get(name)

    def load_plugins(self):
        plugins_dir = Path(__file__).parent / "plugins"
        for file in plugins_dir.glob("*.py"):
            if file.name == "__init__.py": continue
            module_name = f"core.plugins.{file.stem}"
            module = importlib.import_module(module_name)
            if hasattr(module, "register_plugin"):
                module.register_plugin(self)

# Global registry
registry = ServiceRegistry()
