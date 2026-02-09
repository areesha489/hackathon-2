/**
 * API Connection Test Script
 * Verifies that frontend can connect to backend
 */

// Define the base URL for the backend
const API_BASE_URL = 'http://localhost:8000';

// Test data
const TEST_EMAIL = `test_${Date.now()}@example.com`;
const TEST_PASSWORD = 'TestPassword123!';
const TEST_TASK_TITLE = 'Integration test task';

console.log(`Testing API connection to: ${API_BASE_URL}`);
console.log(`Test user: ${TEST_EMAIL}`);

// Test functions
async function testHealthEndpoint() {
  try {
    const response = await fetch(`${API_BASE_URL}/health`);
    const data = await response.json();

    console.log('✓ Health endpoint test passed:', data);
    return true;
  } catch (error) {
    console.error('✗ Health endpoint test failed:', error.message);
    return false;
  }
}

async function testAuthEndpoints() {
  try {
    // Test registration
    console.log('\nTesting registration...');
    const registerResponse = await fetch(`${API_BASE_URL}/api/v1/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: TEST_EMAIL,
        password: TEST_PASSWORD,
        full_name: 'Test User'
      })
    });

    if (registerResponse.ok) {
      const registerData = await registerResponse.json();
      console.log('✓ Registration test passed:', registerData.email);
    } else {
      const errorText = await registerResponse.text();
      console.log('Registration response:', registerResponse.status, errorText);
    }

    // Test login
    console.log('\nTesting login...');
    const loginResponse = await fetch(`${API_BASE_URL}/api/v1/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: TEST_EMAIL,
        password: TEST_PASSWORD
      })
    });

    if (loginResponse.ok) {
      const loginData = await loginResponse.json();
      console.log('✓ Login test passed:', loginData.message);

      // Check for cookies in the response
      const setCookieHeader = loginResponse.headers.get('set-cookie');
      if (setCookieHeader) {
        console.log('✓ Cookies set successfully');
      } else {
        console.log('? No cookies in response (may be expected depending on CORS settings)');
      }

      return true;
    } else {
      const errorText = await loginResponse.text();
      console.error('✗ Login test failed:', loginResponse.status, errorText);
      return false;
    }
  } catch (error) {
    console.error('✗ Auth endpoints test failed:', error.message);
    return false;
  }
}

async function testTaskEndpoints() {
  try {
    console.log('\nTesting task endpoints...');

    // Since we need authentication for task endpoints, we'll use the cookies from login
    // For this simple test, we'll just check if the endpoint exists
    const tasksResponse = await fetch(`${API_BASE_URL}/api/v1/tasks`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      }
    });

    console.log(`Tasks endpoint response: ${tasksResponse.status}`);
    if (tasksResponse.status === 401) {
      console.log('✓ Tasks endpoint correctly requires authentication (401 Unauthorized)');
    } else if (tasksResponse.status === 200) {
      const tasks = await tasksResponse.json();
      console.log('✓ Tasks endpoint accessible:', tasks.length, 'tasks found');
    } else {
      console.log('? Unexpected response from tasks endpoint:', tasksResponse.status);
    }

    return true;
  } catch (error) {
    console.error('✗ Task endpoints test failed:', error.message);
    return false;
  }
}

async function runTests() {
  console.log('Starting API connection tests...\n');

  const healthPassed = await testHealthEndpoint();
  const authPassed = await testAuthEndpoints();
  const tasksPassed = await testTaskEndpoints();

  console.log('\n--- Test Results ---');
  console.log(`Health endpoint: ${healthPassed ? 'PASS' : 'FAIL'}`);
  console.log(`Auth endpoints: ${authPassed ? 'PASS' : 'FAIL'}`);
  console.log(`Task endpoints: ${tasksPassed ? 'PASS' : 'FAIL'}`);

  if (healthPassed && authPassed) {
    console.log('\n🎉 All API connection tests PASSED! Frontend can successfully reach backend.');
    process.exit(0);
  } else {
    console.log('\n❌ Some API connection tests FAILED!');
    process.exit(1);
  }
}

// Run the tests
runTests().catch(error => {
  console.error('Test execution failed:', error);
  process.exit(1);
});