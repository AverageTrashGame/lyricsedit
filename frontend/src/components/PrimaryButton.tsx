import React from "react";
import { Pressable, StyleSheet, Text } from "react-native";

type Props = {
  label: string;
  onPress: () => void;
  disabled?: boolean;
};

export function PrimaryButton({ label, onPress, disabled }: Props) {
  return (
    <Pressable style={[styles.button, disabled && styles.disabled]} onPress={onPress} disabled={disabled}>
      <Text style={styles.label}>{label}</Text>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  button: {
    backgroundColor: "#7048E8",
    borderRadius: 10,
    padding: 14,
    marginVertical: 8,
  },
  disabled: {
    opacity: 0.6,
  },
  label: {
    color: "white",
    textAlign: "center",
    fontWeight: "600",
  },
});
