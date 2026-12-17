import { FlatList, StyleSheet, Text, View } from "react-native";
import { useHistorialViewModel } from "@/viewmodels/useHistorialViewModel";
import Boton from "@/views/components/Boton";
import TarjetaResultado from "@/views/components/TarjetaResultado";
import { colores, espacio, fuente, letra } from "@/views/tema";

export default function HistorialScreen() {
  const vm = useHistorialViewModel();

  if (vm.vacio) {
    return <Text style={styles.vacio}>Aún no hay predicciones</Text>;
  }

  return (
    <FlatList
      data={vm.registros}
      keyExtractor={(r) => r.id}
      renderItem={({ item }) => (
        <TarjetaResultado prediccion={item} fecha={item.fecha} />
      )}
      contentContainerStyle={styles.lista}
      ListFooterComponent={
        <View style={styles.pie}>
          <Boton texto="Borrar historial" variante="secundario"
            alPresionar={vm.borrar} />
        </View>
      }
    />
  );
}

const styles = StyleSheet.create({
  lista: { padding: espacio.l, gap: espacio.m },
  vacio: { margin: espacio.xl, fontSize: letra.normal, fontFamily: fuente.normal,
           color: colores.textoSuave, textAlign: "center" },
  pie: { marginTop: espacio.s },
});