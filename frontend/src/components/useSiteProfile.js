import { useEffect, useState } from 'react'

const api = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000/api'

export function useSiteProfile() {
  const [profile, setProfile] = useState({})
  useEffect(() => {
    let active = true
    fetch(`${api}/profile/`)
      .then(response => response.ok ? response.json() : Promise.reject())
      .then(data => { if (active && data) setProfile(data) })
      .catch(() => {})
    return () => { active = false }
  }, [])
  return profile
}
