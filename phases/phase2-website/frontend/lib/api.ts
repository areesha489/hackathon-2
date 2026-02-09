// API client for interacting with the backend
import { User } from './auth';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

interface ApiResponse<T> {
  data?: T;
  error?: string;
  message?: string;
}

class ApiClient {
  private baseUrl: string;

  constructor(baseUrl?: string) {
    this.baseUrl = baseUrl || API_BASE_URL;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<ApiResponse<T>> {
    const url = `${this.baseUrl}${endpoint}`;

    const defaultOptions: RequestInit = {
      credentials: 'include', // Include cookies in requests
      headers: {
        'Content-Type': 'application/json',
        ...(options.headers || {}),
      },
    };

    const requestOptions: RequestInit = {
      ...defaultOptions,
      ...options,
      headers: {
        ...defaultOptions.headers,
        ...options.headers,
      },
    };

    try {
      const response = await fetch(url, requestOptions);

      if (!response.ok) {
        const errorData = await response.text();
        return {
          error: errorData || `HTTP error! status: ${response.status}`,
        };
      }

      const data = await response.json();
      return { data };
    } catch (error) {
      return {
        error: error instanceof Error ? error.message : 'Network error occurred',
      };
    }
  }

  // Auth methods
  async register(email: string, password: string, fullName: string) {
    return this.request('/api/v1/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password, full_name: fullName }),
    });
  }

  async login(email: string, password: string) {
    return this.request('/api/v1/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
  }

  async logout() {
    return this.request('/api/v1/auth/logout', {
      method: 'POST',
    });
  }

  async refreshToken() {
    return this.request('/api/v1/auth/refresh', {
      method: 'POST',
    });
  }

  // User methods
  async getCurrentUser(): Promise<ApiResponse<User>> {
    return this.request('/api/v1/users/me');
  }

  async updateCurrentUser(userData: Partial<User>) {
    return this.request('/api/v1/users/me', {
      method: 'PUT',
      body: JSON.stringify(userData),
    });
  }

  // Task methods
  async getTasks() {
    return this.request('/api/v1/tasks');
  }

  async createTask(taskData: any) {
    return this.request('/api/v1/tasks', {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  }

  async updateTask(id: string, taskData: any) {
    return this.request(`/api/v1/tasks/${id}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  }

  async deleteTask(id: string) {
    return this.request(`/api/v1/tasks/${id}`, {
      method: 'DELETE',
    });
  }

  // Admin methods
  async getAllUsers() {
    return this.request('/api/v1/admin/users');
  }

  async getAllTasks() {
    return this.request('/api/v1/admin/tasks');
  }
}

export const apiClient = new ApiClient();