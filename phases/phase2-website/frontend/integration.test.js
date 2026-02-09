/**
 * Simple integration test for API connection
 * Tests real API calls to the backend
 */

const BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Test constants
const TEST_EMAIL = `test_${Date.now()}@example.com`;
const TEST_PASSWORD = 'TestPassword123!';
const TEST_TASK_TITLE = 'Integration test task';

describe('API Integration Tests', () => {
  let cookies = '';
  let taskId = null;

  // Increase timeout for API calls
  jest.setTimeout(30000);

  test('AUTH TEST - Register and login user', async () => {
    // Register a test user
    const registerResponse = await fetch(`${BASE_URL}/api/v1/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: TEST_EMAIL,
        password: TEST_PASSWORD,
        full_name: 'Test User'
      }),
      credentials: 'include'
    });

    expect(registerResponse.status).toBe(200);
    const registerData = await registerResponse.json();
    expect(registerData.email).toBe(TEST_EMAIL);

    // Get cookies from the response
    const setCookies = registerResponse.headers.raw()['set-cookie'];
    if (setCookies) {
      cookies = setCookies.map(cookie => cookie.split(';')[0]).join('; ');
    }

    // Login the user
    const loginResponse = await fetch(`${BASE_URL}/api/v1/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Cookie': cookies
      },
      body: JSON.stringify({
        email: TEST_EMAIL,
        password: TEST_PASSWORD
      })
    });

    expect(loginResponse.status).toBe(200);
    const loginData = await loginResponse.json();
    expect(loginData.message).toBe('Login successful');

    // Get updated cookies after login
    const loginCookies = loginResponse.headers.raw()['set-cookie'];
    if (loginCookies) {
      cookies = loginCookies.map(cookie => cookie.split(';')[0]).join('; ');
    }
  });

  test('CREATE TASK TEST - Send dummy task from frontend', async () => {
    const taskData = {
      title: TEST_TASK_TITLE,
      description: 'This is a test task created during integration testing',
      completed: false
    };

    const response = await fetch(`${BASE_URL}/api/v1/tasks`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Cookie': cookies
      },
      body: JSON.stringify(taskData)
    });

    expect(response.status).toBe(200);
    const data = await response.json();
    expect(data.title).toBe(TEST_TASK_TITLE);
    expect(data.description).toBe('This is a test task created during integration testing');

    taskId = data.id;
  });

  test('READ TASK TEST - Fetch tasks', async () => {
    const response = await fetch(`${BASE_URL}/api/v1/tasks`, {
      method: 'GET',
      headers: {
        'Cookie': cookies
      }
    });

    expect(response.status).toBe(200);
    const tasks = await response.json();
    expect(Array.isArray(tasks)).toBe(true);

    // Find our test task
    const testTask = tasks.find(task => task.id === taskId);
    expect(testTask).toBeDefined();
    expect(testTask.title).toBe(TEST_TASK_TITLE);
  });

  test('UPDATE TASK TEST - Update task title', async () => {
    const updatedTaskData = {
      title: `${TEST_TASK_TITLE} - Updated`,
      description: 'Updated description',
      completed: true
    };

    const response = await fetch(`${BASE_URL}/api/v1/tasks/${taskId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Cookie': cookies
      },
      body: JSON.stringify(updatedTaskData)
    });

    expect(response.status).toBe(200);
    const data = await response.json();
    expect(data.title).toBe(`${TEST_TASK_TITLE} - Updated`);
    expect(data.completed).toBe(true);
  });

  test('DELETE TASK TEST - Delete task', async () => {
    const response = await fetch(`${BASE_URL}/api/v1/tasks/${taskId}`, {
      method: 'DELETE',
      headers: {
        'Cookie': cookies
      }
    });

    expect(response.status).toBe(200);
    const data = await response.json();
    expect(data.message).toBe('Task deleted successfully');

    // Verify the task is gone by trying to get all tasks again
    const tasksResponse = await fetch(`${BASE_URL}/api/v1/tasks`, {
      method: 'GET',
      headers: {
        'Cookie': cookies
      }
    });

    expect(tasksResponse.status).toBe(200);
    const tasks = await tasksResponse.json();
    expect(Array.isArray(tasks)).toBe(true);

    const deletedTask = tasks.find(task => task.id === taskId);
    expect(deletedTask).toBeUndefined();
  });

  test('LOGOUT TEST - Logout user', async () => {
    const response = await fetch(`${BASE_URL}/api/v1/auth/logout`, {
      method: 'POST',
      headers: {
        'Cookie': cookies
      }
    });

    expect(response.status).toBe(200);
    const data = await response.json();
    expect(data.message).toBe('Logged out successfully');
  });
});

console.log(`Testing API connection to: ${BASE_URL}`);
console.log('Starting integration tests...');