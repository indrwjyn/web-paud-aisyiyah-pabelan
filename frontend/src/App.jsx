import HomePage from './pages/HomePage'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import Layout from './components/Layout'
import NotFoundPage from './pages/NotFoundPage'
import ProfilPage from './pages/ProfilPage'
import LayananPage from './pages/LayananPage'
import KontakPage from './pages/KontakPage'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<HomePage />} />
          
         <Route path="/profil" element={<ProfilPage />} />

          <Route path="/layanan" element={<LayananPage />} />
          
          <Route path="/kontak" element={<KontakPage />} />

          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}