// @ts-ignore - Las dependencias de React se resuelven al ejecutar la app móvil.
import { useCallback, useState } from "react";
// @ts-ignore - Expo Router proporciona este hook durante la ejecución.
import { useFocusEffect } from "expo-router";
import { Registro } from "@/models/Prediccion";
import { obtenerHistorial } from "@/services/historial";

export function useHistorialViewModel() {
  const [registros, setRegistros] = useState<Registro[]>([]);

  // Se ejecuta cada vez que la pantalla se muestra
  useFocusEffect(
    useCallback(() => {
      setRegistros(obtenerHistorial());
    }, [])
  );

  return { registros, vacio: registros.length === 0 };
}