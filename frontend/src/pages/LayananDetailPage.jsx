import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { ArrowLeft, ArrowRight, BookOpen, Clock, Tag, Users } from 'lucide-react'
import { api, resolveMediaUrl } from '../lib/api'

function splitParagraphs(text) {
  if (!text) return []
  return text
    .split(/\r?\n+/)
    .map((item) => item.trim())
    .filter(Boolean)
}

export default function LayananDetailPage() {
  const { slug } = useParams()
  const [state, setState] = useState({
    slug: null,
    layanan: null,
    notFound: false,
    error: '',
  })

  useEffect(() => {
    let active = true

    async function loadDetail() {
      try {
        const data = await api.getLayananDetail(slug)
        if (!active) return
        setState({ slug, layanan: data, notFound: false, error: '' })
      } catch (err) {
        if (!active) return
        if (err.status === 404) {
          setState({ slug, layanan: null, notFound: true, error: '' })
        } else {
          setState({
            slug,
            layanan: null,
            notFound: false,
            error: err.message || 'Gagal memuat detail layanan dari server.',
          })
        }
      }
    }

    loadDetail()
    return () => {
      active = false
    }
  }, [slug])

  const loading = state.slug !== slug
  const { layanan, notFound, error } = state

  if (loading) {
    return (
      <section className="mx-auto max-w-6xl bg-stone-50 px-4 py-20 text-center transition-colors dark:bg-slate-950 sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Memuat detail layanan...
        </p>
      </section>
    )
  }

  if (notFound || (!error && !layanan)) {
    return (
      <section className="bg-stone-50 py-16 transition-colors dark:bg-slate-950">
        <div className="mx-auto max-w-xl px-4 sm:px-6 lg:px-8">
          <div className="rounded-2xl border border-stone-200 bg-white p-10 text-center shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900">
            <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
              <BookOpen className="h-6 w-6" />
            </div>
            <h1 className="mt-4 text-2xl font-bold text-slate-900 dark:text-white">
              Layanan tidak ditemukan
            </h1>
            <p className="mt-2 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              Program atau layanan yang Anda cari tidak tersedia atau alamat tautannya sudah berubah.
            </p>
            <Link
              to="/layanan"
              className="mt-6 inline-flex items-center gap-2 rounded-lg bg-brand-700 px-5 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-brand-800 dark:bg-emerald-600 dark:hover:bg-emerald-500"
            >
              <ArrowLeft className="h-4 w-4" />
              Kembali ke Layanan &amp; Program
            </Link>
          </div>
        </div>
      </section>
    )
  }

  if (error) {
    return (
      <section className="bg-stone-50 py-16 transition-colors dark:bg-slate-950">
        <div className="mx-auto max-w-3xl px-4 sm:px-6 lg:px-8">
          <div className="rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800 dark:border-amber-800 dark:bg-amber-950/50 dark:text-amber-200">
            Detail layanan belum dapat dimuat: {error}. Pastikan backend Django sedang berjalan.
          </div>
          <Link
            to="/layanan"
            className="mt-6 inline-flex items-center gap-2 text-sm font-semibold text-brand-700 hover:text-brand-800 dark:text-emerald-400 dark:hover:text-emerald-300"
          >
            <ArrowLeft className="h-4 w-4" />
            Kembali ke Layanan &amp; Program
          </Link>
        </div>
      </section>
    )
  }

  const imageUrl = resolveMediaUrl(layanan.foto)
  const kategoriLabel = layanan.kategori_label || layanan.kategori || 'Program'
  const paragraphs = splitParagraphs(layanan.deskripsi || layanan.ringkasan)

  return (
    <div className="bg-stone-50 pb-16 transition-colors dark:bg-slate-950">
      {/* Header Detail */}
      <section className="bg-brand-900 text-white transition-colors dark:border-b dark:border-slate-800 dark:bg-slate-900">
        <div className="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8">
          <Link
            to="/layanan"
            className="inline-flex items-center gap-1.5 text-sm font-medium text-emerald-100 transition-colors hover:text-white dark:text-slate-300 dark:hover:text-emerald-300"
          >
            <ArrowLeft className="h-4 w-4" />
            Kembali ke Layanan &amp; Program
          </Link>

          <div className="mt-5">
            <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold text-emerald-100 dark:bg-emerald-500/20 dark:text-emerald-300">
              {kategoriLabel}
            </span>
          </div>

          <h1 className="mt-3 max-w-3xl text-3xl font-bold tracking-tight sm:text-4xl">
            {layanan.nama}
          </h1>

          {layanan.ringkasan && (
            <p className="mt-3 max-w-2xl text-sm leading-relaxed text-emerald-100/90 dark:text-slate-300 sm:text-base">
              {layanan.ringkasan}
            </p>
          )}
        </div>
      </section>

      {/* Isi Detail + Sidebar Informasi */}
      <div className="mx-auto max-w-6xl px-4 pt-10 sm:px-6 lg:px-8">
        <div className="grid gap-8 lg:grid-cols-3 lg:items-start">
          <article className="space-y-6 lg:col-span-2">
            {imageUrl && (
              <div className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900">
                <img
                  src={imageUrl}
                  alt={layanan.nama}
                  className="max-h-[440px] w-full object-cover"
                />
              </div>
            )}

            <div className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900 sm:p-8">
              <h2 className="text-xl font-bold text-slate-900 dark:text-white">
                Tentang Program
              </h2>

              {paragraphs.length > 0 ? (
                <div className="mt-4 space-y-4 text-sm leading-relaxed text-slate-700 dark:text-slate-300 sm:text-base">
                  {paragraphs.map((text, index) => (
                    <p key={index}>{text}</p>
                  ))}
                </div>
              ) : (
                <p className="mt-4 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                  Informasi lengkap mengenai program ini dapat ditanyakan langsung melalui halaman kontak.
                </p>
              )}
            </div>
          </article>

          <aside className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm transition-colors dark:border-slate-800 dark:bg-slate-900 lg:sticky lg:top-24">
            <h2 className="text-lg font-bold text-slate-900 dark:text-white">
              Informasi Program
            </h2>

            <dl className="mt-5 space-y-4 text-sm">
              <div className="flex items-start gap-3">
                <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                  <Tag className="h-4 w-4" />
                </div>
                <div>
                  <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                    Kategori
                  </dt>
                  <dd className="mt-0.5 font-semibold text-slate-900 dark:text-white">
                    {kategoriLabel}
                  </dd>
                </div>
              </div>

              {layanan.rentang_usia && (
                <div className="flex items-start gap-3">
                  <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                    <Users className="h-4 w-4" />
                  </div>
                  <div>
                    <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                      Rentang Usia
                    </dt>
                    <dd className="mt-0.5 font-semibold text-slate-900 dark:text-white">
                      {layanan.rentang_usia}
                    </dd>
                  </div>
                </div>
              )}

              {layanan.jadwal && (
                <div className="flex items-start gap-3">
                  <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-brand-50 text-brand-700 dark:bg-brand-900/40 dark:text-emerald-300">
                    <Clock className="h-4 w-4" />
                  </div>
                  <div>
                    <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                      Jadwal
                    </dt>
                    <dd className="mt-0.5 font-semibold text-slate-900 dark:text-white">
                      {layanan.jadwal}
                    </dd>
                  </div>
                </div>
              )}
            </dl>

            <div className="mt-6 space-y-3 border-t border-stone-100 pt-6 dark:border-slate-800">
              <Link
                to="/kontak"
                className="inline-flex w-full items-center justify-center gap-2 rounded-lg bg-accent-500 px-4 py-2.5 text-sm font-semibold text-slate-900 transition-colors hover:bg-accent-600"
              >
                Tanya / Daftar Sekarang
                <ArrowRight className="h-4 w-4" />
              </Link>
              <Link
                to="/layanan"
                className="inline-flex w-full items-center justify-center rounded-lg border border-stone-200 px-4 py-2.5 text-sm font-semibold text-slate-700 transition-colors hover:border-brand-600 hover:text-brand-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:border-emerald-500 dark:hover:text-emerald-300"
              >
                Lihat Program Lainnya
              </Link>
            </div>
          </aside>
        </div>
      </div>
    </div>
  )
}