import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { ArrowLeft, Calendar, Newspaper } from 'lucide-react'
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

export default function BeritaDetailPage() {
  const { slug } = useParams()
  const requestKey = slug || ''

  const [state, setState] = useState({
    key: '',
    berita: null,
    error: '',
    status: null,
  })

  useEffect(() => {
    if (!requestKey) return
    let active = true

    async function loadDetail() {
      try {
        const data = await api.getBeritaDetail(requestKey)
        if (!active) return
        setState({
          key: requestKey,
          berita: data,
          error: '',
          status: 200,
        })
      } catch (err) {
        if (!active) return
        setState({
          key: requestKey,
          berita: null,
          error: err.message || 'Gagal memuat detail berita.',
          status: err.status || null,
        })
      }
    }

    loadDetail()
    return () => {
      active = false
    }
  }, [requestKey])

  const loading = Boolean(requestKey) && state.key !== requestKey
  const berita = loading ? null : state.berita
  const error = loading ? '' : state.error
  const status = loading ? null : state.status

  if (loading) {
    return (
      <section className="mx-auto max-w-4xl bg-stone-50 px-4 py-20 text-center transition-colors dark:bg-slate-950 sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Memuat detail berita...
        </p>
      </section>
    )
  }

  if (status === 404 || (!error && !berita)) {
    return (
      <section className="mx-auto max-w-2xl px-4 py-20 text-center sm:px-6 lg:px-8">
        <Newspaper className="mx-auto h-10 w-10 text-slate-400 dark:text-slate-500" />
        <h1 className="mt-4 text-2xl font-bold text-slate-900 dark:text-white">
          Berita tidak ditemukan
        </h1>
        <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">
          Berita yang Anda cari mungkin belum diterbitkan, sudah dihapus, atau
          alamat tautannya tidak sesuai.
        </p>
        <Link
          to="/berita"
          className="mt-6 inline-flex items-center gap-2 rounded-lg bg-brand-700 px-5 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-brand-800 dark:bg-emerald-600 dark:hover:bg-emerald-500"
        >
          <ArrowLeft className="h-4 w-4" />
          Kembali ke Daftar Berita
        </Link>
      </section>
    )
  }

  if (error) {
    return (
      <section className="mx-auto max-w-3xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="rounded-lg border border-amber-200 bg-amber-50 px-4 py-4 text-sm text-amber-800 dark:border-amber-800 dark:bg-amber-950/50 dark:text-amber-200">
          Berita belum dapat dimuat: {error}. Pastikan backend Django sedang
          berjalan.
        </div>
        <Link
          to="/berita"
          className="mt-6 inline-flex items-center gap-2 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:text-emerald-400 dark:hover:text-emerald-300"
        >
          <ArrowLeft className="h-4 w-4" />
          Kembali ke Daftar Berita
        </Link>
      </section>
    )
  }

  const imageUrl = resolveMediaUrl(berita.gambar)
  const tanggal = formatTanggal(berita.tanggal_terbit)
  const paragraf = (berita.isi || '')
    .split(/\r?\n\s*\r?\n/)
    .map((item) => item.trim())
    .filter(Boolean)

  return (
    <div className="bg-stone-50 pb-16 transition-colors dark:bg-slate-950">
      <section className="bg-brand-900 text-white transition-colors dark:border-b dark:border-slate-800 dark:bg-slate-900">
        <div className="mx-auto max-w-4xl px-4 py-12 sm:px-6 lg:px-8">
          <Link
            to="/berita"
            className="inline-flex items-center gap-1.5 text-sm font-medium text-emerald-100 hover:text-white dark:text-slate-300 dark:hover:text-emerald-300"
          >
            <ArrowLeft className="h-4 w-4" />
            Kembali ke Berita &amp; Kegiatan
          </Link>

          <div className="mt-5 flex flex-wrap items-center gap-3">
            <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold text-emerald-100 dark:bg-emerald-500/20 dark:text-emerald-300">
              Berita &amp; Kegiatan
            </span>
            {berita.kategori?.nama && (
              <span className="inline-block rounded-full bg-accent-100 px-3 py-1 text-xs font-semibold text-slate-700 dark:bg-amber-500/20 dark:text-amber-200">
                {berita.kategori.nama}
              </span>
            )}
            {tanggal && (
              <span className="inline-flex items-center gap-1.5 text-xs text-emerald-100/90 dark:text-slate-300">
                <Calendar className="h-3.5 w-3.5" />
                <time dateTime={berita.tanggal_terbit}>{tanggal}</time>
              </span>
            )}
          </div>

          <h1 className="mt-3 text-2xl font-bold leading-tight tracking-tight sm:text-4xl">
            {berita.judul}
          </h1>
        </div>
      </section>

      <article className="mx-auto max-w-4xl px-4 pt-8 sm:px-6 lg:px-8">
        <div className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900">
          {imageUrl && (
            <div className="bg-brand-50 dark:bg-slate-800">
              <img
                src={imageUrl}
                alt={berita.judul}
                className="max-h-[28rem] w-full object-cover"
              />
            </div>
          )}

          <div className="p-6 sm:p-10">
            {berita.ringkasan && (
              <p className="border-l-4 border-brand-600 pl-4 text-base font-medium leading-relaxed text-slate-700 dark:border-emerald-500 dark:text-slate-200">
                {berita.ringkasan}
              </p>
            )}

            <div className="mt-6 space-y-4 text-sm leading-relaxed text-slate-600 dark:text-slate-300 sm:text-base">
              {paragraf.length > 0 ? (
                paragraf.map((teks, index) => (
                  <p key={index} className="whitespace-pre-line">
                    {teks}
                  </p>
                ))
              ) : (
                <p>Belum ada isi berita.</p>
              )}
            </div>

            <div className="mt-10 flex flex-wrap items-center justify-between gap-4 border-t border-stone-100 pt-6 dark:border-slate-800">
              <Link
                to="/berita"
                className="inline-flex items-center gap-2 rounded-lg border border-stone-200 bg-white px-4 py-2 text-sm font-medium text-slate-700 transition-colors hover:border-brand-600 hover:text-brand-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:border-emerald-500 dark:hover:text-emerald-300"
              >
                <ArrowLeft className="h-4 w-4" />
                Semua Berita
              </Link>
              <Link
                to="/kontak"
                className="inline-flex items-center rounded-lg bg-accent-500 px-4 py-2 text-sm font-semibold text-slate-900 transition-colors hover:bg-accent-600"
              >
                Hubungi Sekolah
              </Link>
            </div>
          </div>
        </div>
      </article>
    </div>
  )
}