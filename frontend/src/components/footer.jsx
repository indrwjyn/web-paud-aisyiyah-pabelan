import { Link } from 'react-router-dom'

export default function Footer() {
  const year = new Date().getFullYear()

  return (
    <footer className="border-t border-stone-200 bg-brand-900 text-stone-100">
      <div className="mx-auto grid max-w-6xl gap-8 px-4 py-10 sm:px-6 md:grid-cols-3 lg:px-8">
        <div>
          <h2 className="text-base font-bold text-white">
            PAUD &apos;Aisyiyah Pabelan
          </h2>
          <p className="mt-2 text-sm leading-relaxed text-emerald-100/80">
            Mewujudkan generasi yang cerdas, ceria, mandiri, dan berakhlak mulia
            sesuai nilai Islam.
          </p>
        </div>

        <div>
          <h3 className="text-sm font-semibold uppercase tracking-wider text-emerald-200">
            Navigasi
          </h3>
          <ul className="mt-3 space-y-2 text-sm text-emerald-100/80">
            <li>
              <Link to="/" className="hover:text-white">
                Beranda
              </Link>
            </li>
            <li>
              <Link to="/profil" className="hover:text-white">
                Profil &amp; Pengurus
              </Link>
            </li>
            <li>
              <Link to="/layanan" className="hover:text-white">
                Layanan &amp; Program
              </Link>
            </li>
            <li>
              <Link to="/berita" className="hover:text-white">
                Berita &amp; Kegiatan
              </Link>
            </li>
            <li>
              <Link to="/kontak" className="hover:text-white">
                Kontak
              </Link>
            </li>
          </ul>
        </div>

        <div>
          <h3 className="text-sm font-semibold uppercase tracking-wider text-emerald-200">
            Organisasi
          </h3>
          <p className="mt-3 text-sm text-emerald-100/80">
            Di bawah naungan &apos;Aisyiyah Ranting Pabelan, Kartasura,
            Sukoharjo.
          </p>
        </div>
      </div>

      <div className="border-t border-emerald-800/80 py-4 text-center text-xs text-emerald-200/80">
        &copy; {year} PAUD &apos;Aisyiyah Pabelan. Hak cipta dilindungi.
      </div>
    </footer>
  )
}