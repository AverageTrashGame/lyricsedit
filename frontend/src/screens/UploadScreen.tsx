import * as DocumentPicker from "expo-document-picker";
import React, { useMemo, useState } from "react";
import { Alert, StyleSheet, Text, TextInput, View } from "react-native";

import { getJobStatus, startProcessing, uploadFile } from "../api/client";
import { PrimaryButton } from "../components/PrimaryButton";

type SelectedFile = { uri: string; name: string } | null;

export function UploadScreen() {
  const [audio, setAudio] = useState<SelectedFile>(null);
  const [video, setVideo] = useState<SelectedFile>(null);
  const [start, setStart] = useState("0");
  const [end, setEnd] = useState("30");
  const [jobStatus, setJobStatus] = useState<string>("idle");

  const canProcess = useMemo(() => Boolean(audio && video), [audio, video]);

  async function pickAudio() {
    const result = await DocumentPicker.getDocumentAsync({ type: ["audio/mpeg", "audio/ogg"] });
    if (!result.canceled) setAudio({ uri: result.assets[0].uri, name: result.assets[0].name });
  }

  async function pickVideo() {
    const result = await DocumentPicker.getDocumentAsync({ type: ["video/mp4"] });
    if (!result.canceled) setVideo({ uri: result.assets[0].uri, name: result.assets[0].name });
  }

  async function runPipeline() {
    if (!audio || !video) return;

    try {
      setJobStatus("uploading");
      await uploadFile("audio", audio.uri, audio.name);
      await uploadFile("video", video.uri, video.name);

      const processRes = await startProcessing({
        audio_filename: audio.name,
        video_filename: video.name,
        start_seconds: Number(start),
        end_seconds: Number(end),
      });

      setJobStatus("queued");
      const timer = setInterval(async () => {
        const status = await getJobStatus(processRes.job_id);
        setJobStatus(status.status);
        if (status.status === "completed") {
          clearInterval(timer);
          Alert.alert("Done", `Video exported: ${status.download_url}`);
        }
      }, 2000);
    } catch (error) {
      setJobStatus("error");
      Alert.alert("Error", String(error));
    }
  }

  return (
    <View>
      <PrimaryButton label="Pick Audio (mp3/ogg)" onPress={pickAudio} />
      <Text style={styles.meta}>{audio?.name ?? "No audio selected"}</Text>

      <PrimaryButton label="Pick Video (mp4)" onPress={pickVideo} />
      <Text style={styles.meta}>{video?.name ?? "No video selected"}</Text>

      <Text style={styles.label}>Trim Start (s)</Text>
      <TextInput value={start} onChangeText={setStart} style={styles.input} keyboardType="numeric" />
      <Text style={styles.label}>Trim End (s)</Text>
      <TextInput value={end} onChangeText={setEnd} style={styles.input} keyboardType="numeric" />

      <PrimaryButton label="Generate Lyric Video" onPress={runPipeline} disabled={!canProcess} />
      <Text style={styles.status}>Status: {jobStatus}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  meta: { color: "#BDBDBD", marginBottom: 8 },
  label: { color: "white", marginTop: 10, marginBottom: 4 },
  input: {
    borderWidth: 1,
    borderColor: "#333",
    color: "white",
    borderRadius: 8,
    padding: 10,
  },
  status: { color: "#8CE99A", marginTop: 12, fontWeight: "600" },
});
