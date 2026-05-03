import { useState } from "react";
import axios from "axios";

type Module = "xray" | "blood" | "prescription" | "drugs" | "patient";

function App() {
  const [module, setModule] = useState<Module>("xray");
  const [file, setFile] = useState<File | null>(null);
  const [analysis, setAnalysis] = useState("");
  const [loading, setLoading] = useState(false);
  const [preview, setPreview] = useState("");
  const [drugInput, setDrugInput] = useState("");
  const [drugList, setDrugList] = useState<string[]>([]);
  const [patientName, setPatientName] = useState("");
  const [patientRecord, setPatientRecord] = useState("");
  const [patientQuestion, setPatientQuestion] = useState("");

  const handleFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0];
    if (f) { setFile(f); setPreview(URL.createObjectURL(f)); }
  };

  const addDrug = () => {
    if (drugInput.trim()) { setDrugList([...drugList, drugInput.trim()]); setDrugInput(""); }
  };

  const removeDrug = (i: number) => setDrugList(drugList.filter((_, idx) => idx !== i));

  const addRecord = async () => {
    if (!patientName || !patientRecord) return;
    setLoading(true);
    try {
      await axios.post("http://localhost:8000/patient/add", {
        patient_name: patientName,
        record: patientRecord
      });
      setPatientRecord("");
      setAnalysis("✅ Record added successfully!");
    } catch { setAnalysis("Error adding record."); }
    setLoading(false);
  };

  const analyze = async () => {
    setLoading(true);
    setAnalysis("");
    try {
      if (module === "drugs") {
        const res = await axios.post("http://localhost:8000/drugs/check", { medications: drugList });
        setAnalysis(res.data.analysis);
      } else if (module === "patient") {
        const res = await axios.post("http://localhost:8000/patient/ask", {
          patient_name: patientName,
          question: patientQuestion
        });
        setAnalysis(res.data.answer);
      } else {
        if (!file) return;
        const formData = new FormData();
        formData.append("file", file);
        const endpoints: Record<string, string> = {
          xray: "http://localhost:8000/xray/analyze",
          blood: "http://localhost:8000/blood/analyze",
          prescription: "http://localhost:8000/prescription/analyze",
        };
        const res = await axios.post(endpoints[module], formData);
        setAnalysis(res.data.analysis);
      }
    } catch { setAnalysis("Error connecting to server."); }
    setLoading(false);
  };

  const switchModule = (m: Module) => {
    setModule(m); setFile(null); setPreview("");
    setAnalysis(""); setDrugList([]); setDrugInput("");
  };

  const modules = [
    { id: "xray", label: "🔬 X-Ray" },
    { id: "blood", label: "🩸 Blood" },
    { id: "prescription", label: "💊 Prescription" },
    { id: "drugs", label: "⚠️ Drug Check" },
    { id: "patient", label: "🧠 Patient RAG" },
  ];

  const canAnalyze = module === "drugs" ? drugList.length >= 2 : module === "patient" ? !!patientName && !!patientQuestion : !!file;

  return (
    <div style={{ minHeight: "100vh", background: "#0a0f1e", color: "white", fontFamily: "sans-serif", padding: "20px" }}>
      <div style={{ maxWidth: "800px", margin: "0 auto" }}>

        <div style={{ textAlign: "center", marginBottom: "30px" }}>
          <h1 style={{ fontSize: "2.5rem", color: "#00d4ff" }}>🏥 MediNexus AI</h1>
          <p style={{ color: "#888" }}>AI-Powered Medical Analysis Platform</p>
        </div>

        <div style={{ display: "flex", gap: "8px", marginBottom: "25px", flexWrap: "wrap" }}>
          {modules.map((m) => (
            <button key={m.id} onClick={() => switchModule(m.id as Module)}
              style={{ flex: 1, padding: "10px", background: module === m.id ? "#00d4ff" : "#1a2035", color: module === m.id ? "#000" : "#fff", border: "none", borderRadius: "8px", fontWeight: "bold", cursor: "pointer", fontSize: "0.85rem" }}>
              {m.label}
            </button>
          ))}
        </div>

        {/* Patient RAG */}
        {module === "patient" && (
          <div style={{ background: "#111827", border: "2px dashed #00d4ff", borderRadius: "12px", padding: "25px", marginBottom: "20px" }}>
            <input type="text" value={patientName} onChange={(e) => setPatientName(e.target.value)}
              placeholder="Patient name..."
              style={{ width: "100%", padding: "10px", marginBottom: "10px", borderRadius: "6px", border: "1px solid #00d4ff", background: "#0a0f1e", color: "white", boxSizing: "border-box" }} />
            <textarea value={patientRecord} onChange={(e) => setPatientRecord(e.target.value)}
              placeholder="Add medical record (diagnosis, medications, history)..."
              rows={3}
              style={{ width: "100%", padding: "10px", marginBottom: "10px", borderRadius: "6px", border: "1px solid #555", background: "#0a0f1e", color: "white", boxSizing: "border-box" }} />
            <button onClick={addRecord} disabled={loading}
              style={{ width: "100%", padding: "10px", background: "#1a6b3c", color: "white", border: "none", borderRadius: "6px", fontWeight: "bold", cursor: "pointer", marginBottom: "15px" }}>
              ➕ Add Record
            </button>
            <input type="text" value={patientQuestion} onChange={(e) => setPatientQuestion(e.target.value)}
              placeholder="Ask a question about patient history..."
              style={{ width: "100%", padding: "10px", borderRadius: "6px", border: "1px solid #00d4ff", background: "#0a0f1e", color: "white", boxSizing: "border-box" }} />
          </div>
        )}

        {/* Drug Checker */}
        {module === "drugs" && (
          <div style={{ background: "#111827", border: "2px dashed #00d4ff", borderRadius: "12px", padding: "25px", marginBottom: "20px" }}>
            <div style={{ display: "flex", gap: "10px", marginBottom: "15px" }}>
              <input type="text" value={drugInput} onChange={(e) => setDrugInput(e.target.value)}
                onKeyPress={(e) => e.key === "Enter" && addDrug()}
                placeholder="Type medicine name..."
                style={{ flex: 1, padding: "10px", borderRadius: "6px", border: "1px solid #00d4ff", background: "#0a0f1e", color: "white" }} />
              <button onClick={addDrug}
                style={{ padding: "10px 20px", background: "#00d4ff", color: "#000", border: "none", borderRadius: "6px", fontWeight: "bold", cursor: "pointer" }}>
                Add
              </button>
            </div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: "8px" }}>
              {drugList.map((drug, i) => (
                <span key={i} style={{ background: "#1a2035", padding: "6px 12px", borderRadius: "20px" }}>
                  {drug} <span onClick={() => removeDrug(i)} style={{ cursor: "pointer", color: "#ff4444", marginLeft: "6px" }}>✕</span>
                </span>
              ))}
            </div>
            {drugList.length < 2 && <p style={{ color: "#888", fontSize: "0.85rem", marginTop: "10px" }}>⚠️ Add at least 2 medications</p>}
          </div>
        )}

        {/* File Upload */}
        {module !== "drugs" && module !== "patient" && (
          <div style={{ background: "#111827", border: "2px dashed #00d4ff", borderRadius: "12px", padding: "30px", textAlign: "center", marginBottom: "20px" }}>
            <p style={{ marginBottom: "15px", color: "#aaa" }}>
              {module === "xray" ? "Upload X-Ray Image" : module === "blood" ? "Upload Blood Report" : "Upload Prescription"}
            </p>
            <input type="file" accept="image/*" onChange={handleFile} style={{ color: "white" }} />
            {preview && <img src={preview} alt="preview" style={{ marginTop: "15px", maxHeight: "200px", borderRadius: "8px" }} />}
          </div>
        )}

        <button onClick={analyze} disabled={!canAnalyze || loading}
          style={{ width: "100%", padding: "15px", background: loading ? "#333" : "#00d4ff", color: loading ? "#aaa" : "#000", border: "none", borderRadius: "8px", fontSize: "1.1rem", fontWeight: "bold", cursor: "pointer", marginBottom: "20px" }}>
          {loading ? "⏳ Analyzing..." : "🔍 Analyze Now"}
        </button>

        {analysis && (
          <div style={{ background: "#111827", border: "1px solid #00d4ff", borderRadius: "12px", padding: "25px" }}>
            <h2 style={{ color: "#00d4ff", marginBottom: "15px" }}>📋 Report</h2>
            <p style={{ lineHeight: "1.8", color: "#ddd", whiteSpace: "pre-wrap" }}>{analysis}</p>
          </div>
        )}

      </div>
    </div>
  );
}

export default App;