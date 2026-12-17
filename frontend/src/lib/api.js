const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api'
).replace(/\/$/, '')

async function request(path, options = {}) {
  const url = `${API_BASE_URL}${path}`
  const response = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  })

  const isJson = response.headers.get('content-type')?.includes('application/json')
  const data = isJson ? await response.json() : null

  if (!response.ok) {
    const error = new Error(data?.detail || `Permintaan gagal (${response.status})`)
    error.status = response.status
    error.data = data
    throw error
  }

  return data
}

function buildQuery(params = {}) {
  const searchParams = new URLSearchParams()
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      searchParams.set(key, String(value))
    }
  })
  const queryString = searchParams.toString()
  return queryString ? `?${queryString}` : ''
}

export const api = {
  getHealth: () => request('/health/'),
  getProfil: () => request('/profil/'),
  getPengurus: (params) => request(`/pengurus/${buildQuery(params)}`),
  getLayanan: (params) => request(`/layanan/${buildQuery(params)}`),
  getLayananDetail: (slug) => request(`/layanan/${encodeURIComponent(slug)}/`),
  getTautan: () => request('/tautan/'),
  postPesan: (payload) =>
    request('/pesan/', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
}