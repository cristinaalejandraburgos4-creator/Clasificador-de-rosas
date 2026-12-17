import { ScrollView, StyleSheet, Text, TextInput, View } from "react-native";
import { CAMPOS } from "@/models/campos";
import { usePrediccionViewModel } from "@/viewmodels/usePrediccionViewModel";
import { useSesionViewModel } from "@/viewmodels/useSesionViewModel";
import Boton from "./components/Boton";
import { colores, espacio, fuente, letra } from "./tema";

export default function FormularioScreen() {
  const vm = usePrediccionViewModel();
  const sesion = useSesionViewModel();
  return (
    <ScrollView contentContainerStyle={styles.contenedor}>
      <Text style={styles.saludo}>Hola, {sesion.usuario?.email}</Text>
      {CAMPOS.map((c) => (
        <View key={c.clave} style={styles.campo}>
          <Text style={styles.etiqueta}>{c.etiqueta}</Text>
          <TextInput
            style={styles.entrada}
            keyboardType={c.tipo === "numero" ? "decimal-pad" : "default"}
            value={vm.campos[c.clave]}
            onChangeText={(t) => vm.actualizar(c.clave, t)}
          />
        </View>
      ))}
      <Boton texto="Predecir" alPresionar={vm.enviar} cargando={vm.cargando} />
      <Boton texto="Limpiar" variante="secundario" alPresionar={vm.limpiar} />
      {vm.error && <Text style={styles.error}>{vm.error}</Text>}
      {vm.resultado && (
        <View style={styles.resultado}>
          <Text style={styles.etiqueta}>{JSON.stringify(vm.resultado)}</Text>
        </View>
      )}
      <View style={styles.separador} />
      <Boton texto="Cerrar sesión" variante="secundario"
        alPresionar={sesion.cerrarSesion} />
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  contenedor: { padding: espacio.xl - 4, gap: espacio.s },
  campo: { gap: espacio.xs },
  etiqueta: { color: colores.textoSuave, fontFamily: fuente.normal,
              fontSize: letra.chica },
  entrada: { borderColor: colores.textoSuave, borderRadius: 8, borderWidth: 1,
             color: colores.texto, fontFamily: fuente.normal, padding: espacio.s },
  saludo: { color: colores.textoSuave, fontFamily: fuente.normal,
            fontSize: letra.chica, marginBottom: espacio.s },
  error: { color: colores.error, fontFamily: fuente.normal },
  resultado: { marginTop: espacio.m },
  separador: { height: espacio.l },
});
