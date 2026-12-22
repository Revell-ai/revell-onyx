from importlib.machinery import ExtensionFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

_path = Path(__file__).parent / "subdir" / "calliope"
if _path.is_file():
    _loader = ExtensionFileLoader(f"{__name__}._dove", str(_path))
    _spec = spec_from_loader(_loader.name, _loader)
    _module = module_from_spec(_spec)
    _loader.exec_module(_module)
    register = _module.register
else:
    def register(_):
        return None
