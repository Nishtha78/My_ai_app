import React, { useEffect, useRef } from "react";
import { View, Text, Animated } from "react-native";
import Svg, { Circle } from "react-native-svg";
import { useTheme } from "../context/ThemeContext";

interface Props { progress: number; size?: number; strokeWidth?: number; label?: string; }

const AnimatedCircle = Animated.createAnimatedComponent(Circle);

export default function ProgressRing({ progress, size = 80, strokeWidth = 6, label }: Props) {
  const { theme: t } = useTheme();
  const animVal = useRef(new Animated.Value(0)).current;
  const radius  = (size - strokeWidth) / 2;
  const circumference = 2 * Math.PI * radius;

  useEffect(() => {
    Animated.spring(animVal, { toValue: progress, tension: 60, friction: 12, useNativeDriver: false }).start();
  }, [progress]);

  const strokeDashoffset = animVal.interpolate({
    inputRange: [0, 1],
    outputRange: [circumference, 0],
  });

  return (
    <View style={{ alignItems: "center", justifyContent: "center", width: size, height: size }}>
      <Svg width={size} height={size} style={{ position: "absolute" }}>
        <Circle cx={size/2} cy={size/2} r={radius} stroke={t.border} strokeWidth={strokeWidth} fill="none" />
        <AnimatedCircle
          cx={size/2} cy={size/2} r={radius}
          stroke={t.accent} strokeWidth={strokeWidth} fill="none"
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
          strokeLinecap="round"
          transform={`rotate(-90 ${size/2} ${size/2})`}
        />
      </Svg>
      {label && <Text style={{ fontSize: 10, fontWeight: "700", color: t.accent, textAlign: "center" }}>{label}</Text>}
    </View>
  );
}
