import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, BookOpen, ExternalLink, GraduationCap, Users } from 'lucide-react'
import { api } from '../lib/api'

export default function HomePage() {
  const [profil, setProfil] = useState(null)
  const [layanan, setLayanan] = useState([])
  const [tautan, setTautan] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    async function loadBeranda() {
      try {
        const [profilData, layananData, tautanData] = await Promise.all([
          api.getProfil(),
          api.getLayanan(),
          api.getTautan(),
        ])

        if (!active) return
        setProfil(profilData)
        setLayanan(Array.isArray(layananData) ? layananData.slice(0, 4) : [])
        setTautan(Array.isArray(tautanData) ? tautanData : [])
      } catch (err) {
        if (!active) return
        setError(err.message || 'Gagal memuat data dari server.')
      } finally {
        if (active) setLoading(false)
      }
    }

    loadBeranda()
    return () => {
      active = false
    }
  }, [])

  if (loading) {
    return (
      <section className="mx-auto max-w-6xl px-4 py-20 text-center sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500">Memuat halaman beranda...</p>
      </section>
    )
  }

  return (
    <div>
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-brand-900 via-brand-800 to-brand-700 text-white">
        <div className="mx-auto max-w-6xl px-4 py-16 sm:px-6 sm:py-24 lg:px-8">
          <div className="max-w-2xl">
            <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold tracking-wide text-emerald-100">
              {profil?.organisasi_induk || "'Aisyiyah Ranting Pabelan"}
            </span>
            <h1 className="mt-4 text-3xl font-bold tracking-tight sm:text-5xl">
              {profil?.nama || "PAUD 'Aisyiyah Pabelan"}
            </h1>
            <p className="mt-4 text-base leading-relaxed text-emerald-50/90 sm:text-lg">
              {profil?.tagline ||
                'Mewujudkan generasi yang cerdas, ceria, mandiri, dan berakhlak mulia sesuai nilai Islam.'}
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link
                to="/layanan"
                className="inline-flex items-center gap-2 rounded-lg bg-accent-500 px-5 py-2.5 text-sm font-semibold text-slate-900 transition-colors hover:bg-accent-600"
              >
                Lihat Layanan &amp; Program
                <ArrowRight className="h-4 w-4" />
              </Link>
              <Link
                to="/kontak"
                className="inline-flex items-center rounded-lg border border-white/30 bg-white/10 px-5 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-white/20"
              >
                Hubungi Kami
              </Link>
            </div>
          </div>
        </div>
      </section>

      {error && (
        <div className="mx-auto max-w-6xl px-4 pt-6 sm:px-6 lg:px-8">
          <p className="rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800">
            Sebagian data belum dapat dimuat: {error}. Pastikan backend Django sedang berjalan.
          </p>
        </div>
      )}

      {/* Statistik Ringkas */}
      {profil && (
        <section className="mx-auto -mt-8 max-w-6xl px-4 sm:px-6 lg:px-8">
          <div className="grid gap-4 sm:grid-cols-3">
            <div className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm">
              <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-brand-50 text-brand-700">
                <Users className="h-6 w-6" />
              </div>
              <div>
                <p className="text-2xl font-bold text-slate-900">
                  {profil.jumlah_peserta_didik}
                </p>
                <p className="text-xs font-medium text-slate-500">Peserta Didik</p>
              </div>
            </div>

            <div className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm">
              <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-brand-50 text-brand-700">
                <GraduationCap className="h-6 w-6" />
              </div>
              <div>
                <p className="text-2xl font-bold text-slate-900">
                  {profil.jumlah_guru}
                </p>
                <p className="text-xs font-medium text-slate-500">Tenaga Pendidik</p>
              </div>
            </div>

            <div className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm">
              <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-brand-50 text-brand-700">
                <BookOpen className="h-6 w-6" />
              </div>
              <div>
                <p className="text-2xl font-bold text-slate-900">
                  {profil.jumlah_rombel}
                </p>
                <p className="text-xs font-medium text-slate-500">Rombongan Belajar</p>
              </div>
            </div>
          </div>
        </section>
      )}

      {/* Layanan & Program Unggulan */}
      <section className="mx-auto max-w-6xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="flex items-end justify-between gap-4">
          <div>
            <h2 className="text-2xl font-bold text-slate-900">
              Layanan &amp; Program
            </h2>
            <p className="mt-1 text-sm text-slate-600">
              Pendidikan anak usia dini yang terarah, menyenangkan, dan Islami.
            </p>
          </div>
          <Link
            to="/layanan"
            className="hidden items-center gap-1 text-sm font-semibold text-brand-700 hover:text-brand-800 sm:inline-flex"
          >
            Semua Layanan
            <ArrowRight className="h-4 w-4" />
          </Link>
        </div>

        {layanan.length === 0 ? (
          <p className="mt-6 rounded-xl border border-stone-200 bg-white p-6 text-sm text-slate-500">
            Data layanan belum tersedia.
          </p>
        ) : (
          <div className="mt-6 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {layanan.map((item) => (
              <div
                key={item.id || item.slug}
                className="flex flex-col rounded-xl border border-stone-200 bg-white p-5 shadow-sm transition-shadow hover:shadow-md"
              >
                <span className="inline-block w-fit rounded-full bg-brand-50 px-2.5 py-0.5 text-xs font-medium capitalize text-brand-700">
                  {item.kategori}
                </span>
                <h3 className="mt-3 text-base font-bold text-slate-900">
                  {item.nama}
                </h3>
                <p className="mt-2 line-clamp-3 flex-1 text-sm text-slate-600">
                  {item.ringkasan || item.deskripsi || 'Informasi lengkap program tersedia di halaman layanan.'}
                </p>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Tautan Terkait */}
      {tautan.length > 0 && (
        <section className="border-t border-stone-200 bg-white py-12">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
            <h2 className="text-lg font-bold text-slate-900">Tautan Terkait</h2>
            <div className="mt-4 flex flex-wrap gap-3">
              {tautan.map((item) => (
                <a
                  key={item.id || item.url}
                  href={item.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2 rounded-lg border border-stone-200 bg-stone-50 px-4 py-2 text-sm font-medium text-slate-700 transition-colors hover:border-brand-600 hover:text-brand-700"
                >
                  {item.nama}
                  <ExternalLink className="h-3.5 w-3.5" />
                </a>
              ))}
            </div>
          </div>
        </section>
      )}
    </div>
  )
}