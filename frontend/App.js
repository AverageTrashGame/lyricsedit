import { useState } from "react";
import { Button, SafeAreaView, Text, View } from "react-native";
import * as DocumentPicker from "expo-document-picker";

const API_BASE_URL = "http://localhost:8000";

export default function App() {
  const [audio, setAudio] = useState(null);
  const [video, setVideo] = useState(null);
  const [jobId, setJobId] = useState("");
  const [status, setStatus] = useState("idle");

  const pickFile = async (type, setter) => {
    const result = await DocumentPicker.getDocumentAsync({ type });
    if (!result.canceled) {
      setter(result.assets[0]);
    }
  };

  const submit = async () => {
    if (!audio || !video) {
      setStatus("Pick both audio and video files.");
      return;
    }

    const formData = new FormData();
    formData.append("audio_file", {
      uri: audio.uri,
      name: audio.name,
      type: audio.mimeType || "audio/mpeg",
    });
    formData.append("video_file", {
      uri: video.uri,
      name: video.name,
      type: video.mimeType || "video/mp4",
    });
    formData.append("start_seconds", "0");
    formData.append("end_seconds", "30");

    setStatus("uploading");
    const response = await fetch(`${API_BASE_URL}/process`, {
      method: "POST",
      body: formData,
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });

    if (!response.ok) {
      const errorBody = await response.text();
      setStatus(`failed: ${errorBody}`);
      return;
    }

    const payload = await response.json();
    setJobId(payload.job_id);
    setStatus("queued");
  };

  const refreshJob = async () => {
    if (!jobId) return;
    const response = await fetch(`${API_BASE_URL}/jobs/${jobId}`);
    const payload = await response.json();
    setStatus(payload.status);
  };

  return (
    <SafeAreaView style={{ flex: 1, justifyContent: "center", padding: 16, gap: 12 }}>
      <Text style={{ fontSize: 28, fontWeight: "700" }}>AutoLyricEditApp</Text>
      <Text>Pick 15-60 second audio (mp3/ogg) and an mp4 video.</Text>

      <Button title={audio ? `Audio: ${audio.name}` : "Pick Audio"} onPress={() => pickFile("audio/*", setAudio)} />
      <Button title={video ? `Video: ${video.name}` : "Pick Video"} onPress={() => pickFile("video/mp4", setVideo)} />
      <Button title="Render Lyric Video" onPress={submit} />
      <Button title="Refresh Job Status" onPress={refreshJob} />

      <View style={{ marginTop: 20 }}>
        <Text>Job ID: {jobId || "N/A"}</Text>
        <Text>Status: {status}</Text>
      </View>
    </SafeAreaView>
  );
}
