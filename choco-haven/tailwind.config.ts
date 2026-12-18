import type { Config } from "tailwindcss";

export default {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        espresso: "#17110e",
        cocoa: "#241813",
        cream: "#f3eadc",
        champagne: "#c9ab7c",
        caramel: "#9b5d27",
      },
    },
  },
  plugins: [],
} satisfies Config;
