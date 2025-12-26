import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const user = ref(null)

  const isAuthenticated = computed(() => !!token.value)
  const isAdmin = computed(() => user.value?.role === 'admin')
  const isOperator = computed(() => user.value?.role === 'operator')

  function setToken(newToken) {
    token.value = newToken
    if (newToken) {
      localStorage.setItem('token', newToken)
      api.defaults.headers.common['Authorization'] = `Token ${newToken}`
    } else {
      localStorage.removeItem('token')
      delete api.defaults.headers.common['Authorization']
    }
  }

  function setUser(userData) {
    user.value = userData
  }

  async function login(credentials) {
    const response = await api.post('/auth/users/login/', credentials)
    setToken(response.data.token)
    setUser(response.data.user)
    return response.data
  }

  async function register(userData) {
    const response = await api.post('/auth/users/register/', userData)
    setToken(response.data.token)
    setUser(response.data.user)
    return response.data
  }

  async function fetchUser() {
    try {
      const response = await api.get('/auth/users/me/')
      setUser(response.data)
      return response.data
    } catch (error) {
      logout()
      throw error
    }
  }

  function logout() {
    setToken('')
    setUser(null)
  }

  // 初始化时设置token
  if (token.value) {
    api.defaults.headers.common['Authorization'] = `Token ${token.value}`
    fetchUser().catch(() => {})
  }

  return {
    token,
    user,
    isAuthenticated,
    isAdmin,
    isOperator,
    login,
    register,
    logout,
    fetchUser,
    setUser
  }
})






