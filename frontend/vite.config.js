import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // Importante para o Docker expor a porta para fora do container
    host: true, // Equivalente a '0.0.0.0'
    port: 5173, 
    // Opcional no Linux (necessário no Windows/WSL), mas mal não faz:
    watch: {
      usePolling: true,
    },
    // Proxy reverso para evitar problemas de CORS no desenvolvimento
    proxy: {
      '/api': {
        target: 'http://backend:8000', // Nome do serviço no docker-compose
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  }
})