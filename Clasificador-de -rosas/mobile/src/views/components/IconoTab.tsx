import { ColorValue } from "react-native";
import { SymbolView, SymbolViewProps } from "expo-symbols";

// Los nombres de ícono que acepta cada sistema
type Nombres = Exclude<SymbolViewProps["name"], string>;

type Props = {
  ios: NonNullable<Nombres["ios"]>;          // SF Symbols (Apple)
  android: NonNullable<Nombres["android"]>;  // Material Symbols (Google)
  color: ColorValue;
};

export default function IconoTab({ ios, android, color }: Props) {
  return (
    <SymbolView name={{ ios, android, web: android }}
      tintColor={color} size={24} />
  );
}