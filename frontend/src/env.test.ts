import { describe, expect, it } from 'vitest';

describe('env', () => {
  it('exposes the configured Vite variables', async () => {
    const meta = import.meta as ImportMeta & {
      env: Record<string, string | undefined>;
    };
    meta.env.VITE_API_URL = 'http://localhost:8000';
    meta.env.VITE_FRONTEND_PORT = '5173';

    const { VITE_API_URL, VITE_FRONTEND_PORT } = await import('./env');

    expect(VITE_API_URL).toBe('http://localhost:8000');
    expect(VITE_FRONTEND_PORT).toBe('5173');
  });
});
