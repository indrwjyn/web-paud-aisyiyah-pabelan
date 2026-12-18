import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, BookOpen, Clock, Users } from 'lucide-react'
import { api, resolveMediaUrl } from '../lib/api'

export default function LayananPage() {
  const [layanan, setLayanan] = useState([])
  const [kategoriAktif, setKategoriAktif] = useState('semua')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    async function loadLayanan() {
      try {
        const data = await api.getLayanan()
        if (!active) return
        setLayanan(Array.isArray(data) ? data : [])
      } catch (err) {
        if (!active) return
        setError(err.message || 'Gagal memuat data layanan dari server.')
      } finally {
        if (active) setLoading(false)
      }
    }

    loadLayanan()
    return () => {
      active = false
    }
  }, [])

  const daftarKategori = useMemo(() => {
    const map = new Map()
    layanan.forEach((item) => {
      const key = (item.kategori || '').toLowerCase()
      if (key && !map.has(key)) {
        map.set(key, item.kategori_label || item.kategori)
      }
    })
    return [
      { key: 'semua', label: 'Semua' },
      ...Array.from(map.entries()).map(([key, label]) => ({ key, label })),
    ]
  }, [layanan])

  const layananTersaring = useMemo(() => {
    if (kategoriAktif === 'semua') return layanan
    return layanan.filter(
      (item) => (item.kategori || '').toLowerCase() === kategoriAktif
    )
  }, [layanan, kategoriAktif])

  if (loading) {
    return (
      <section className="mx-auto max-w-6xl bg-stone-50 px-4 py-20 text-center transition-colors dark:bg-slate-950 sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Memuat daftar layanan &amp; program...
        </p>
      </section>
    )
  }

  return (
    <div className="bg-stone-50 pb-16 transition-colors dark:bg-slate-950">
      {/* Header Halaman */}
      <section className="bg-brand-900 text-white transition-colors dark:border-b dark:border-slate-800 dark:bg-slate-900">
        <div className="mx-auto max-w-6xl px-4 py-14 sm:px-6 lg:px-8">
          <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold text-emerald-100 dark:bg-emerald-500/20 dark:text-emerald-300">
            Program Pendidikan
          </span>
          <h1 className="mt-3 text-3xl font-bold tracking-tight sm:text-4xl">
            Layanan &amp; Program
          </h1>
          <p className="mt-2 max-w-2xl text-sm text-emerald-100/90 dark:text-slate-300 sm:text-base">
            Berbagai jenjang dan pilihan kelas yang dirancang untuk tumbuh kembang anak secara optimal dan Islami.
          </p>
        </div>
      </section>

      <div className="mx-auto max-w-6xl px-4 pt-10 sm:px-6 lg:px-8">
        {error && (
          <div className="mb-8 rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800 dark:border-amber-800 dark:bg-amber-950/50 dark:text-amber-200">
            Data layanan belum dapat dimuat: {error}. Pastikan backend Django sedang berjalan.
          </div>
        )}

        {/* Filter Kategori */}
        {daftarKategori.length > 1 && (
          <div className="mb-8 flex flex-wrap gap-2">
            {daftarKategori.map((kat) => {
              const aktif = kategoriAktif === kat.key
              return (
                <button
                  key={kat.key}
                  type="button"
                  onClick={() => setKategoriAktif(kat.key)}
                  className={`rounded-full px-4 py-1.5 text-sm font-medium transition-colors ${
                    aktif
                      ? 'bg-brand-700 text-white shadow-sm dark:bg-emerald-600'
                      : 'border border-stone-200 bg-white text-slate-600 hover:border-brand-600 hover:text-brand-700 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300 dark:hover:border-emerald-500 dark:hover:text-emerald-300'
                  }`}
                >
                  {kat.label}
                </button>
              )
            })}
          </div>
        )}

        {/* Daftar Kartu Layanan */}
        {layananTersaring.length === 0 ? (
          <div className="rounded-xl border border-stone-200 bg-white p-10 text-center text-sm text-slate-500 transition-colors dark:border-slate-800 dark:bg-slate-900 dark:text-slate-400">
            Belum ada layanan pada kategori ini.
          </div>
        ) : (
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {layananTersaring.map((item) => {
              const imageUrl = resolveMediaUrl(item.foto)
              const detailPath = `/layanan/${encodeURIComponent(item.slug)}`
              const kategoriLabel = item.kategori_label || item.kategori || 'Program'

              return (
                <article
                  key={item.id || item.slug}
                  className="flex flex-col overflow-hidden rounded-xl border border-stone-200 bg-white shadow-sm transition-all hover:shadow-md dark:border-slate-800 dark:bg-slate-900"
                >
                  {imageUrl && (
                    <Link
                      to={detailPath}
                      className="block h-44 w-full overflow-hidden bg-brand-50 dark:bg-slate-800"
                    >
                      <img
                        src={imageUrl}
                        alt={item.nama}
                        className="h-full w-full object-cover transition-transform duration-300 hover:scale-105"
                      />
                    </Link>
                  )}

                  <div className="flex flex-1 flex-col p-6">
                    <div className="flex items-center justify-between gap-2">
                      <span className="inline-block rounded-full bg-brand-50 px-2.5 py-0.5 text-xs font-semibold text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                        {kategoriLabel}
                      </span>
                      <BookOpen className="h-4 w-4 text-brand-600 dark:text-emerald-400" />
                    </div>

                    <h2 className="mt-4 text-lg font-bold text-slate-900 dark:text-white">
                      <Link
                        to={detailPath}
                        className="hover:text-brand-700 dark:hover:text-emerald-400"
                      >
                        {item.nama}
                      </Link>
                    </h2>

                    <p className="mt-2 line-clamp-3 flex-1 text-sm leading-relaxed text-slate-600 dark:text-slate-300">
                      {item.ringkasan ||
                        item.deskripsi ||
                        'Informasi lengkap dapat ditanyakan melalui halaman kontak.'}
                    </p>

                    {(item.jadwal || item.rentang_usia) && (
                      <div className="mt-4 space-y-1.5 border-t border-stone-100 pt-4 text-xs text-slate-500 dark:border-slate-800 dark:text-slate-400">
                        {item.jadwal && (
                          <div className="flex items-center gap-2">
                            <Clock className="h-3.5 w-3.5 text-brand-600 dark:text-emerald-400" />
                            <span>{item.jadwal}</span>
                          </div>
                        )}
                        {item.rentang_usia && (
                          <div className="flex items-center gap-2">
                            <Users className="h-3.5 w-3.5 text-brand-600 dark:text-emerald-400" />
                            <span>Usia: {item.rentang_usia}</span>
                          </div>
                        )}
                      </div>
                    )}

                    <Link
                      to={detailPath}
                      className="mt-4 inline-flex items-center gap-1.5 border-t border-stone-100 pt-4 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:border-slate-800 dark:text-emerald-400 dark:hover:text-emerald-300"
                    >
                      Lihat Detail
                      <ArrowRight className="h-4 w-4" />
                    </Link>
                  </div>
                </article>
              )
            })}
          </div>
        )}

        {/* Ajakan Kontak / Pendaftaran */}
        <section className="mt-14 rounded-2xl bg-brand-800 px-6 py-10 text-center text-white transition-colors dark:border dark:border-slate-800 dark:bg-slate-900 sm:px-10">
          <h2 className="text-2xl font-bold">Ingin mendaftarkan buah hati Anda?</h2>
          <p className="mx-auto mt-2 max-w-xl text-sm text-emerald-100/90 dark:text-slate-300">
            Hubungi kami untuk informasi biaya, jadwal pendaftaran, atau kunjungan langsung ke sekolah.
          </p>
          <Link
            to="/kontak"
            className="mt-6 inline-flex items-center gap-2 rounded-lg bg-accent-500 px-5 py-2.5 text-sm font-semibold text-slate-900 transition-colors hover:bg-accent-600"
          >
            Hubungi Kami
            <ArrowRight className="h-4 w-4" />
          </Link>
        </section>
      </div>
    </div>
  )
}