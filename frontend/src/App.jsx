import { BrowserRouter, Route, Routes } from 'react-router-dom'
import Layout from './components/Layout'
import NotFoundPage from './pages/NotFoundPage'

function PlaceholderPage({ title, description }) {
  return (
    <section className="mx-auto max-w-6xl px-4 py-16 sm:px-6 lg:px-8">
      <h1 className="text-3xl font-bold text-slate-900">{title}</h1>
      <p className="mt-2 text-slate-600">{description}</p>
    </section>
  )
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route
            path="/"
            element={
              <PlaceholderPage
                title="Beranda"
                description="Halaman beranda PAUD 'Aisyiyah Pabelan akan dibangun di Sub-Tahap 11."
              />
            }
          />
          <Route
            path="/profil"
            element={
              <PlaceholderPage
                title="Profil & Pengurus"
                description="Halaman profil sekolah dan pengurus akan dibangun di Sub-Tahap 12."
              />
            }
          />
          <Route
            path="/layanan"
            element={
              <PlaceholderPage
                title="Layanan & Program"
                description="Daftar layanan dan kelas akan dibangun di Sub-Tahap 13."
              />
            }
          />
          <Route
            path="/kontak"
            element={
              <PlaceholderPage
                title="Kontak"
                description="Formulir pesan dan informasi kontak akan dibangun di Sub-Tahap 14."
              />
            }
          />
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}