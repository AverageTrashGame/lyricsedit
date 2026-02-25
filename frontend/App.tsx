import React from "react";
import { SafeAreaView, StyleSheet, Text } from "react-native";

import { UploadScreen } from "./src/screens/UploadScreen";

export default function App() {
  return (
    <SafeAreaView style={styles.container}>
      <Text style={styles.title}>AutoLyricEdit MVP</Text>
      <UploadScreen />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    backgroundColor: "#0B0B0F",
  },
  title: {
    color: "white",
    fontSize: 24,
    fontWeight: "700",
    marginBottom: 16,
  },
});
