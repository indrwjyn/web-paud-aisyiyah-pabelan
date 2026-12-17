import { useEffect, useState } from 'react'
import { Building2, GraduationCap, MapPin, Target, Users } from 'lucide-react'
import { api } from '../lib/api'

export default function ProfilPage() {
  const [profil, setProfil] = useState(null)
  const [pengurus, setPengurus] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    async function loadProfil() {
      try {
        const [profilData, pengurusData] = await Promise.all([
          api.getProfil(),
          api.getPengurus(),
        ])

        if (!active) return
        setProfil(profilData)
        setPengurus(Array.isArray(pengurusData) ? pengurusData : [])
      } catch (err) {
        if (!active) return
        setError(err.message || 'Gagal memuat data profil dari server.')
      } finally {
        if (active) setLoading(false)
      }
    }

    loadProfil()
    return () => {
      active = false
    }
  }, [])

  if (loading) {
    return (
      <section className="mx-auto max-w-6xl px-4 py-20 text-center sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500">Memuat halaman profil...</p>
      </section>
    )
  }

  return (
    <div className="bg-stone-50 pb-16">
      {/* Header Halaman */}
      <section className="bg-brand-900 text-white">
        <div className="mx-auto max-w-6xl px-4 py-14 sm:px-6 lg:px-8">
          <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold text-emerald-100">
            Tentang Kami
          </span>
          <h1 className="mt-3 text-3xl font-bold tracking-tight sm:text-4xl">
            Profil &amp; Pengurus
          </h1>
          <p className="mt-2 max-w-2xl text-sm text-emerald-100/90 sm:text-base">
            {profil?.nama || "PAUD 'Aisyiyah Pabelan"} —{' '}
            {profil?.organisasi_induk || "'Aisyiyah Ranting Pabelan"}
          </p>
        </div>
      </section>

      <div className="mx-auto max-w-6xl px-4 pt-10 sm:px-6 lg:px-8">
        {error && (
          <div className="mb-8 rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800">
            Sebagian data belum dapat dimuat: {error}. Pastikan backend Django sedang berjalan.
          </div>
        )}

        {/* Profil Utama & Visi Misi */}
        {profil && (
          <div className="grid gap-6 lg:grid-cols-3">
            <div className="rounded-xl border border-stone-200 bg-white p-6 shadow-sm lg:col-span-2">
              <div className="flex items-center gap-2 text-brand-700">
                <Building2 className="h-5 w-5" />
                <h2 className="text-lg font-bold text-slate-900">
                  Tentang Sekolah
                </h2>
              </div>
              <p className="mt-3 text-sm leading-relaxed text-slate-600">
                {profil.deskripsi || profil.sejarah || profil.tagline}
              </p>

              {(profil.visi || profil.misi) && (
                <div className="mt-6 grid gap-4 border-t border-stone-100 pt-5 sm:grid-cols-2">
                  {profil.visi && (
                    <div>
                      <div className="flex items-center gap-1.5 text-sm font-bold text-slate-900">
                        <Target className="h-4 w-4 text-brand-700" />
                        Visi
                      </div>
                      <p className="mt-2 text-sm leading-relaxed text-slate-600">
                        {profil.visi}
                      </p>
                    </div>
                  )}
                  {profil.misi && (
                    <div>
                      <h3 className="text-sm font-bold text-slate-900">Misi</h3>
                      <p className="mt-2 whitespace-pre-line text-sm leading-relaxed text-slate-600">
                        {profil.misi}
                      </p>
                    </div>
                  )}
                </div>
              )}
            </div>

            {/* Kartu Ringkasan Info */}
            <div className="space-y-4">
              <div className="rounded-xl border border-stone-200 bg-white p-6 shadow-sm">
                <div className="flex items-start gap-3">
                  <MapPin className="mt-0.5 h-5 w-5 shrink-0 text-brand-700" />
                  <div>
                    <h3 className="text-sm font-bold text-slate-900">Alamat</h3>
                    <p className="mt-1 text-sm text-slate-600">
                      {profil.alamat || 'Pabelan, Kartasura, Sukoharjo'}
                    </p>
                  </div>
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="rounded-xl border border-stone-200 bg-white p-4 text-center shadow-sm">
                  <Users className="mx-auto h-5 w-5 text-brand-700" />
                  <p className="mt-2 text-xl font-bold text-slate-900">
                    {profil.jumlah_peserta_didik}
                  </p>
                  <p className="text-xs text-slate-500">Peserta Didik</p>
                </div>
                <div className="rounded-xl border border-stone-200 bg-white p-4 text-center shadow-sm">
                  <GraduationCap className="mx-auto h-5 w-5 text-brand-700" />
                  <p className="mt-2 text-xl font-bold text-slate-900">
                    {profil.jumlah_guru}
                  </p>
                  <p className="text-xs text-slate-500">Tenaga Pendidik</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Daftar Pengurus & Guru */}
        <section className="mt-12">
          <h2 className="text-2xl font-bold text-slate-900">
            Pengurus &amp; Tenaga Pendidik
          </h2>
          <p className="mt-1 text-sm text-slate-600">
            Tim pengelola dan pendidik di PAUD &apos;Aisyiyah Pabelan.
          </p>

          {pengurus.length === 0 ? (
            <p className="mt-6 rounded-xl border border-stone-200 bg-white p-6 text-sm text-slate-500">
              Data pengurus belum tersedia.
            </p>
          ) : (
            <div className="mt-6 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
              {pengurus.map((item) => (
                <div
                  key={item.id || item.nama}
                  className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm"
                >
                  {item.foto ? (
                    <img
                      src={item.foto}
                      alt={item.nama}
                      className="h-14 w-14 shrink-0 rounded-full object-cover border border-stone-200"
                    />
                  ) : (
                    <div className="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-brand-50 text-base font-bold text-brand-700">
                      {(item.nama || 'P').charAt(0).toUpperCase()}
                    </div>
                  )}
                  <div className="min-w-0">
                    <h3 className="truncate text-base font-bold text-slate-900">
                      {item.nama}
                    </h3>
                    <p className="text-sm font-medium text-brand-700">
                      {item.jabatan}
                    </p>
                    {item.kelompok && (
                      <p className="mt-0.5 text-xs text-slate-500 capitalize">
                        {item.kelompok}
                      </p>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>
      </div>
    </div>
  )
}