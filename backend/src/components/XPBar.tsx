import React, { useEffect, useRef } from "react";
import { View, Text, Animated } from "react-native";
import { useTheme } from "../context/ThemeContext";

interface Props { current: number; total: number; label?: string; }

export default function XPBar({ current, total, label }: Props) {
  const { theme: t } = useTheme();
  const widthAnim = useRef(new Animated.Value(0)).current;
  const pct = current / total;

  useEffect(() => {
    Animated.spring(widthAnim, { toValue: pct, tension: 60, friction: 12, useNativeDriver: false }).start();
  }, [current]);

  const barWidth = widthAnim.interpolate({ inputRange: [0, 1], outputRange: ["0%", "100%"] });

  return (
    <View style={{ marginBottom: 20 }}>
      <View style={{ flexDirection: "row", justifyContent: "space-between", alignItems: "center", marginBottom: 6 }}>
        <Text style={{ fontSize: 11, fontWeight: "700", color: t.textMuted, letterSpacing: 1.5 }}>
          {label ?? "PROFILE XP"}
        </Text>
        <View style={{ backgroundColor: t.accentSoft, borderRadius: 8, paddingHorizontal: 8, paddingVertical: 2 }}>
          <Text style={{ fontSize: 11, fontWeight: "800", color: t.accent }}>{current}/{total} XP</Text>
        </View>
      </View>
      <View style={{ height: 8, backgroundColor: t.border, borderRadius: 4, overflow: "hidden" }}>
        <Animated.View style={{ height: "100%", backgroundColor: t.accent, borderRadius: 4, width: barWidth }}>
          <View style={{ position: "absolute", right: 0, top: 0, bottom: 0, width: 20, backgroundColor: "rgba(255,255,255,0.3)", borderRadius: 4 }} />
        </Animated.View>
      </View>
    </View>
  );
}
