# -*- coding: utf-8 -*-
"""Prueba de regresión: acierto TOTAL del caché de prefijos.

Cubre el caso que no estaba cubierto y en el que el servidor local caía: pedir dos veces la misma
entrada. Es el escenario de máximo aprovechamiento del caché, que es precisamente
lo que MODEC-CE mide.

MECANISMO:

  1. La primera petición llama `cache.registrar(ids, kv)`, que guarda `ids`
     COMPLETO como unidad de prefijo (regla R2).
  2. La segunda petición con el mismo texto hace que `cache.buscar(ids)` devuelva
     ese mismo prefijo, así que `acierto == len(ids)`.
  3. `completar` calcula `ids[acierto:]`, que queda VACÍO, y lo pasa a
     `modelo.avanzar([], pasado)`.
  4. Dentro de `avanzar`, `torch.tensor([])` sin `dtype` produce un FloatTensor, y
     la capa de embedding exige Long o Int. Resultado:

       RuntimeError: Expected tensor for argument #1 'indices' to have one of the
       following scalar types: Long, Int; but got torch.FloatTensor instead

La corrección recalcula al menos el último token (`acierto = len(ids) - 1`),
porque los logits se leen de la última posición, y fija `dtype=torch.long`. Con eso la
segunda petición informa `acierto = n-1` y `fallo = 1`.

ESTA PRUEBA NO DEPENDE DE LA CORRECCIÓN: describe el comportamiento correcto. Pasa
en la edición corregida y falla en la que no lo está, que es lo que debe hacer una
prueba de regresión.

Cómo correrla, desde la raíz del repositorio:

    python -m pytest -q tests/test_acierto_total_cache.py

Requiere `torch`. Verificado con torch 2.11.0+cpu.

Sobre la línea de `sys.path` de abajo: **no es un adorno**. Sin ella la prueba solo
funciona si se invoca desde la raíz del repositorio y sin `-I`, porque depende de que el
directorio actual esté en `sys.path`. Dentro de `tests/` y con `python -I` —que implica
`-P` y no pone el directorio del script en la ruta— la importación de `modec_ce` falla
en la recolección. Se sigue la convención que la propia suite ya usa en
`tests/test_modec_ce.py`, línea 13, en vez de inventar otra.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # ver la nota de arriba

torch = pytest.importorskip("torch", reason="la prueba ejercita el modelo local")

from modec_ce.servidor_local import ServicioLocal, ids_de  # noqa: E402

TEXTO = "el mismo prefijo exacto dos veces seguidas"


def _servicio():
    return ServicioLocal()


def test_el_cache_guarda_el_prefijo_completo_tras_la_primera_peticion():
    """Condición previa del fallo: sin esto, el acierto total no se puede dar."""
    svc = _servicio()
    ids = tuple(ids_de(TEXTO))
    svc.completar(TEXTO, max_tokens=2)
    hallado = svc.cache.buscar(ids)
    assert hallado is not None, "el caché no guardó nada tras la primera petición"
    assert len(hallado[0]) == len(ids), (
        "el caché debía guardar el prefijo COMPLETO (regla R2); guardó %d de %d"
        % (len(hallado[0]), len(ids)))


def test_la_primera_peticion_no_acierta_nada():
    svc = _servicio()
    uso = svc.completar(TEXTO, max_tokens=2)["usage"]
    assert uso["prompt_cache_hit_tokens"] == 0
    assert uso["prompt_cache_miss_tokens"] == uso["prompt_tokens"]


def test_acierto_total_no_cae_y_recalcula_el_ultimo_token():
    """EL CASO DEL FALLO. Dos peticiones idénticas seguidas.

    Debe responder sin excepción, y además informar `acierto = n - 1`: con el
    prefijo entero en caché hay que recalcular al menos el último token, porque
    los logits se leen de la última posición.
    """
    svc = _servicio()
    n = len(ids_de(TEXTO))
    svc.completar(TEXTO, max_tokens=2)

    try:
        uso = svc.completar(TEXTO, max_tokens=2)["usage"]
    except RuntimeError as e:
        pytest.fail(
            "el servicio cae en el acierto total del caché, que es el caso que "
            "este proyecto mide. Excepción: %s: %s" % (type(e).__name__, e))

    assert uso["prompt_tokens"] == n
    assert uso["prompt_cache_hit_tokens"] == n - 1, (
        "con el prefijo entero en caché el acierto informado debe ser n-1 = %d, "
        "no %d: hay que recalcular el último token" % (n - 1,
                                                       uso["prompt_cache_hit_tokens"]))
    assert uso["prompt_cache_miss_tokens"] == 1, (
        "debe recalcularse exactamente un token, no %d"
        % uso["prompt_cache_miss_tokens"])


def test_avanzar_con_lista_vacia_no_produce_un_float_tensor():
    """Aísla la causa inmediata, independiente del servicio.

    `torch.tensor([])` sin `dtype` es un FloatTensor y la capa de embedding exige
    Long o Int. Esta prueba falla con el `RuntimeError` de dtype si `avanzar` no
    se protege del caso vacío ni fija el dtype.
    """
    svc = _servicio()
    ids = list(ids_de(TEXTO))
    _logits, kv = svc.modelo.avanzar(ids, None)

    # Con el prefijo completo ya en kv, avanzar() recibiria una lista vacia.
    # El comportamiento correcto es rechazarlo explicitamente (ValueError) o no
    # llegar nunca a este punto; lo que NO es correcto es un RuntimeError de dtype
    # desde dentro de torch.
    try:
        svc.modelo.avanzar([], kv)
    except ValueError:
        pass                      # rechazo explícito: correcto
    except RuntimeError as e:
        pytest.fail(
            "avanzar([]) falla dentro de torch en vez de rechazarlo "
            "explícitamente: %s" % e)


def test_tercera_peticion_identica_sigue_estable():
    """El caso no es un tropiezo de la segunda vez: debe sostenerse."""
    svc = _servicio()
    n = len(ids_de(TEXTO))
    for i in range(3):
        try:
            uso = svc.completar(TEXTO, max_tokens=2)["usage"]
        except RuntimeError as e:
            pytest.fail("cae en la petición %d de 3: %s" % (i + 1, e))
        esperado = 0 if i == 0 else n - 1
        assert uso["prompt_cache_hit_tokens"] == esperado, (
            "petición %d: acierto %d, esperado %d"
            % (i + 1, uso["prompt_cache_hit_tokens"], esperado))
