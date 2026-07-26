const viteEnv = (import.meta as ImportMeta & {
  env: Record<string, string | undefined>;
}).env;

export const getEnv = (name: string, fallback?: string): string => {
  const value = viteEnv[name] ?? fallback;
  if (value === undefined) {
    throw new Error(`Missing required environment variable: ${name}`);
  }
  return value;
};

export const getIntEnv = (name: string, fallback?: number): number => {
  const raw = viteEnv[name];
  if (raw === undefined || raw === '') {
    if (fallback === undefined) {
      throw new Error(`Missing required environment variable: ${name}`);
    }
    return fallback;
  }
  return Number.parseInt(raw, 10);
};

export const VITE_API_URL = getEnv('VITE_API_URL', 'http://localhost:8000');
export const VITE_FRONTEND_PORT = getIntEnv('VITE_FRONTEND_PORT', 5173);
