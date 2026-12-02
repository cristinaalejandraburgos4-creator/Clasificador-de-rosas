import { useState } from "react";
import { CAMPOS } from "@/models/campos";
import { Entrada, Prediccion } from "@/models/Prediccion";
import { predecir } from "@/services/api";
import { guardar } from "@/services/historial";

const VACIO: Record<string, string> = Object.fromEntries(
  CAMPOS.map((c) => [c.clave, ""])
);

export function usePrediccionViewModel() {
  const [campos, setCampos] = useState<Record<string, string>>(VACIO);
  const [resultado, setResultado] = useState<Prediccion | null>(null);
  const [cargando, setCargando] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const actualizar = (clave: string, valor: string) => {
    setError(null);
    setCampos((prev) => ({ ...prev, [clave]: valor }));
  };

  const limpiar = () => {
    setCampos(VACIO);
    setResultado(null);
    setError(null);
  };

  async function enviar() {
    const falta = CAMPOS.find((c) => campos[c.clave].trim() === "");
    if (falta) {
      setError(`Falta: ${falta.etiqueta}`);
      return;
    }

    const numeroInvalido = CAMPOS.find(
      (c) => c.tipo === "numero" && Number.isNaN(Number(campos[c.clave]))
    );
    if (numeroInvalido) {
      setError(`Valor numérico no válido en: ${numeroInvalido.etiqueta}`);
      return;
    }

    setCargando(true);
    setError(null);
    try {
      const entrada = Object.fromEntries(
        CAMPOS.map((c) => [
          c.clave,
          c.tipo === "numero" ? Number(campos[c.clave]) : campos[c.clave].trim(),
        ])
      ) as Entrada;

      const r = await predecir(entrada);
      setResultado(r);
      await guardar(r);
    } catch {
      setError("No se pudo obtener la predicción");
    } finally {
      setCargando(false);
    }
  }

  return { campos, resultado, cargando, error, actualizar, enviar, limpiar };
}