from failure_detector import build_failure_report


def build_fix_context():
    report = build_failure_report()

    context = f"""
Eres un coding agent.

Analiza este fallo detectado por Mini-Latitude:

{report}

Objetivo:
- identificar dónde está el bug;
- proponer el cambio mínimo;
- no modificar archivos todavía;
- explicar qué test debería ejecutarse después del fix.
"""

    return context.strip()