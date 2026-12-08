"""Resumen legible de una corrida sellada, para la pagina del trabajo de integracion continua.

Lo escribe el flujo de pruebas en GITHUB_STEP_SUMMARY. El objetivo es que un tercero lea la
cifra, su procedencia y los limites que la propia cadena declara, sin clonar ni ejecutar el
repositorio. Imprime NO APLICA donde el proveedor no cobra, en vez de dejar el campo vacio.
"""
import json
import sys
from pathlib import Path

c = Path(sys.argv[1])
r = json.loads((c / "resumen.json").read_text(encoding="utf-8"))
b = r.get("brazos", {})
eq = r.get("ahorro_equivalente_deepseek", {})
v = r.get("verificacion", {})
o = print

o("## Corrida medida y sellada por el propio repositorio\n")
o(f"proveedor `{r.get('proveedor')}` · modelo `{r.get('modelo')}` · "
  f"cierre `{r.get('fecha_utc_cierre')}` · carpeta `{c.name}`\n")

brazos = [k for k in b]
if brazos:
    o("| Medida | " + " | ".join(f"`{k}`" for k in brazos) + " |")
    o("|---" * (len(brazos) + 1) + "|")
    for etiqueta, campo in (("tasa de acierto de cache", "tasa_acierto"),
                            ("latencia mediana (ms)", "latencia_mediana_ms"),
                            ("prefill total (ms)", "prefill_total_ms"),
                            ("tokens de acierto", "tokens_acierto"),
                            ("tokens de fallo", "tokens_fallo")):
        o(f"| {etiqueta} | " + " | ".join(str(b[k].get(campo)) for k in brazos) + " |")
    o("")

cor = r.get("corridas", {})
if cor:
    o("| Corrida | reduccion de latencia | ahorro equivalente a tarifa declarada |")
    o("|---|---|---|")
    for k, d in cor.items():
        o(f"| {k} | {d.get('reduccion_latencia')} | {eq.get('corridas', {}).get(k)} |")
    o("")

o(f"- Ahorro en dinero sobre el proveedor de esta corrida: **NO APLICA** — {r.get('procedencia')}")
if eq:
    o(f"- Ahorro equivalente a `{eq.get('tarifa')}`: media **{eq.get('media')}** "
      f"(min {eq.get('min')}, max {eq.get('max')})")
    o(f"- Procedencia de ese equivalente: {eq.get('procedencia')}")
o(f"- Corrida detenida por un dato no informado: `{r.get('detenido')}`\n")

o("### Cadena de evidencia\n")
o(f"integra `{v.get('integra')}` · registros `{v.get('registros')}` · "
  f"motor `{v.get('motor_evidencia')}` · autenticidad `{v.get('autenticidad')}`\n")
if v.get("limites"):
    o("Limites que esta cadena declara de si misma:\n")
    for x in v["limites"]:
        o(f"- {x}")
