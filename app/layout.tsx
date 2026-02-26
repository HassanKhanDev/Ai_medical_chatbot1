export const metadata = {
  title: "AI Medical Chatbot",
  description: "Your AI-powered medical assistant",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
