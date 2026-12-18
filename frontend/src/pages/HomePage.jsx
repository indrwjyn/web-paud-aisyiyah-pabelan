import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import {
  ArrowRight,
  BookOpen,
  Calendar,
  ExternalLink,
  GraduationCap,
  Newspaper,
  Users,
} from 'lucide-react'
import { api, resolveMediaUrl } from '../lib/api'

function formatTanggal(value) {
  if (!value) return ''
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return ''
  return new Intl.DateTimeFormat('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  }).format(date)
}

export default function HomePage() {
  const [profil, setProfil] = useState(null)
  const [layanan, setLayanan] = useState([])
  const [berita, setBerita] = useState([])
  const [tautan, setTautan] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    async function loadBeranda() {
      try {
        const [profilRes, layananRes, tautanRes, beritaRes] =
          await Promise.allSettled([
            api.getProfil(),
            api.getLayanan(),
            api.getTautan(),
            api.getBerita({ page: 1 }),
          ])

        if (!active) return

        const errors = []

        if (profilRes.status === 'fulfilled') {
          setProfil(profilRes.value)
        } else {
          errors.push(profilRes.reason?.message || 'Gagal memuat profil.')
        }

        if (layananRes.status === 'fulfilled') {
          const layananData = layananRes.value
          setLayanan(Array.isArray(layananData) ? layananData.slice(0, 4) : [])
        } else {
          errors.push(layananRes.reason?.message || 'Gagal memuat layanan.')
        }

        if (tautanRes.status === 'fulfilled') {
          const tautanData = tautanRes.value
          setTautan(Array.isArray(tautanData) ? tautanData : [])
        } else {
          errors.push(tautanRes.reason?.message || 'Gagal memuat tautan.')
        }

        if (beritaRes.status === 'fulfilled') {
          const beritaData = beritaRes.value
          const items = Array.isArray(beritaData)
            ? beritaData
            : beritaData?.results || []
          setBerita(items.slice(0, 3))
        } else {
          errors.push(beritaRes.reason?.message || 'Gagal memuat berita.')
        }

        if (errors.length > 0) {
          setError(errors[0])
        }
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
      <section className="mx-auto max-w-6xl bg-white px-4 py-20 text-center transition-colors dark:bg-slate-950 sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Memuat halaman beranda...
        </p>
      </section>
    )
  }

  return (
    <div className="bg-white text-slate-900 transition-colors dark:bg-slate-950 dark:text-slate-100">
      {/* Hero Section */}
      {(() => {
        const heroImageUrl = resolveMediaUrl(profil?.foto_hero)
        return (
          <section className="relative overflow-hidden bg-gradient-to-br from-brand-900 via-brand-800 to-brand-700 text-white">
            {heroImageUrl && (
              <>
                <img
                  src={heroImageUrl}
                  alt={profil?.nama || "PAUD 'Aisyiyah Pabelan"}
                  className="absolute inset-0 h-full w-full object-cover"
                />
                <div className="absolute inset-0 bg-gradient-to-r from-brand-900/90 via-brand-800/80 to-brand-900/50" />
              </>
            )}
            <div className="relative z-10 mx-auto max-w-6xl px-4 py-16 sm:px-6 sm:py-24 lg:px-8">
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
        )
      })()}

      {error && (
        <div className="mx-auto max-w-6xl px-4 pt-6 sm:px-6 lg:px-8">
          <p className="rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800 dark:border-amber-800 dark:bg-amber-950/50 dark:text-amber-200">
            Sebagian data belum dapat dimuat: {error}. Pastikan backend Django sedang berjalan.
          </p>
        </div>
      )}

      {/* Statistik Ringkas */}
      {profil && (
        <section className="relative z-20 mx-auto -mt-8 max-w-6xl px-4 sm:px-6 lg:px-8">
          <div className="grid gap-4 sm:grid-cols-3">
            <div className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900">
              <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                <Users className="h-6 w-6" />
              </div>
              <div>
                <p className="text-2xl font-bold text-slate-900 dark:text-white">
                  {profil.jumlah_peserta_didik}
                </p>
                <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  Peserta Didik
                </p>
              </div>
            </div>

            <div className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900">
              <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                <GraduationCap className="h-6 w-6" />
              </div>
              <div>
                <p className="text-2xl font-bold text-slate-900 dark:text-white">
                  {profil.jumlah_guru}
                </p>
                <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  Tenaga Pendidik
                </p>
              </div>
            </div>

            <div className="flex items-center gap-4 rounded-xl border border-stone-200 bg-white p-5 shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900">
              <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                <BookOpen className="h-6 w-6" />
              </div>
              <div>
                <p className="text-2xl font-bold text-slate-900 dark:text-white">
                  {profil.jumlah_rombel}
                </p>
                <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  Rombongan Belajar
                </p>
              </div>
            </div>
          </div>
        </section>
      )}

      {/* Layanan & Program Unggulan */}
      <section className="mx-auto max-w-6xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="flex items-end justify-between gap-4">
          <div>
            <h2 className="text-2xl font-bold text-slate-900 dark:text-white">
              Layanan &amp; Program
            </h2>
            <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
              Pendidikan anak usia dini yang terarah, menyenangkan, dan Islami.
            </p>
          </div>
          <Link
            to="/layanan"
            className="hidden items-center gap-1 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:text-emerald-400 dark:hover:text-emerald-300 sm:inline-flex"
          >
            Semua Layanan
            <ArrowRight className="h-4 w-4" />
          </Link>
        </div>

        {layanan.length === 0 ? (
          <p className="mt-6 rounded-xl border border-stone-200 bg-white p-6 text-sm text-slate-500 dark:border-slate-800 dark:bg-slate-900 dark:text-slate-400">
            Data layanan belum tersedia.
          </p>
        ) : (
          <div className="mt-6 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {layanan.map((item) => (
              <div
                key={item.id || item.slug}
                className="flex flex-col rounded-xl border border-stone-200 bg-white p-5 shadow-sm transition-all hover:shadow-md dark:border-slate-800 dark:bg-slate-900"
              >
                <span className="inline-block w-fit rounded-full bg-brand-50 px-2.5 py-0.5 text-xs font-medium capitalize text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                  {item.kategori}
                </span>
                <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-white">
                  {item.nama}
                </h3>
                <p className="mt-2 line-clamp-3 flex-1 text-sm text-slate-600 dark:text-slate-300">
                  {item.ringkasan ||
                    item.deskripsi ||
                    'Informasi lengkap program tersedia di halaman layanan.'}
                </p>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Berita Terbaru */}
      <section className="border-t border-stone-200 bg-stone-50 py-16 transition-colors dark:border-slate-800 dark:bg-slate-900/60">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
          <div className="flex items-end justify-between gap-4">
            <div>
              <h2 className="text-2xl font-bold text-slate-900 dark:text-white">
                Berita Terbaru
              </h2>
              <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
                Kabar dan kegiatan terkini dari PAUD &apos;Aisyiyah Pabelan.
              </p>
            </div>
            <Link
              to="/berita"
              className="hidden items-center gap-1 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:text-emerald-400 dark:hover:text-emerald-300 sm:inline-flex"
            >
              Semua Berita
              <ArrowRight className="h-4 w-4" />
            </Link>
          </div>

          {berita.length === 0 ? (
            <p className="mt-6 rounded-xl border border-stone-200 bg-white p-6 text-sm text-slate-500 dark:border-slate-800 dark:bg-slate-900 dark:text-slate-400">
              Belum ada berita yang diterbitkan.
            </p>
          ) : (
            <div className="mt-6 grid gap-6 md:grid-cols-3">
              {berita.map((item) => {
                const imageUrl = resolveMediaUrl(item.gambar)
                const tanggal = formatTanggal(item.tanggal_terbit)

                return (
                  <article
                    key={item.id || item.slug}
                    className="flex flex-col overflow-hidden rounded-xl border border-stone-200 bg-white shadow-sm transition-all hover:shadow-md dark:border-slate-800 dark:bg-slate-900"
                  >
                    <Link
                      to={`/berita/${encodeURIComponent(item.slug)}`}
                      className="block h-48 w-full overflow-hidden bg-brand-50 dark:bg-slate-800"
                    >
                      {imageUrl ? (
                        <img
                          src={imageUrl}
                          alt={item.judul}
                          className="h-full w-full object-cover transition-transform duration-300 hover:scale-105"
                        />
                      ) : (
                        <div className="flex h-full w-full flex-col items-center justify-center gap-2 text-brand-600 dark:text-emerald-400">
                          <Newspaper className="h-10 w-10" />
                          <span className="text-xs font-medium text-brand-700 dark:text-emerald-300">
                            PAUD &apos;Aisyiyah Pabelan
                          </span>
                        </div>
                      )}
                    </Link>

                    <div className="flex flex-1 flex-col p-5">
                      {tanggal && (
                        <div className="flex items-center gap-1.5 text-xs text-slate-500 dark:text-slate-400">
                          <Calendar className="h-3.5 w-3.5 text-brand-600 dark:text-emerald-400" />
                          <time dateTime={item.tanggal_terbit}>{tanggal}</time>
                        </div>
                      )}

                      <h3 className="mt-2.5 line-clamp-2 text-lg font-bold leading-snug text-slate-900 dark:text-white">
                        <Link
                          to={`/berita/${encodeURIComponent(item.slug)}`}
                          className="hover:text-brand-700 dark:hover:text-emerald-400"
                        >
                          {item.judul}
                        </Link>
                      </h3>

                      <p className="mt-2 line-clamp-3 flex-1 text-sm leading-relaxed text-slate-600 dark:text-slate-300">
                        {item.ringkasan ||
                          'Baca selengkapnya untuk melihat isi berita.'}
                      </p>

                      <Link
                        to={`/berita/${encodeURIComponent(item.slug)}`}
                        className="mt-4 inline-flex items-center gap-1.5 border-t border-stone-100 pt-4 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:border-slate-800 dark:text-emerald-400 dark:hover:text-emerald-300"
                      >
                        Baca Selengkapnya
                        <ArrowRight className="h-4 w-4" />
                      </Link>
                    </div>
                  </article>
                )
              })}
            </div>
          )}

          <div className="mt-6 sm:hidden">
            <Link
              to="/berita"
              className="inline-flex items-center gap-1.5 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:text-emerald-400 dark:hover:text-emerald-300"
            >
              Semua Berita
              <ArrowRight className="h-4 w-4" />
            </Link>
          </div>
        </div>
      </section>

      {/* Tautan Terkait */}
      {tautan.length > 0 && (
        <section className="border-t border-stone-200 bg-white py-12 transition-colors dark:border-slate-800 dark:bg-slate-950">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
            <h2 className="text-lg font-bold text-slate-900 dark:text-white">
              Tautan Terkait
            </h2>
            <div className="mt-4 flex flex-wrap gap-3">
              {tautan.map((item) => (
                <a
                  key={item.id || item.url}
                  href={item.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2 rounded-lg border border-stone-200 bg-stone-50 px-4 py-2 text-sm font-medium text-slate-700 transition-colors hover:border-brand-600 hover:text-brand-700 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:border-emerald-500 dark:hover:text-emerald-300"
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