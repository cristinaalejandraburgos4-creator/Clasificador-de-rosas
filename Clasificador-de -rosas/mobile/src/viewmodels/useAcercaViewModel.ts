export type AcercaViewModel = {
  nombre: string;
  descripcion: string;
  campos: string[];
  consejos: string[];
  version: string;
};

  export function useAcercaViewModel(): AcercaViewModel {
  return {
    nombre: "Clasificador de rosas",
    descripcion:
      "Aplicación para identificar especies de rosas a partir de sus características.",
    campos: [
      "Longitud y ancho de los sépalos",
      "Longitud y ancho de los pétalos",
    ],
    consejos: [
      "Realiza las mediciones con cuidado.",
      "Usa valores expresados en la misma unidad.",
      "Verifica que los datos sean correctos antes de clasificar.",
    ],
    version: "1.0.0",
  };
}

export default useAcercaViewModel;