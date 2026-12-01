// Tailwind (Play CDN) theme — QRvent design tokens from the Figma file
tailwind.config = {
  theme: {
    extend: {
      colors: {
        ink: {
          900: '#0A1122', // page background
          800: '#0C1527', // header / screen surface
          700: '#101A2F', // cards & panels
          600: '#0B1324', // inputs
          500: '#17223B', // active nav, table heads
        },
        line: { DEFAULT: '#1D2943', strong: '#2A3650' },
        brand: { DEFAULT: '#FF6A1A', dark: '#E85A0C', soft: '#3A1F12' },
        txt: { DEFAULT: '#E8ECF3', sub: '#D5DAE6', muted: '#8E9AB0', faint: '#6B7493' },
        ok: { DEFAULT: '#86EFAC', bg: '#14532D', solid: '#22C55E' },
        warn: { DEFAULT: '#FCD34D', bg: '#5A3E0E', solid: '#F59E0B' },
        bad: { DEFAULT: '#FCA5A5', bg: '#5B1A1A', solid: '#EF4444' },
      },
      fontFamily: { sans: ['Inter', 'system-ui', 'Segoe UI', 'sans-serif'] },
      maxWidth: { site: '72rem' },
    },
  },
};
