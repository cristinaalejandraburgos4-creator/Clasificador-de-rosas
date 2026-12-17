import { useEffect, useState } from "react";
import type { Usuario } from "@/models/Usuario";
import * as auth from "@/services/auth";

export function useSesionViewModel() {
  const [usuario, setUsuario] = useState<Usuario | null>(null);
  const [cargando, setCargando] = useState(true);

  useEffect(() => {
    let activo = true;

    // 1. Verificar si ya existe una sesión guardada al abrir la app
    async function cargarSesionInicial() {
      try {
        const sesion = await auth.obtenerSesionActual?.();
        if (!activo) return;

        if (sesion?.user) {
          setUsuario({
            id: sesion.user.id,
            email: sesion.user.email ?? "",
          });
        } else {
          setUsuario(null);
        }
      } catch {
        if (activo) setUsuario(null);
      } finally {
        if (activo) setCargando(false);
      }
    }

    cargarSesionInicial();

    return () => {
      activo = false;
    };
  }, []);

  async function cerrarSesion() {
    setCargando(true);
    try {
      await auth.cerrarSesion();
      setUsuario(null);
    } finally {
      setCargando(false);
    }
  }

  return {
    usuario,
    cargando,
    cerrarSesion,
  };
}