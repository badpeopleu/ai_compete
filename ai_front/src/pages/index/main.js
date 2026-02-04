import { createApp } from 'vue'
import App from './App.vue'
import router from '/src/router'
import axios from 'axios'

const app = createApp(App)

app.use(router)
app.use(axios)
app.mount('#app')

export const axiosInstance = axios.create({
  baseURL: 'http://localhost:8000', // Replace with your backend URL
  timeout: 10000, // Request timeout
})