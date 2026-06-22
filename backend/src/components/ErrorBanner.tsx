import React, { useEffect, useRef } from "react";
import { Animated, Text, TouchableOpacity, View } from "react-native";
import { useTheme } from "../context/ThemeContext";

interface Props { message: string; onDismiss?: () => void; }

export default function ErrorBanner({ message, onDismiss }: Props) {
  const { theme: t } = useTheme();
  const slideAnim = useRef(new Animated.Value(-80)).current;
  const opacityAnim = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    if (message) {
      Animated.parallel([
        Animated.spring(slideAnim, { toValue: 0, tension: 80, friction: 10, useNativeDriver: true }),
        Animated.timing(opacityAnim, { toValue: 1, duration: 200, useNativeDriver: true }),
      ]).start();
    } else {
      Animated.parallel([
        Animated.timing(slideAnim, { toValue: -80, duration: 250, useNativeDriver: true }),
        Animated.timing(opacityAnim, { toValue: 0, duration: 200, useNativeDriver: true }),
      ]).start();
    }
  }, [message]);

  if (!message) return null;

  return (
    <Animated.View style={{
      transform: [{ translateY: slideAnim }],
      opacity: opacityAnim,
      backgroundColor: "#1a0a0a",
      borderRadius: 14,
      borderLeftWidth: 4,
      borderLeftColor: "#cc3333",
      borderWidth: 1,
      borderColor: "#cc333340",
      padding: 14,
      marginBottom: 12,
      flexDirection: "row",
      alignItems: "center",
      gap: 10,
    }}>
      <Text style={{ fontSize: 18 }}>⚠️</Text>
      <Text style={{ flex: 1, color: "#ff6666", fontSize: 13, fontWeight: "600", lineHeight: 18 }}>{message}</Text>
      {onDismiss && (
        <TouchableOpacity onPress={onDismiss} style={{ padding: 4 }}>
          <Text style={{ color: "#cc3333", fontSize: 16, fontWeight: "700" }}>✕</Text>
        </TouchableOpacity>
      )}
    </Animated.View>
  );
}
