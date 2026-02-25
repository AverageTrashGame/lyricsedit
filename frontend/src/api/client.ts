const API_URL = "http://localhost:8000";

export async function uploadFile(kind: "audio" | "video", fileUri: string, fileName: string) {
  const formData = new FormData();
  formData.append("file", {
    uri: fileUri,
    type: kind === "audio" ? "audio/mpeg" : "video/mp4",
    name: fileName,
  } as never);

  const res = await fetch(`${API_URL}/upload/${kind}`, {
    method: "POST",
    body: formData,
  });

  if (!res.ok) {
    throw new Error(`Upload failed (${kind})`);
  }

  return res.json();
}

export async function startProcessing(payload: {
  audio_filename: string;
  video_filename: string;
  start_seconds: number;
  end_seconds: number;
}) {
  const res = await fetch(`${API_URL}/process`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    throw new Error("Unable to create processing job");
  }

  return res.json();
}

export async function getJobStatus(jobId: string) {
  const res = await fetch(`${API_URL}/jobs/${jobId}`);
  if (!res.ok) {
    throw new Error("Unable to load job status");
  }
  return res.json();
}
