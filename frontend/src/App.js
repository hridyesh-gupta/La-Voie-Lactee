import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";
import Home from "./pages/Home";

// Placeholders; actual pages will be created right after
const Historique = () => (
  <main className="max-w-3xl mx-auto px-4 py-12">
    <h1 className="text-3xl font-bold">Historique</h1>
    <p className="mt-4 text-slate-700">Contenu en cours de chargement…</p>
  </main>
);
const Association = () => (
  <main className="max-w-3xl mx-auto px-4 py-12">
    <h1 className="text-3xl font-bold">Association</h1>
    <p className="mt-4 text-slate-700">Contenu en cours de chargement…</p>
  </main>
);

function App() {
  return (
    <div className="App min-h-screen flex flex-col">
      <BrowserRouter>
        <Navbar />
        <div className="flex-1">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/historique" element={<Historique />} />
            <Route path="/association" element={<Association />} />
          </Routes>
        </div>
        <Footer />
      </BrowserRouter>
    </div>
  );
}

export default App;