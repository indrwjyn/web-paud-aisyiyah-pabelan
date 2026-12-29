import HomePage from './pages/HomePage'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import Layout from './components/Layout'
import NotFoundPage from './pages/NotFoundPage'
import ProfilPage from './pages/ProfilPage'
import LayananPage from './pages/LayananPage'
import LayananDetailPage from './pages/LayananDetailPage'
import BeritaPage from './pages/BeritaPage'
import BeritaDetailPage from './pages/BeritaDetailPage'
import KontakPage from './pages/KontakPage'
import MasukPage from './pages/MasukPage'
import KelolaPage from './pages/KelolaPage'
import { Navigate, useLocation } from 'react-router-dom'
import { getAuth } from './lib/auth'

function ProtectedRoute({ children }) {
  const location = useLocation()
  return getAuth()?.access ? children : <Navigate to="/masuk" replace state={{ from: location.pathname }} />
}


export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<HomePage />} />
          <Route path="/profil" element={<ProfilPage />} />
          <Route path="/layanan" element={<LayananPage />} />
          <Route path="/layanan/:slug" element={<LayananDetailPage />} />
          <Route path="/berita" element={<BeritaPage />} />
          <Route path="/berita/:slug" element={<BeritaDetailPage />} />
          <Route path="/kontak" element={<KontakPage />} />
          <Route path="/masuk" element={<MasukPage />} />
          <Route path="/kelola" element={<ProtectedRoute><KelolaPage /></ProtectedRoute>} />
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}