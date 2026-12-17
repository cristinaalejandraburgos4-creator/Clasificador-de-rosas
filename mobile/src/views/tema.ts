// El estilo de TU app en un solo lugar.
// Cambia estos valores por los colores de tu logo (paso 1).
export const colores = {
  primario: "#14284B",      // encabezado, botones y pestaña activa
  sobrePrimario: "#FFFFFF", // texto encima del primario
  acento: "#B8923A",        // enlaces y detalles
  fondo: "#FFFFFF",         // fondo de las pantallas y de la barra inferior
  superficie: "#F3F5F9",    // tarjetas
  borde: "#D9DCE3",         // contorno de los campos y línea de la barra
  texto: "#1B1F27",         // texto principal
  textoSuave: "#5A6170",    // etiquetas, fechas y pestañas inactivas
  error: "#B0413E",
  exito: "#2E7D4F",
};

// Espacios en una escala fija: todo queda alineado
export const espacio = { xs: 4, s: 8, m: 12, l: 16, xl: 24 };

// Qué tan redondas son las esquinas
export const radio = { s: 8, m: 12, l: 20, total: 999 };

// Tamaños de letra
export const letra = { mini: 12, chica: 14, normal: 16, titulo: 20, grande: 28 };

// Familias de letra: los nombres que cargas en src/app/_layout.tsx
export const fuente = {
  normal: "Poppins_400Regular",
  media: "Poppins_600SemiBold",
  negrita: "Poppins_700Bold",
};

// Sombras: "x y desenfoque color"
export const sombra = {
  suave: "0px 2px 8px rgba(20, 40, 75, 0.10)",
  fuerte: "0px 6px 16px rgba(20, 40, 75, 0.18)",
};