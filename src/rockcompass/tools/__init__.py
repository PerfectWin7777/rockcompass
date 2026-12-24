"""Built-in figure tools.

Each tool lives in its own folder with ``schema.py`` (the specification),
``tool.py`` (the translation to LaTeX), ``guide.md`` and ``examples/``.
"""

import importlib
import threading

#: Built-in tool packages, imported on first use of the registry.
BUILTIN_TOOLS = (
    "beam",
    "building_plan",
    "building_section",
    "charged_particle",
    "chart",
    "chemistry",
    "circuit",
    "cross_section",
    "electric_field",
    "foundation_section",
    "geometry2d",
    "geometry3d",
    "grain_size",
    "graph",
    "induction",
    "laplace_force",
    "magnetic_field",
    "mechanical_drawing",
    "mechanics",
    "optics",
    "steel_frame",
    "steel_profile",
    "stereonet",
    "stratigraphic_log",
    "plot",
    "project_schedule",
    "ac_circuit",
    "age_pyramid",
    "climate_chart",
    "pedigree",
    "punnett_square",
    "truth_table",
    "karnaugh_map",
    "logic_diagram",
    "timing_diagram",
    "reinforced_concrete",
    "rose_diagram",
    "school_map",
    "sheet_metal",
    "sign",
    "table",
    "ternary",
    "timeline",
    "variation",
    "transient",
    "oscilloscope",
    "dipole_characteristic",
    "titration",
    "acid_base_diagram",
    "reaction_kinetics",
    "energy_profile",
    "electrochemical_cell",
    "lab_apparatus",
    "stereochemistry",
    "wiring_diagram",
    "distribution_board",
    "electrical_plan",
)

_loaded = _loading = False
_lock = threading.RLock()


def load_builtin() -> None:
    """Import every built-in tool so that it registers itself. Safe when several threads draw their first figure."""
    global _loaded, _loading
    if _loaded:
        return
    with _lock:
        if _loaded or _loading:            # _loading: a tool that looks at the registry while it is imported
            return
        _loading = True
        try:
            for name in BUILTIN_TOOLS:
                importlib.import_module(f"{__name__}.{name}.tool")
            _loaded = True
        finally:
            _loading = False
