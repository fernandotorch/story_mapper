import { useState } from "react";

const API = import.meta.env.VITE_API_URL;

function App() {
  const [name, setName] = useState("");
  const [result, setResult] = useState(null);

  async function createCharacter() {
    const res = await fetch(`${API}/characters`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name })
    });

    setResult(await res.json());
  }

  async function getCharacter() {
    const res = await fetch(`${API}/characters?character_name=${name}`);
    setResult(await res.json());
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>Story Mapper</h1>

      <input
        value={name}
        onChange={(e) => setName(e.target.value)}
        placeholder="Character name"
      />

      <div>
        <button onClick={createCharacter}>Create</button>
        <button onClick={getCharacter}>Get</button>
      </div>

      <pre>{JSON.stringify(result, null, 2)}</pre>
    </div>
  );
}

export default App;
