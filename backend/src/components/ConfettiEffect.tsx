import React, { useEffect, useRef } from "react";
import { Animated, View, Dimensions } from "react-native";

const { width, height } = Dimensions.get("window");
const COLORS = ["#ff6b52","#7a1f3a","#c8b89a","#1e3a6e","#f0ece6","#d4a96a"];
const PIECES = 30;

function Piece({ color, delay }: { color: string; delay: number }) {
  const y    = useRef(new Animated.Value(-20)).current;
  const x    = useRef(new Animated.Value(0)).current;
  const op   = useRef(new Animated.Value(0)).current;
  const rot  = useRef(new Animated.Value(0)).current;
  const startX = Math.random() * width;
  const endX   = startX + (Math.random() - 0.5) * 200;

  useEffect(() => {
    setTimeout(() => {
      Animated.parallel([
        Animated.timing(y,   { toValue: height * 0.6, duration: 1800, useNativeDriver: true }),
        Animated.timing(x,   { toValue: endX - startX, duration: 1800, useNativeDriver: true }),
        Animated.sequence([
          Animated.timing(op, { toValue: 1, duration: 200, useNativeDriver: true }),
          Animated.timing(op, { toValue: 0, duration: 600, delay: 1000, useNativeDriver: true }),
        ]),
        Animated.timing(rot, { toValue: 1, duration: 1800, useNativeDriver: true }),
      ]).start();
    }, delay);
  }, []);

  const rotate = rot.interpolate({ inputRange: [0, 1], outputRange: ["0deg", `${Math.random() > 0.5 ? 720 : -720}deg`] });

  return (
    <Animated.View style={{
      position: "absolute", left: startX, top: 0,
      width: Math.random() * 8 + 6, height: Math.random() * 8 + 6,
      borderRadius: Math.random() > 0.5 ? 99 : 2,
      backgroundColor: color,
      opacity: op,
      transform: [{ translateY: y }, { translateX: x }, { rotate }],
    }} />
  );
}

export default function ConfettiEffect({ show }: { show: boolean }) {
  if (!show) return null;
  return (
    <View style={{ position: "absolute", top: 0, left: 0, right: 0, bottom: 0, pointerEvents: "none" }}>
      {Array.from({ length: PIECES }).map((_, i) => (
        <Piece key={i} color={COLORS[i % COLORS.length]} delay={i * 40} />
      ))}
    </View>
  );
}
