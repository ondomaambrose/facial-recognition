import { useEffect, useRef, useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export default function App() {
  const video = useRef(null);
  const [name, setName] = useState("");
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    let stream;
    let closed = false;
    navigator.mediaDevices
      .getUserMedia({ video: true })
      .then((s) => {
        if (closed) return s.getTracks().forEach((t) => t.stop());
        stream = s;
        video.current.srcObject = s;
      })
      .catch(() => setMessage("Please allow camera access"));
    return () => {
      closed = true;
      stream?.getTracks().forEach((t) => t.stop());
    };
  }, []);

  async function send(path) {
    if (!video.current.videoWidth) return setMessage("Camera is not ready");
    setBusy(true);
    setMessage("Checking...");

    const canvas = document.createElement("canvas");
    canvas.width = video.current.videoWidth;
    canvas.height = video.current.videoHeight;
    canvas.getContext("2d").drawImage(video.current, 0, 0);
    const photo = await new Promise((done) =>
      canvas.toBlob(done, "image/jpeg", 0.9),
    );

    const form = new FormData();
    form.append("image", photo, "face.jpg");
    if (path === "register") form.append("name", name);

    try {
      const response = await fetch(`${API}/${path}`, {
        method: "POST",
        body: form,
      });
      const data = await response.json();
      if (!response.ok) setMessage(data.detail);
      else
        setMessage(
          data.message || `Welcome ${data.name}! You look ${data.emotion}.`,
        );
    } catch {
      setMessage("Could not reach the server");
    }
    setBusy(false);
  }

  const button = "flex-1 rounded-lg py-2 font-semibold disabled:opacity-40";

  return (
    <main className="min-h-screen bg-slate-950 text-white flex items-center justify-center p-4">
      <div className="w-full max-w-md space-y-4 text-center">
        <h1 className="text-3xl font-bold">Face Login Demo</h1>
        <video
          ref={video}
          autoPlay
          muted
          playsInline
          className="w-full rounded-xl -scale-x-100"
        />
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Your name (for sign up)"
          className="w-full rounded-lg border border-slate-700 bg-slate-900 p-2"
        />
        <div className="flex gap-3">
          <button
            onClick={() => send("register")}
            disabled={busy || !name.trim()}
            className={`${button} bg-slate-700`}
          >
            Sign up
          </button>
          <button
            onClick={() => send("login")}
            disabled={busy}
            className={`${button} bg-emerald-600`}
          >
            Log in
          </button>
        </div>
        <p role="status">{message}</p>
        <p className="text-xs text-slate-400">
          Demo only. Signing up saves a numeric description of your face, not
          your photo.
        </p>
      </div>
    </main>
  );
}
