import { useState } from "react";
import { CAMPOS } from "@/models/campos";
import { Entrada, Prediccion } from "@/models/Prediccion";
import { predecir } from "@/services/api";
import { guardar } from "@/services/historial";

export function usePrediccionViewModel() {
  const [campos, setCampos] = useState<Record<string, string>>(
    Object.fromEntries(CAMPOS.map((campo) => [campo.clave, ""]))
  );
  const [cargando, setCargando] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [resultado, setResultado] = useState<Prediccion | null>(null);

  const actualizar = (clave: string, valor: string) => {
    setCampos((actual) => ({ ...actual, [clave]: valor }));
  };

  const enviar = async () => {
    setError(null);
    setResultado(null);

    const entrada: Entrada = {};

    for (const campo of CAMPOS) {
      const valor = campos[campo.clave].trim();

      if (!valor) {
        setError(`Completa el campo: ${campo.etiqueta}`);
        return;
      }

      if (campo.tipo === "numero") {
        const numero = Number(valor);
        if (!Number.isFinite(numero)) {
          setError(`${campo.etiqueta} debe ser un numero valido`);
          return;
        }
        entrada[campo.clave] = numero;
      } else {
        entrada[campo.clave] = valor;
      }
    }

    setCargando(true);
    try {
      const prediccion = await predecir(entrada);
      setResultado(prediccion);
      guardar(prediccion);
    } catch {
      setError("No se pudo realizar la prediccion");
    } finally {
      setCargando(false);
    }
  };

  return { campos, actualizar, enviar, cargando, error, resultado };
}