import { fileURLToPath, URL } from 'node:url'
import mpa from "vite-plugin-mpa"

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vite.dev/config/
export default defineConfig({
	base: "/",
  plugins: [
    vue(),
    vueDevTools(),
	mpa.default({
		open: "index/index.html",
		scanDir: "src/pages",
		scanFile: "main.js",
		filename: "index.html"
	}),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
	
})

// export default defineConfig(
// {
// 	base: "/",
// 	plugins: [
// 		mpa.default({
// 			open: "index/index.html",
// 			scanDir: "src/pages",
// 			scanFile: "main.js",
// 			filename: "index.html"
// 		})
// 	]}
// )
