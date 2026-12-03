// VidroCard: cartão de vidro para Expo.
// iOS 26+: vidro líquido nativo (GlassView).
// iOS antigo, Android e web: desfoque do expo-blur.
// Instalar: npx expo install expo-glass-effect expo-blur
import { BlurView } from 'expo-blur';
import { GlassView, isLiquidGlassAvailable } from 'expo-glass-effect';
import type { ReactNode } from 'react';
import { Platform, StyleSheet, type StyleProp, type ViewStyle } from 'react-native';

type Props = {
  children?: ReactNode;
  style?: StyleProp<ViewStyle>;
  /** Tema do vidro. O padrão acompanha o sistema, mas o fallback fica escuro. */
  tema?: 'light' | 'dark';
  /** Só iOS 26+: reage ao toque. */
  interativo?: boolean;
};

const temVidroNativo = Platform.OS === 'ios' && isLiquidGlassAvailable();

export function VidroCard({ children, style, tema, interativo = false }: Props) {
  if (temVidroNativo) {
    return (
      <GlassView
        glassEffectStyle="regular"
        colorScheme={tema ?? 'auto'}
        isInteractive={interativo}
        style={[styles.base, style]}
      >
        {children}
      </GlassView>
    );
  }

  return (
    <BlurView
      intensity={60}
      tint={tema ?? 'dark'}
      experimentalBlurMethod={Platform.OS === 'android' ? 'dimezisBlurView' : undefined}
      style={[styles.base, styles.fallback, style]}
    >
      {children}
    </BlurView>
  );
}

const styles = StyleSheet.create({
  base: { borderRadius: 24, overflow: 'hidden', padding: 20 },
  fallback: { borderWidth: StyleSheet.hairlineWidth, borderColor: 'rgba(255,255,255,0.25)' },
});
