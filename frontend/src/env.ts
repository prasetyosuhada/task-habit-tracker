const env = import.meta as ImportMeta & {
  env: Record<string, string | undefined>;
};

export const VITE_API_URL = env.env.VITE_API_URL;
export const VITE_FRONTEND_PORT = env.env.VITE_FRONTEND_PORT;
