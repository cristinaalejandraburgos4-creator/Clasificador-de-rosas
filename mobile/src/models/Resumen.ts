// Cuántas veces salió cada resultado
export type Conteo = { etiqueta: string; cantidad: number; porcentaje: number };

// Los números de la pestaña Resumen
export type Resumen = {
  total: number;              // predicciones hechas
  confianzaPromedio: number;  // de 0 a 1
  porEtiqueta: Conteo[];      // de la más común a la menos común
};