// Auth utilities for handling JWT tokens and authentication state
import { cookies } from 'next/headers';

export interface User {
  id: string;
  email: string;
  full_name: string;
  role: 'user' | 'admin';
  avatar_url?: string;
  is_active: boolean;
  created_at: string;
}

export interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

export const getAccessToken = (): string | null => {
  // In a Next.js app, we'd typically get this from cookies on the server side
  // For client-side, we rely on the browser sending cookies automatically with requests
  if (typeof window !== 'undefined') {
    // Client-side implementation would go here if needed
    // Usually we rely on HTTP-only cookies and let the browser handle them
    return null;
  }
  return null;
};

export const setAuthCookies = (accessToken: string, refreshToken: string): void => {
  // This would be handled server-side in Next.js API routes
  // HTTP-only cookies are set via response headers
};

export const clearAuthCookies = (): void => {
  // This would be handled server-side in Next.js API routes
  // HTTP-only cookies are cleared via response headers
};

export const checkAuthStatus = async (): Promise<boolean> => {
  try {
    const response = await fetch('/api/v1/users/me', {
      method: 'GET',
      credentials: 'include', // Include cookies in requests
    });

    return response.ok;
  } catch (error) {
    console.error('Auth status check failed:', error);
    return false;
  }
};

export const getUserProfile = async (): Promise<User | null> => {
  try {
    const response = await fetch('/api/v1/users/me', {
      method: 'GET',
      credentials: 'include', // Include cookies in requests
    });

    if (response.ok) {
      const userData = await response.json();
      return userData;
    }

    return null;
  } catch (error) {
    console.error('Failed to fetch user profile:', error);
    return null;
  }
};