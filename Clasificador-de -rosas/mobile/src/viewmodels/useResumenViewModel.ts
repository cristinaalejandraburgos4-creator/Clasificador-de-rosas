import { useCallback, useState } from "react";
import { useFocusEffect } from "expo-router";
import { Registro } from "@/models/Prediccion";
import { Resumen } from "@/models/Resumen";
import { obtenerHistorial } from "@/services/historial";

// Convierte la lista de predicciones en los números que muestra la pantalla
function calcular(registros: Registro[]): Resumen {
  const total = registros.length;
  if (total === 0) return { total: 0, confianzaPromedio: 0, porEtiqueta: [] };

  const suma = registros.reduce((s, r) => s + r.confianza, 0);

  const cuentas: Record<string, number> = {};
  for (const r of registros) {
    cuentas[r.etiqueta] = (cuentas[r.etiqueta] ?? 0) + 1;
  }
  const porEtiqueta = Object.entries(cuentas)
    .map(([etiqueta, cantidad]) => ({
      etiqueta, cantidad, porcentaje: cantidad / total,
    }))
    .sort((a, b) => b.cantidad - a.cantidad);

  return { total, confianzaPromedio: suma / total, porEtiqueta };
}

export function useResumenViewModel() {
  const [resumen, setResumen] = useState<Resumen>(calcular([]));

  // Recalcula cada vez que abres la pestaña
  useFocusEffect(
    useCallback(() => {
      setResumen(calcular(obtenerHistorial()));
    }, [])
  );

  return {
    ...resumen,
    vacio: resumen.total === 0,
    promedioTexto: `${Math.round(resumen.confianzaPromedio * 100)} %`,
  };
}
