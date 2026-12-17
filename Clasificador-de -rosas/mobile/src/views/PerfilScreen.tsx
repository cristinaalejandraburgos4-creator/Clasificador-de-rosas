import { StyleSheet, Text, View } from "react-native";
import Boton from "./components/Boton";
import { colores, espacio, fuente, letra, radio } from "./tema";

const { usePerfilViewModel } = require("../viewmodels/usePerfilViewModel") as {
  usePerfilViewModel: () => {
    inicial: string;
    correo: string;
    total: number;
    cerrarSesion: () => void;
  };
};

const Tarjeta = require("./components/Tarjeta").default as React.ComponentType<
  React.PropsWithChildren<object>
>;

export default function PerfilScreen() {
  const vm = usePerfilViewModel();
  return (
    <View style={styles.pantalla}>
      {/* Círculo con la primera letra del correo */}
      <View style={styles.avatar}>
        <Text style={styles.inicial}>{vm.inicial}</Text>
      </View>
      <Text style={styles.correo}>{vm.correo}</Text>

      <Tarjeta>
        <Text style={styles.dato}>Predicciones en esta sesión</Text>
        <Text style={styles.numero}>{vm.total}</Text>
      </Tarjeta>

      <View style={styles.espacio} />
      <Boton texto="Cerrar sesión" variante="secundario"
        alPresionar={vm.cerrarSesion} />
    </View>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, padding: espacio.xl, gap: espacio.m },
  avatar: { width: 96, height: 96, borderRadius: radio.total,
            backgroundColor: colores.primario, alignSelf: "center",
            alignItems: "center", justifyContent: "center",
            marginTop: espacio.l },
  inicial: { fontSize: 40, fontFamily: fuente.negrita,
             color: colores.sobrePrimario },
  correo: { fontSize: letra.normal, fontFamily: fuente.media,
            color: colores.texto, textAlign: "center",
            marginBottom: espacio.m },
  dato: { fontSize: letra.chica, fontFamily: fuente.normal,
          color: colores.textoSuave },
  numero: { fontSize: letra.grande, fontFamily: fuente.negrita,
            color: colores.primario },
  espacio: { flex: 1 }, // empuja el botón hasta abajo
});