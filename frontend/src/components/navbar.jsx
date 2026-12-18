import { useEffect, useState } from 'react'
import { Link, NavLink } from 'react-router-dom'
import { Menu, Moon, Sun, X } from 'lucide-react'
import logoMuhammadiyah from '../assets/Muhammadiyah.svg'

const navItems = [
  { to: '/', label: 'Beranda', end: true },
  { to: '/profil', label: 'Profil' },
  { to: '/layanan', label: 'Layanan' },
  { to: '/berita', label: 'Berita' },
  { to: '/kontak', label: 'Kontak' },
]

export default function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false)
  const [isDark, setIsDark] = useState(() => {
    return localStorage.getItem('theme') === 'dark'
  })

  useEffect(() => {
    const root = document.documentElement
    if (isDark) {
      root.classList.add('dark')
      localStorage.setItem('theme', 'dark')
    } else {
      root.classList.remove('dark')
      localStorage.setItem('theme', 'light')
    }
  }, [isDark])

  const linkClass = ({ isActive }) =>
    `text-sm font-medium transition-colors ${
      isActive
        ? 'text-brand-700 font-semibold dark:text-emerald-400'
        : 'text-slate-600 hover:text-brand-700 dark:text-slate-300 dark:hover:text-emerald-400'
    }`

  return (
  <header className="sticky top-0 z-40 border-b border-stone-200 bg-white/95 backdrop-blur transition-colors dark:border-slate-800 dark:bg-slate-900/95">
    <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6 lg:px-8">
      <Link to="/" className="flex items-center gap-2.5">
        <img
          src={logoMuhammadiyah}
          alt="Logo Muhammadiyah"
          className="h-9 w-9 shrink-0 rounded-lg bg-white object-contain p-1"
        />
        <div className="leading-tight">
          <span className="block text-sm font-bold text-slate-900 dark:text-white">
            PAUD &apos;Aisyiyah
          </span>
          <span className="block text-xs text-slate-500 dark:text-slate-400">
            Pabelan
          </span>
        </div>
      </Link>

        {/* Navigasi Desktop */}
        <nav className="hidden items-center gap-6 md:flex">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.end}
              className={linkClass}
            >
              {item.label}
            </NavLink>
          ))}
          <button
            type="button"
            onClick={() => setIsDark((prev) => !prev)}
            aria-label="Ubah mode tampilan"
            className="rounded-lg p-2 text-slate-600 transition-colors hover:bg-stone-100 dark:text-slate-300 dark:hover:bg-slate-800"
          >
            {isDark ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
          </button>
        </nav>

        {/* Tombol Mobile (Toggle Dark Mode + Menu) */}
        <div className="flex items-center gap-1 md:hidden">
          <button
            type="button"
            onClick={() => setIsDark((prev) => !prev)}
            aria-label="Ubah mode tampilan"
            className="inline-flex items-center justify-center rounded-lg p-2 text-slate-600 transition-colors hover:bg-stone-100 dark:text-slate-300 dark:hover:bg-slate-800"
          >
            {isDark ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
          </button>
          <button
            type="button"
            onClick={() => setMenuOpen((prev) => !prev)}
            className="inline-flex items-center justify-center rounded-lg p-2 text-slate-600 hover:bg-stone-100 dark:text-slate-300 dark:hover:bg-slate-800"
            aria-label="Toggle navigasi"
          >
            {menuOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>
      </div>

      {/* Menu Mobile */}
      {menuOpen && (
        <nav className="border-t border-stone-200 bg-white px-4 py-3 transition-colors dark:border-slate-800 dark:bg-slate-900 md:hidden">
          <div className="flex flex-col gap-3">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                onClick={() => setMenuOpen(false)}
                className={linkClass}
              >
                {item.label}
              </NavLink>
            ))}
          </div>
        </nav>
      )}
    </header>
  )
}