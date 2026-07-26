const env = (
  import.meta as ImportMeta & {
    env: Record<string, string | undefined>;
  }
).env;

const requireEnv = (name: string): string => {
  const value = env[name];
  if (value === undefined || value.trim() === '') {
    throw new Error(
      `Required environment variable ${name} is not set. See .env.example for the expected configuration.`,
    );
  }
  return value.trim();
};

const requireEnvInt = (name: string): number => {
  const value = requireEnv(name);
  const parsed = Number(value);
  if (!Number.isInteger(parsed)) {
    throw new Error(
      `Environment variable ${name} must be an integer, got "${value}".`,
    );
  }
  return parsed;
};

export const VITE_API_URL = requireEnv('VITE_API_URL');
export const VITE_FRONTEND_PORT = requireEnvInt('VITE_FRONTEND_PORT');
