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
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}