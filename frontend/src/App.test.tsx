import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import App from './App';

describe('App', () => {
  it('renders the application heading', () => {
    render(<App />);

    expect(
      screen.getByRole('heading', { level: 1, name: 'Task & Habit Tracker' })
    ).toBeInTheDocument();
  });

  it('renders the scaffold message inside a main landmark', () => {
    render(<App />);

    const main = screen.getByRole('main');
    expect(main).toHaveTextContent('Frontend scaffold is ready.');
  });
});
