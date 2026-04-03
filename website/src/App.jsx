import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Home from './pages/Home'
import FlowPage from './pages/FlowPage'
import StructurePage from './pages/StructurePage'
import AttractorsPage from './pages/AttractorsPage'
import ResonancePage from './pages/ResonancePage'
import ConsciousnessPage from './pages/ConsciousnessPage'
import GravityPage from './pages/GravityPage'
import ResponsibilityPage from './pages/ResponsibilityPage'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<Home />} />
          <Route path="/flow" element={<FlowPage />} />
          <Route path="/structure" element={<StructurePage />} />
          <Route path="/attractors" element={<AttractorsPage />} />
          <Route path="/resonance" element={<ResonancePage />} />
          <Route path="/consciousness" element={<ConsciousnessPage />} />
          <Route path="/gravity" element={<GravityPage />} />
          <Route path="/responsibility" element={<ResponsibilityPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}
