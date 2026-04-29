/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/**/*.{js,jsx}", "./components/**/*.{js,jsx}", "./lib/**/*.{js,jsx}"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        ink: "#111827",
        mist: "#f7f7f2",
        pine: "#0f766e",
        coral: "#e76f51",
        saffron: "#f4a261",
      },
      boxShadow: {
        soft: "0 14px 40px rgba(17, 24, 39, 0.08)",
      },
    },
  },
  plugins: [],
};
