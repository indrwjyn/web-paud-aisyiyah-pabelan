import { api } from './api'

const KEY = 'paud-auth'
export const getAuth = () => { try { return JSON.parse(sessionStorage.getItem(KEY) || 'null') } catch { return null } }
export const saveAuth = (value) => sessionStorage.setItem(KEY, JSON.stringify(value))
export const clearAuth = () => sessionStorage.removeItem(KEY)
export async function requestStaff(path, options = {}) {
  let auth = getAuth()
  if (!auth?.access) throw Object.assign(new Error('Sesi login berakhir.'), { status: 401 })
  const headers = { ...(options.body instanceof FormData ? {} : { 'Content-Type': 'application/json' }), ...options.headers, Authorization: `Bearer ${auth.access}` }
  let response
  try { response = await api.kelola(path, { ...options, headers }) } catch (error) {
    if (error.status !== 401 || !auth.refresh) { clearAuth(); throw error }
    const fresh = await api.refresh(auth.refresh)
    saveAuth({ access: fresh.access, refresh: fresh.refresh || auth.refresh })
    response = await api.kelola(path, { ...options, headers: { ...headers, Authorization: `Bearer ${fresh.access}` } })
  }
  return response
}
export const logout = clearAuth

export function formatApiError(error) {
  const data = error?.data
  if (data && typeof data === 'object') return Object.values(data).flat().join(' ')
  return error?.message || 'Terjadi kesalahan.'
} 
