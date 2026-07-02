import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
    "../../packages/shared/src/**/*.{ts,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        surface: "#f7f5ef",
        panel: "#fbfaf6",
        ink: "#1f2a2b",
        muted: "#617072",
        line: "#d8d0c4",
        accent: "#0f766e",
        accentSoft: "#d8f0ec",
        warn: "#c65d2e",
        slate: "#eff1ea"
      },
      fontFamily: {
        display: ["Georgia", "Times New Roman", "serif"],
        body: ["ui-sans-serif", "system-ui", "sans-serif"]
      },
      boxShadow: {
        panel: "0 18px 45px rgba(31, 42, 43, 0.08)"
      },
      backgroundImage: {
        grid: "linear-gradient(rgba(15, 118, 110, 0.08) 1px, transparent 1px), linear-gradient(90deg, rgba(15, 118, 110, 0.08) 1px, transparent 1px)"
      }
    }
  },
  plugins: []
};

export default config;
