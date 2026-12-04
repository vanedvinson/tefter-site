import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://tefter.edvinkovacevic.com',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
