import { defineConfig } from 'astro/config';
import rehypePrintStyles from './src/lib/rehype-print-styles.mjs';

export default defineConfig({
  site: 'https://machinegunmagazine.com',
  devToolbar: { enabled: false },
  markdown: { rehypePlugins: [rehypePrintStyles] },
  vite: {
    // The project lives in iCloud Drive, where file-change events are
    // unreliable; polling makes the dev server notice every save.
    server: { watch: { usePolling: true, interval: 300 } },
  },
});
