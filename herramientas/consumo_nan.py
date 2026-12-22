"""
title: Consumo de NaN
author: NaN-Open-WebUI
version: 1.1.0
description: Consulta los creditos que quedan en la cuenta de NaN y el consumo del periodo (creditos, tokens y peticiones por modelo).
"""

import os
from datetime import datetime, timezone

import aiohttp
from pydantic import BaseModel, Field


def _formato(n: int) -> str:
    if n >= 1_000_000_000:
        return f"{n / 1_000_000_000:.2f} B"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f} M"
    if n >= 1_000:
        return f"{n / 1_000:.1f} K"
    return str(n)


def _creditos(n) -> str:
    return "?" if n is None else f"{n:.1f}"


class Tools:
    class Valves(BaseModel):
        NAN_API_KEY: str = Field(
            default="",
            description="API key de NaN. Vacia = la misma que usa la conexion (OPENAI_API_KEY del contenedor).",
        )
        API_BASE_URL: str = Field(
            default="https://api.nan.builders/v1",
            description="URL base de la API de NaN (Helmcode: https://api.helmcode.com/v1).",
        )

    def __init__(self):
        self.valves = self.Valves()

    async def consumo_nan(self) -> str:
        """
        Devuelve los creditos que quedan en la cuenta de NaN y el consumo por modelo (creditos,
        tokens y peticiones) del periodo de facturacion en curso. Usala cuando el usuario
        pregunte cuanto ha gastado o cuanto le queda de NaN, de sus creditos o de sus tokens.
        """
        key = self.valves.NAN_API_KEY or os.environ.get("OPENAI_API_KEY", "")
        if not key:
            return "No hay API key de NaN configurada para esta herramienta."

        hoy = datetime.now(timezone.utc).date()
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=30)) as session:
                # El periodo de facturacion no coincide con el mes natural: primero se
                # pregunta cuando empezo y luego se pide el consumo desde ese dia.
                inicio = hoy.replace(day=1).isoformat()
                datos = await self._usage(session, key, inicio, hoy.isoformat())
                creditos = datos.get("credits") or {}
                periodo = str(creditos.get("period_start") or "")[:10]
                if periodo and periodo != inicio:
                    inicio = periodo
                    datos = await self._usage(session, key, inicio, hoy.isoformat())
        except Exception as e:
            return f"No se pudo consultar el consumo de NaN: {e}"

        lineas = [
            f"Consumo de la cuenta de NaN del {inicio} al {hoy.isoformat()} (UTC).",
            "Es el total de tu cuenta de NaN, incluido el uso fuera de Open WebUI.",
            "",
        ]
        if creditos:
            lineas.append(
                f"Creditos del periodo: quedan {_creditos(creditos.get('remaining'))} de "
                f"{_creditos(creditos.get('allowance'))}. Se renuevan el {str(creditos.get('period_end') or '?')[:10]}."
            )
            if creditos.get("pack_credits"):
                lineas.append(f"Creditos de packs: {_creditos(creditos['pack_credits'])}.")
            lineas.append("")

        totales = datos.get("totals") or {}
        filas = [
            f"| {m.get('model')} | {_creditos(m.get('credits'))} | {_formato(m.get('total_tokens') or 0)} "
            f"| {m.get('api_requests') or 0} |"
            for m in sorted(
                totales.get("by_model") or [],
                key=lambda m: (-(m.get("credits") or 0), -(m.get("total_tokens") or 0)),
            )
        ]
        if not filas:
            return "\n".join([*lineas, "Sin consumo registrado en el periodo."])

        return "\n".join(
            [
                *lineas,
                "| Modelo | Creditos | Tokens | Peticiones |",
                "|---|---|---|---|",
                *filas,
                "",
                f"Total: {_creditos(totales.get('credits'))} creditos y {_formato(totales.get('total_tokens') or 0)} "
                f"tokens en {totales.get('api_requests') or 0} peticiones.",
            ]
        )

    async def _usage(self, session: aiohttp.ClientSession, key: str, inicio: str, fin: str) -> dict:
        url = f"{self.valves.API_BASE_URL.rstrip('/')}/usage"
        params = {"start_date": inicio, "end_date": fin, "limit": "1"}
        async with session.get(url, params=params, headers={"Authorization": f"Bearer {key}"}) as r:
            if r.status != 200:
                raise RuntimeError(f"NaN respondio {r.status}: {(await r.text())[:300]}")
            return await r.json()
