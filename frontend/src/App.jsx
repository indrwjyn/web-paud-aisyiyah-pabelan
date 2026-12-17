import { useEffect, useState } from 'react'
import { api } from './lib/api'

export default function App() {
  const [profil, setProfil] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    api
      .getProfil()
      .then((data) => setProfil(data))
      .catch((err) => setError(err.message))
  }, [])

  return (
    <main className="min-h-screen flex items-center justify-center p-6">
      <div className="max-w-lg w-full rounded-2xl bg-white p-8 shadow-sm border border-stone-200">
        <span className="inline-block rounded-full bg-brand-50 px-3 py-1 text-xs font-semibold text-brand-700">
          Setup Frontend Berhasil
        </span>
        <h1 className="mt-3 text-2xl font-bold text-slate-900">
          {profil ? profil.nama : "PAUD 'Aisyiyah Pabelan"}
        </h1>

        {error ? (
          <p className="mt-3 rounded-lg bg-amber-50 p-3 text-sm text-amber-800">
            Backend belum menyala atau gagal terhubung: {error}
          </p>
        ) : profil ? (
          <div className="mt-4 space-y-2 text-sm text-slate-600">
            <p>{profil.tagline}</p>
            <p className="text-slate-500">{profil.alamat}</p>
            <p className="pt-2 font-medium text-brand-700">
              Koneksi API Django aktif ({profil.jumlah_peserta_didik} siswa, {profil.jumlah_guru} guru)
            </p>
          </div>
        ) : (
          <p className="mt-3 text-sm text-slate-500">Menghubungkan ke API Django...</p>
        )}
      </div>
    </main>
  )
}