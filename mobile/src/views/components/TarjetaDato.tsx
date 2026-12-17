import { StyleSheet, Text, View } from "react-native";
import { colores, espacio, fuente, letra, radio, sombra } from "@/views/tema";

type Props = { valor: string; etiqueta: string };

// Un número grande con su descripción abajo
export default function TarjetaDato({ valor, etiqueta }: Props) {
  return (
    <View style={styles.caja}>
      <Text style={styles.valor}>{valor}</Text>
      <Text style={styles.etiqueta}>{etiqueta}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  caja: { flex: 1, backgroundColor: colores.primario, borderRadius: radio.m,
          padding: espacio.l, alignItems: "center", boxShadow: sombra.fuerte },
  valor: { fontSize: letra.grande, fontFamily: fuente.negrita,
           color: colores.sobrePrimario },
  etiqueta: { fontSize: letra.chica, fontFamily: fuente.normal,
              color: colores.sobrePrimario, opacity: 0.85 },
});