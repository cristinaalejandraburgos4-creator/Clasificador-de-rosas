import { useCallback, useState } from "react";
import { useFocusEffect } from "expo-router";
import { obtenerHistorial } from "@/services/historial";
import { useSesionViewModel } from "@/viewmodels/useSesionViewModel";

export function usePerfilViewModel() {
  const sesion = useSesionViewModel();
  const [total, setTotal] = useState(0);

  useFocusEffect(
    useCallback(() => {
      setTotal(obtenerHistorial().length);
    }, [])
  );

  const correo = sesion.usuario?.email ?? "";
  return {
    correo,
    inicial: correo.charAt(0).toUpperCase(), // la letra del círculo
    total,
    cerrarSesion: sesion.cerrarSesion,
  };
}
