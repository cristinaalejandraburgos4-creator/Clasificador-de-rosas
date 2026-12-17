import { ScrollView, StyleSheet, Text, TextInput, View } from "react-native";
import { CAMPOS } from "@/models/campos";
import { usePrediccionViewModel } from "@/viewmodels/usePrediccionViewModel";
import { useSesionViewModel } from "@/viewmodels/useSesionViewModel";
import Boton from "@/views/components/Boton";
import TarjetaResultado from "@/views/components/TarjetaResultado";
import { colores, espacio, fuente, letra } from "@/views/tema";

export default function FormularioScreen() {
  const vm = usePrediccionViewModel();
  const sesion = useSesionViewModel();
  return (
    <ScrollView contentContainerStyle={styles.contenedor}>
      <Text style={styles.saludo}>Hola, {sesion.usuario?.email}</Text>
      {CAMPOS.map((c) => (
        <View key={c.clave}>
          <Text style={styles.etiqueta}>{c.etiqueta}</Text>
          <TextInput
            style={styles.entrada}
            value={vm.campos[c.clave]}
            onChangeText={(t: string) => vm.actualizar(c.clave, t)}
            keyboardType={c.tipo === "numero" ? "numeric" : "default"}
          />
        </View>
      ))}
      <Boton texto="Predecir" alPresionar={vm.enviar} cargando={vm.cargando} />
      <Boton texto="Limpiar" variante="secundario" alPresionar={vm.limpiar} />
      {vm.error && <Text style={styles.error}>{vm.error}</Text>}
      {vm.resultado && (
        <View style={styles.resultado}>
          <TarjetaResultado prediccion={vm.resultado} />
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
  saludo: { color: colores.textoSuave, fontFamily: fuente.normal,
            fontSize: letra.chica, marginBottom: espacio.s },
            etiqueta: { color: colores.texto, fontFamily: fuente.normal,
             fontSize: letra.chica, marginBottom: espacio.xs },
  entrada: { borderWidth: 1, borderColor: colores.borde,
             borderRadius: espacio.s, color: colores.texto,
             fontFamily: fuente.normal, padding: espacio.s },
  error: { color: colores.error, fontFamily: fuente.normal },
  resultado: { marginTop: espacio.m },
  separador: { height: espacio.l },
});