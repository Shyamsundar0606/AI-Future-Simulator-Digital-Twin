import "./globals.css";

export const metadata = {
  title: "AI Future Simulator",
  description: "Local AI digital twin for future career simulation",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
