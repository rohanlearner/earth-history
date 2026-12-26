/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // This app lives in a subfolder with its own lockfile; pin the tracing root
  // so Next doesn't guess the repo root.
  outputFileTracingRoot: import.meta.dirname,
};
export default nextConfig;
