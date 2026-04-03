import { Outlet, NavLink, useLocation } from 'react-router-dom'
import { useState } from 'react'
import './Layout.css'

const NAV_ITEMS = [
  { path: '/', label: 'The Verb', zh: '动词', exact: true },
  { path: '/flow', label: 'Flow', zh: '流' },
  { path: '/structure', label: 'Structure', zh: '结构' },
  { path: '/attractors', label: 'Attractors', zh: '吸引子' },
  { path: '/resonance', label: 'Resonance', zh: '共振' },
  { path: '/consciousness', label: 'Consciousness', zh: '意识' },
  { path: '/gravity', label: 'Gravity', zh: '引力' },
  { path: '/responsibility', label: 'Responsibility', zh: '责任' },
]

export default function Layout() {
  const [menuOpen, setMenuOpen] = useState(false)

  return (
    <div className="layout">
      <header className="header">
        <NavLink to="/" className="logo">
          <span className="logo-en">The Verb</span>
          <span className="logo-zh">动词</span>
        </NavLink>

        <button
          className={`menu-toggle ${menuOpen ? 'open' : ''}`}
          onClick={() => setMenuOpen(o => !o)}
          aria-label="Toggle navigation"
        >
          <span /><span /><span />
        </button>

        <nav className={`nav ${menuOpen ? 'open' : ''}`}>
          {NAV_ITEMS.map(({ path, label, zh, exact }) => (
            <NavLink
              key={path}
              to={path}
              end={exact}
              className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}
              onClick={() => setMenuOpen(false)}
            >
              <span className="nav-en">{label}</span>
              <span className="nav-zh">{zh}</span>
            </NavLink>
          ))}
        </nav>
      </header>

      <main className="main">
        <Outlet />
      </main>

      <footer className="footer">
        <p>
          <em>
            "The universe we inhabit is written on a living sea of verb — a sea that has both weight and breath."
          </em>
        </p>
        <p className="footer-credit">LFR Resonance Systems Ltd</p>
      </footer>
    </div>
  )
}
