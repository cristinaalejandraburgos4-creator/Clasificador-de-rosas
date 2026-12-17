import { ReactNode } from "react";
import { StyleSheet, View } from "react-native";
import { colores, espacio, radio, sombra } from "@/views/tema";

type Props = { children: ReactNode };

// Una caja con fondo, esquinas redondas y sombra
export default function Tarjeta({ children }: Props) {
  return <View style={styles.tarjeta}>{children}</View>;
}

const styles = StyleSheet.create({
  tarjeta: { backgroundColor: colores.superficie, borderRadius: radio.m,
             padding: espacio.l, gap: espacio.xs, boxShadow: sombra.suave },
});