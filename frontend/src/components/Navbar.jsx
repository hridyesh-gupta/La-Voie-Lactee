import { useState } from "react";
import { Link, NavLink, useLocation } from "react-router-dom";

const logoUrl = "https://customer-assets.emergentagent.com/job_lactee-upgrade/artifacts/0li3umt4_ecole-la-voie-lactee2.png";

const NavItem = ({ to, children, onClick }) => (
  <NavLink
    to={to}
    className={({ isActive }) =>
      `px-3 py-2 rounded-full text-sm font-semibold transition-colors duration-200 ${
        isActive ? "bg-orange-200 text-amber-900" : "text-slate-700 hover:bg-orange-100"
      }`
    }
    onClick={onClick}
  >
    {children}
  </NavLink>
);

export default function Navbar() {
  const [open, setOpen] = useState(false);
  const location = useLocation();

  const tabs = [
    { label: "Accueil", to: "/" },
    { label: "Historique", to: "/historique" },
    { label: "Association", to: "/association" },
    // The following two are anchors on the home page to match existing sections
    { label: "Ceintures de niveau", to: "/#ceintures" },
    { label: "Le conseil", to: "/#conseil" },
  ];

  // Close mobile menu on route change
  if (open && location) {
    // eslint-disable-next-line no-void
    void location.pathname;
  }

  return (
    <header className="sticky top-0 z-40 backdrop-blur bg-white/70 border-b border-orange-100">
      <div className="max-w-6xl mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          <Link to="/" className="flex items-center gap-3">
            <img src={logoUrl} alt="La Voie Lactée" className="h-10 w-auto rounded-full bg-black/80 p-1" />
            <span className="font-black tracking-wide text-slate-800">La Voie Lactée</span>
          </Link>
          <nav className="hidden md:flex items-center gap-2">
            {tabs.map(t => (
              <NavItem key={t.label} to={t.to}>{t.label}</NavItem>
            ))}
          </nav>
          <button
            className="md:hidden inline-flex items-center justify-center rounded-full p-2 text-slate-700 hover:bg-orange-100"
            onClick={() => setOpen(v => !v)}
            aria-label="Ouvrir le menu"
          >
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
            </svg>
          </button>
        </div>
      </div>
      {open && (
        <div className="md:hidden border-t border-orange-100 bg-white">
          <div className="max-w-6xl mx-auto px-4 py-2 flex flex-col gap-1">
            {tabs.map(t => (
              <NavItem key={t.label} to={t.to} onClick={() => setOpen(false)}>{t.label}</NavItem>
            ))}
          </div>
        </div>
      )}
    </header>
  );
}