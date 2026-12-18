import { useEffect, useState } from 'react'
import { ExternalLink, Mail, MapPin, Phone, Send } from 'lucide-react'
import { api } from '../lib/api'

export default function KontakPage() {
  const [profil, setProfil] = useState(null)
  const [tautan, setTautan] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const [form, setForm] = useState({
    nama: '',
    email: '',
    telepon: '',
    pesan: '',
  })
  const [submitting, setSubmitting] = useState(false)
  const [submitStatus, setSubmitStatus] = useState({ type: '', message: '' })

  useEffect(() => {
    let active = true

    async function loadKontak() {
      try {
        const [profilData, tautanData] = await Promise.all([
          api.getProfil(),
          api.getTautan(),
        ])

        if (!active) return
        setProfil(profilData)
        setTautan(Array.isArray(tautanData) ? tautanData : [])
      } catch (err) {
        if (!active) return
        setError(err.message || 'Gagal memuat informasi kontak dari server.')
      } finally {
        if (active) setLoading(false)
      }
    }

    loadKontak()
    return () => {
      active = false
    }
  }, [])

  function handleChange(e) {
    const { name, value } = e.target
    setForm((prev) => ({ ...prev, [name]: value }))
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setSubmitting(true)
    setSubmitStatus({ type: '', message: '' })

    try {
      if (typeof api.kirimKontak === 'function') {
        await api.kirimKontak(form)
      } else {
        const baseUrl =
          import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api'
        const res = await fetch(`${baseUrl}/pesan/`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            ...form,
            subjek: form.subjek || 'Pesan dari Website',
        }),
        })
        if (!res.ok) {
          throw new Error('Gagal mengirim pesan. Silakan coba lagi.')
        }
      }

      setSubmitStatus({
        type: 'success',
        message: 'Pesan Anda berhasil dikirim. Terima kasih telah menghubungi kami.',
      })
      setForm({ nama: '', email: '', telepon: '', pesan: '' })
    } catch (err) {
      setSubmitStatus({
        type: 'error',
        message: err.message || 'Terjadi kesalahan saat mengirim pesan.',
      })
    } finally {
      setSubmitting(false)
    }
  }

  if (loading) {
    return (
      <section className="mx-auto max-w-6xl px-4 py-20 text-center sm:px-6 lg:px-8">
        <p className="text-sm text-slate-500">Memuat halaman kontak...</p>
      </section>
    )
  }

  return (
    <div className="bg-stone-50 pb-16">
      {/* Header Halaman */}
      <section className="bg-brand-900 text-white">
        <div className="mx-auto max-w-6xl px-4 py-14 sm:px-6 lg:px-8">
          <span className="inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold text-emerald-100">
            Hubungi Kami
          </span>
          <h1 className="mt-3 text-3xl font-bold tracking-tight sm:text-4xl">
            Kontak &amp; Informasi
          </h1>
          <p className="mt-2 max-w-2xl text-sm text-emerald-100/90 sm:text-base">
            Silakan hubungi kami untuk pertanyaan seputar program, pendaftaran peserta didik baru, atau kunjungan sekolah.
          </p>
        </div>
      </section>

      <div className="mx-auto max-w-6xl px-4 pt-10 sm:px-6 lg:px-8">
        {error && (
          <div className="mb-8 rounded-lg border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800">
            Sebagian data belum dapat dimuat: {error}. Pastikan backend Django sedang berjalan.
          </div>
        )}

        <div className="grid gap-8 lg:grid-cols-5">
          {/* Info Kontak & Tautan */}
          <div className="space-y-4 lg:col-span-2">
            <div className="rounded-xl border border-stone-200 bg-white p-6 shadow-sm">
              <h2 className="text-lg font-bold text-slate-900">
                Informasi Sekolah
              </h2>

              <div className="mt-5 space-y-4 text-sm text-slate-600">
                <div className="flex items-start gap-3">
                  <MapPin className="mt-0.5 h-5 w-5 shrink-0 text-brand-700" />
                  <div>
                    <p className="font-semibold text-slate-900">Alamat</p>
                    <p className="mt-0.5">
                      {profil?.alamat || 'Pabelan, Kartasura, Sukoharjo'}
                    </p>
                  </div>
                </div>

                {profil?.telepon && (
                  <div className="flex items-start gap-3">
                    <Phone className="mt-0.5 h-5 w-5 shrink-0 text-brand-700" />
                    <div>
                      <p className="font-semibold text-slate-900">Telepon / WA</p>
                      <p className="mt-0.5">{profil.telepon}</p>
                    </div>
                  </div>
                )}

                {profil?.email && (
                  <div className="flex items-start gap-3">
                    <Mail className="mt-0.5 h-5 w-5 shrink-0 text-brand-700" />
                    <div>
                      <p className="font-semibold text-slate-900">Email</p>
                      <p className="mt-0.5">{profil.email}</p>
                    </div>
                  </div>
                )}
              </div>
            </div>

            {tautan.length > 0 && (
              <div className="rounded-xl border border-stone-200 bg-white p-6 shadow-sm">
                <h3 className="text-sm font-bold text-slate-900">
                  Tautan Terkait
                </h3>
                <ul className="mt-3 space-y-2">
                  {tautan.map((item) => (
                    <li key={item.id || item.url}>
                      <a
                        href={item.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-2 text-sm font-medium text-brand-700 hover:text-brand-800 hover:underline"
                      >
                        {item.judul || item.nama}
                        <ExternalLink className="h-3.5 w-3.5" />
                      </a>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>

          {/* Form Kirim Pesan */}
          <div className="rounded-xl border border-stone-200 bg-white p-6 shadow-sm lg:col-span-3">
            <h2 className="text-lg font-bold text-slate-900">Kirim Pesan</h2>
            <p className="mt-1 text-sm text-slate-500">
              Isi formulir di bawah ini dan tim kami akan segera menghubungi Anda.
            </p>

            {submitStatus.message && (
              <div
                className={`mt-4 rounded-lg border px-4 py-3 text-sm ${
                  submitStatus.type === 'success'
                    ? 'border-emerald-200 bg-emerald-50 text-emerald-800'
                    : 'border-red-200 bg-red-50 text-red-700'
                }`}
              >
                {submitStatus.message}
              </div>
            )}

            <form onSubmit={handleSubmit} className="mt-5 space-y-4">
              <div>
                <label
                  htmlFor="nama"
                  className="block text-sm font-medium text-slate-700"
                >
                  Nama Lengkap
                </label>
                <input
                  id="nama"
                  name="nama"
                  type="text"
                  required
                  value={form.nama}
                  onChange={handleChange}
                  placeholder="Masukkan nama Anda"
                  className="mt-1 w-full rounded-lg border border-stone-300 px-3.5 py-2 text-sm text-slate-900 focus:border-brand-600 focus:outline-none focus:ring-1 focus:ring-brand-600"
                />
              </div>

              <div className="grid gap-4 sm:grid-cols-2">
                <div>
                  <label
                    htmlFor="email"
                    className="block text-sm font-medium text-slate-700"
                  >
                    Email
                  </label>
                  <input
                    id="email"
                    name="email"
                    type="email"
                    required
                    value={form.email}
                    onChange={handleChange}
                    placeholder="nama@contoh.com"
                    className="mt-1 w-full rounded-lg border border-stone-300 px-3.5 py-2 text-sm text-slate-900 focus:border-brand-600 focus:outline-none focus:ring-1 focus:ring-brand-600"
                  />
                </div>
                <div>
                  <label
                    htmlFor="telepon"
                    className="block text-sm font-medium text-slate-700"
                  >
                    No. Telepon / WhatsApp
                  </label>
                  <input
                    id="telepon"
                    name="telepon"
                    type="tel"
                    value={form.telepon}
                    onChange={handleChange}
                    placeholder="08xxxxxxxxxx"
                    className="mt-1 w-full rounded-lg border border-stone-300 px-3.5 py-2 text-sm text-slate-900 focus:border-brand-600 focus:outline-none focus:ring-1 focus:ring-brand-600"
                  />
                </div>
              </div>

              <div>
                <label
                  htmlFor="pesan"
                  className="block text-sm font-medium text-slate-700"
                >
                  Pesan
                </label>
                <textarea
                  id="pesan"
                  name="pesan"
                  rows={4}
                  required
                  value={form.pesan}
                  onChange={handleChange}
                  placeholder="Tuliskan pertanyaan atau pesan Anda..."
                  className="mt-1 w-full rounded-lg border border-stone-300 px-3.5 py-2 text-sm text-slate-900 focus:border-brand-600 focus:outline-none focus:ring-1 focus:ring-brand-600"
                />
              </div>

              <button
                type="submit"
                disabled={submitting}
                className="inline-flex items-center gap-2 rounded-lg bg-brand-700 px-5 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-brand-800 disabled:cursor-not-allowed disabled:opacity-60"
              >
                <Send className="h-4 w-4" />
                {submitting ? 'Mengirim...' : 'Kirim Pesan'}
              </button>
            </form>
          </div>
        </div>
      </div>
    </div>
  )
}