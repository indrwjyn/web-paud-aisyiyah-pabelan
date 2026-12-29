import { useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import {
  ArrowRight,
  Calendar,
  ChevronLeft,
  ChevronRight,
  Newspaper,
  Search,
  X,
} from 'lucide-react'
import { api, resolveMediaUrl } from '../lib/api'

const PAGE_SIZE = 6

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

function SearchBar({ initialValue, onSearch, onReset }) {
  const [input, setInput] = useState(initialValue)

  function handleSubmit(event) {
    event.preventDefault()
    onSearch(input.trim())
  }

  function handleClear() {
    setInput('')
    onReset()
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="flex flex-col gap-2 sm:flex-row sm:items-center"
    >
      <div className="relative flex-1">
        <Search className="pointer-events-none absolute top-1/2 left-3.5 h-4 w-4 -translate-y-1/2 text-slate-400" />
        <input
          type="text"
          value={input}
          onChange={(event) => setInput(event.target.value)}
          placeholder="Cari judul atau topik berita..."
          aria-label="Cari berita"
          className="w-full rounded-lg border border-stone-200 bg-white py-2.5 pr-10 pl-10 text-sm text-slate-900 placeholder:text-slate-400 focus:border-brand-600 focus:outline-none dark:border-slate-700 dark:bg-slate-900 dark:text-white dark:placeholder:text-slate-500 dark:focus:border-emerald-500"
        />
        {input && (
          <button
            type="button"
            onClick={handleClear}
            aria-label="Hapus kata kunci"
            className="absolute top-1/2 right-2.5 -translate-y-1/2 rounded p-1 text-slate-400 hover:bg-stone-100 hover:text-slate-600 dark:hover:bg-slate-800 dark:hover:text-slate-300"
          >
            <X className="h-4 w-4" />
          </button>
        )}
      </div>
      <button
        type="submit"
        className="rounded-lg bg-brand-700 px-5 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-brand-800 dark:bg-emerald-600 dark:hover:bg-emerald-500"
      >
        Cari
      </button>
    </form>
  )
}

export default function BeritaPage() {
  const [searchParams, setSearchParams] = useSearchParams()
  const parsedPage = Number.parseInt(searchParams.get('page') || '1', 10)
  const page = Number.isNaN(parsedPage) || parsedPage < 1 ? 1 : parsedPage
  const searchQuery = (searchParams.get('search') || '').trim()
  const categorySlug = (searchParams.get('kategori') || '').trim()
  const requestKey = `${page}|${searchQuery}|${categorySlug}`

  const [categories, setCategories] = useState([])
  const [state, setState] = useState({
    key: '',
    items: [],
    count: 0,
    hasNext: false,
    hasPrev: false,
    error: '',
    errorStatus: null,
  })

  useEffect(() => {
    api.getKategoriBerita().then(setCategories).catch(() => setCategories([]))
  }, [])

  useEffect(() => {
    let active = true

    async function loadBerita() {
      try {
        const data = await api.getBerita({
          page,
          search: searchQuery || undefined,
          kategori: categorySlug || undefined,
        })
        if (!active) return

        const items = Array.isArray(data) ? data : data?.results || []
        const count = Array.isArray(data)
          ? data.length
          : (data?.count ?? items.length)

        setState({
          key: requestKey,
          items,
          count,
          hasNext: Boolean(!Array.isArray(data) && data?.next),
          hasPrev: Boolean(!Array.isArray(data) && data?.previous),
          error: '',
          errorStatus: null,
        })
      } catch (err) {
        if (!active) return
        setState({
          key: requestKey,
          items: [],
          count: 0,
          hasNext: false,
          hasPrev: false,
          error: err.message || 'Gagal memuat daftar berita dari server.',
          errorStatus: err.status || null,
        })
      }
    }

    loadBerita()
    return () => {
      active = false
    }
  }, [page, searchQuery, categorySlug, requestKey])

  const loading = state.key !== requestKey
  const berita = loading ? [] : state.items
  const count = loading ? 0 : state.count
  const hasNext = loading ? false : state.hasNext
  const hasPrev = loading ? false : state.hasPrev
  const error = loading ? '' : state.error
  const errorStatus = loading ? null : state.errorStatus
  const totalPages = Math.max(1, Math.ceil(count / PAGE_SIZE))

  function updateQuery(nextSearch, nextPage) {
    const params = {}
    if (nextSearch) params.search = nextSearch
    if (categorySlug) params.kategori = categorySlug
    if (nextPage > 1) params.page = String(nextPage)
    setSearchParams(params)
  }

  function handleCategoryChange(slug) {
    const params = {}
    if (searchQuery) params.search = searchQuery
    if (slug) params.kategori = slug
    setSearchParams(params)
  }

  function handleSearch(keyword) {
    updateQuery(keyword, 1)
  }

  function handleReset() {
    updateQuery('', 1)
  }

  function handlePageChange(nextPage) {
    updateQuery(searchQuery, nextPage)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  return (
    <div className="bg-stone-50 pb-16 transition-colors dark:bg-slate-950">
      {/* Header Halaman */}
      <section className="bg-brand-900 text-white transition-colors dark:border-b dark:border-slate-800 dark:bg-slate-900">
        <div className="mx-auto max-w-6xl px-4 py-14 sm:px-6 lg:px-8">
          <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold text-emerald-100 dark:bg-emerald-500/20 dark:text-emerald-300">
            Kabar Sekolah
          </span>
          <h1 className="mt-3 text-3xl font-bold tracking-tight sm:text-4xl">
            Berita &amp; Kegiatan
          </h1>
          <p className="mt-2 max-w-2xl text-sm text-emerald-100/90 dark:text-slate-300 sm:text-base">
            Informasi terbaru seputar aktivitas pembelajaran, ekstrakurikuler, dan
            pengumuman resmi PAUD &apos;Aisyiyah Pabelan.
          </p>
        </div>
      </section>

      <div className="mx-auto max-w-6xl px-4 pt-10 sm:px-6 lg:px-8">
        {/* Form Pencarian */}
        <div className="mb-8">
          <SearchBar
            key={searchQuery}
            initialValue={searchQuery}
            onSearch={handleSearch}
            onReset={handleReset}
          />
          {categories.length > 0 && (
            <div className="mt-4 flex flex-wrap gap-2" aria-label="Filter kategori berita">
              <button type="button" onClick={() => handleCategoryChange('')} className={`rounded-full px-3 py-1.5 text-xs font-semibold ${!categorySlug ? 'bg-brand-700 text-white dark:bg-emerald-600' : 'border border-stone-200 bg-white text-slate-600 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300'}`}>Semua</button>
              {categories.map((category) => (
                <button key={category.slug} type="button" onClick={() => handleCategoryChange(category.slug)} className={`rounded-full px-3 py-1.5 text-xs font-semibold ${categorySlug === category.slug ? 'bg-brand-700 text-white dark:bg-emerald-600' : 'border border-stone-200 bg-white text-slate-600 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300'}`}>
                  {category.nama}
                </button>
              ))}
            </div>
          )}
          {!loading && !error && (
            <p className="mt-3 text-xs text-slate-500 dark:text-slate-400">
              {searchQuery
                ? `Menampilkan ${count} hasil untuk "${searchQuery}".`
                : `Menampilkan ${count} berita terbit.`}
            </p>
          )}
        </div>

        {/* Status Error */}
        {error && (
          <div className="mb-8 rounded-lg border border-amber-200 bg-amber-50 px-4 py-4 text-sm text-amber-800 dark:border-amber-800 dark:bg-amber-950/50 dark:text-amber-200">
            <p>
              {errorStatus === 404 && page > 1
                ? 'Halaman berita yang diminta tidak tersedia.'
                : `Berita belum dapat dimuat: ${error}. Pastikan backend Django sedang berjalan.`}
            </p>
            {errorStatus === 404 && page > 1 && (
              <button
                type="button"
                onClick={() => updateQuery(searchQuery, 1)}
                className="mt-3 rounded-lg border border-amber-300 bg-white px-3 py-1.5 text-xs font-semibold text-amber-800 hover:bg-amber-100 dark:border-amber-700 dark:bg-amber-900/50 dark:text-amber-100 dark:hover:bg-amber-900"
              >
                Kembali ke halaman 1
              </button>
            )}
          </div>
        )}

        {/* Daftar Berita */}
        {loading ? (
          <div className="rounded-xl border border-stone-200 bg-white py-16 text-center text-sm text-slate-500 transition-colors dark:border-slate-800 dark:bg-slate-900 dark:text-slate-400">
            Memuat daftar berita...
          </div>
        ) : !error && berita.length === 0 ? (
          <div className="rounded-xl border border-stone-200 bg-white px-6 py-12 text-center transition-colors dark:border-slate-800 dark:bg-slate-900">
            <Newspaper className="mx-auto h-8 w-8 text-slate-400 dark:text-slate-500" />
            <h2 className="mt-3 text-base font-semibold text-slate-900 dark:text-white">
              {searchQuery
                ? 'Berita tidak ditemukan'
                : 'Belum ada berita yang diterbitkan'}
            </h2>
            <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
              {searchQuery
                ? `Tidak ada berita yang cocok dengan kata kunci "${searchQuery}".`
                : 'Silakan kembali lagi nanti untuk informasi terbaru dari sekolah.'}
            </p>
            {searchQuery && (
              <button
                type="button"
                onClick={handleReset}
                className="mt-4 rounded-lg border border-stone-200 bg-white px-4 py-2 text-sm font-medium text-slate-700 hover:border-brand-600 hover:text-brand-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:border-emerald-500 dark:hover:text-emerald-300"
              >
                Reset Pencarian
              </button>
            )}
          </div>
        ) : (
          !error && (
            <>
              <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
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
                        {item.kategori?.nama && (
                          <span className="mb-2 inline-flex w-fit rounded-full bg-accent-100 px-2.5 py-1 text-xs font-semibold text-slate-700 dark:bg-amber-500/20 dark:text-amber-200">
                            {item.kategori.nama}
                          </span>
                        )}
                        {tanggal && (
                          <div className="flex items-center gap-1.5 text-xs text-slate-500 dark:text-slate-400">
                            <Calendar className="h-3.5 w-3.5 text-brand-600 dark:text-emerald-400" />
                            <time dateTime={item.tanggal_terbit}>{tanggal}</time>
                          </div>
                        )}

                        <h2 className="mt-2.5 line-clamp-2 text-lg font-bold leading-snug text-slate-900 dark:text-white">
                          <Link
                            to={`/berita/${encodeURIComponent(item.slug)}`}
                            className="hover:text-brand-700 dark:hover:text-emerald-400"
                          >
                            {item.judul}
                          </Link>
                        </h2>

                        <p className="mt-2 line-clamp-3 flex-1 text-sm leading-relaxed text-slate-600 dark:text-slate-300">
                          {item.ringkasan || 'Baca selengkapnya untuk melihat isi berita.'}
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

              {/* Pagination */}
              {(hasPrev || hasNext || totalPages > 1) && (
                <div className="mt-10 flex flex-wrap items-center justify-between gap-4 border-t border-stone-200 pt-6 dark:border-slate-800">
                  <p className="text-sm text-slate-600 dark:text-slate-400">
                    Halaman <span className="font-semibold text-slate-900 dark:text-white">{page}</span>{' '}
                    dari <span className="font-semibold text-slate-900 dark:text-white">{totalPages}</span>
                  </p>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      disabled={!hasPrev || page <= 1}
                      onClick={() => handlePageChange(page - 1)}
                      className="inline-flex items-center gap-1 rounded-lg border border-stone-200 bg-white px-3.5 py-2 text-sm font-medium text-slate-700 transition-colors hover:border-brand-600 hover:text-brand-700 disabled:cursor-not-allowed disabled:opacity-50 disabled:hover:border-stone-200 disabled:hover:text-slate-700 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:border-emerald-500 dark:hover:text-emerald-300 dark:disabled:hover:border-slate-700 dark:disabled:hover:text-slate-200"
                    >
                      <ChevronLeft className="h-4 w-4" />
                      Sebelumnya
                    </button>
                    <button
                      type="button"
                      disabled={!hasNext}
                      onClick={() => handlePageChange(page + 1)}
                      className="inline-flex items-center gap-1 rounded-lg border border-stone-200 bg-white px-3.5 py-2 text-sm font-medium text-slate-700 transition-colors hover:border-brand-600 hover:text-brand-700 disabled:cursor-not-allowed disabled:opacity-50 disabled:hover:border-stone-200 disabled:hover:text-slate-700 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:border-emerald-500 dark:hover:text-emerald-300 dark:disabled:hover:border-slate-700 dark:disabled:hover:text-slate-200"
                    >
                      Selanjutnya
                      <ChevronRight className="h-4 w-4" />
                    </button>
                  </div>
                </div>
              )}
            </>
          )
        )}
      </div>
    </div>
  )
}