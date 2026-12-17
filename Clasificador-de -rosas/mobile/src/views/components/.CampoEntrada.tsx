import { useState } from "react";
import { StyleSheet, Text, TextInput, View } from "react-native";
import { colores, espacio, fuente, letra, radio } from "../tema";

type Props = {
  etiqueta: string;
  valor: string;
  tipo: "numero" | "texto" | "correo" | "contrasena";
  alCambiar: (texto: string) => void;
};

export default function CampoEntrada({ etiqueta, valor, tipo, alCambiar }: Props) {
  // Solo para el estilo: ¿el usuario está escribiendo aquí?
  const [enfocado, setEnfocado] = useState(false);
  return (
    <View style={styles.caja}>
      <Text style={styles.etiqueta}>{etiqueta}</Text>
      <TextInput style={[styles.input, enfocado && styles.inputEnfocado]}
        value={valor} onChangeText={alCambiar}
        onFocus={() => setEnfocado(true)} onBlur={() => setEnfocado(false)}
        keyboardType={tipo === "numero" ? "numeric"
          : tipo === "correo" ? "email-address" : "default"}
        autoCapitalize={tipo === "correo" || tipo === "contrasena" ? "none" : "sentences"}
        secureTextEntry={tipo === "contrasena"}
        multiline={tipo === "texto"}
        placeholderTextColor={colores.textoSuave} />
    </View>
  );
}

const styles = StyleSheet.create({
  caja: { marginBottom: espacio.m },
  etiqueta: { fontSize: letra.chica, fontFamily: fuente.media,
              color: colores.textoSuave, marginBottom: espacio.xs },
  input: { borderWidth: 1, borderColor: colores.borde, borderRadius: radio.m,
           padding: espacio.m, fontSize: letra.normal, fontFamily: fuente.normal,
           color: colores.texto, backgroundColor: colores.fondo },
  inputEnfocado: { borderColor: colores.primario, borderWidth: 2 },
});