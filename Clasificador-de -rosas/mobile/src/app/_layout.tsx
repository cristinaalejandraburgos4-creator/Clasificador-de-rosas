import {
  Poppins_400Regular,
  Poppins_600SemiBold,
  Poppins_700Bold,
  useFonts,
} from "@expo-google-fonts/poppins";
import { Stack } from "expo-router";
import { useSesionViewModel } from "../viewmodels/useSesionViewModel";

export default function Layout() {
  const sesion = useSesionViewModel();
  const [fuentesListas] = useFonts({
    Poppins_400Regular,
    Poppins_600SemiBold,
    Poppins_700Bold,
  });

  // Espera a que cargue la sesión y las fuentes antes de renderizar
  if (sesion.cargando || !fuentesListas) {
    return null;
  }

  return <Stack screenOptions={{ headerShown: false }} />;
}