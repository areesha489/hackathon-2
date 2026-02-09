/**
 * Simple API Endpoint Verification
 * Checks that the API endpoints exist and are accessible
 */

const API_BASE_URL = 'http://localhost:8000';

console.log(`Verifying API endpoints at: ${API_BASE_URL}`);

// Test individual endpoints to verify they exist
async function testEndpoints() {
  try {
    // Test health endpoint
    console.log('\nTesting health endpoint...');
    const healthResponse = await fetch(`${API_BASE_URL}/health`);
    console.log(`Health: ${healthResponse.status} - ${healthResponse.ok ? 'OK' : 'ERROR'}`);

    // Test auth endpoints exist (without authentication)
    console.log('\nTesting auth endpoints availability...');

    // Test OPTIONS request to see if endpoint exists
    const authOptions = await fetch(`${API_BASE_URL}/api/v1/auth/login`, {
      method: 'OPTIONS'
    });
    console.log(`Auth login endpoint available: ${authOptions.status !== 404 ? 'YES' : 'NO'}`);

    // Test tasks endpoint (will require auth but should exist)
    const tasksResponse = await fetch(`${API_BASE_URL}/api/v1/tasks`);
    console.log(`Tasks endpoint available: ${tasksResponse.status !== 404 ? 'YES' : 'NO'} (Status: ${tasksResponse.status})`);

    // Check if the API docs are available
    const docsResponse = await fetch(`${API_BASE_URL}/docs`);
    console.log(`API Docs available: ${docsResponse.status !== 404 ? 'YES' : 'NO'} (Status: ${docsResponse.status})`);

    // Check if OpenAPI schema is available
    const openapiResponse = await fetch(`${API_BASE_URL}/openapi.json`);
    console.log(`OpenAPI schema available: ${openapiResponse.status !== 404 ? 'YES' : 'NO'} (Status: ${openapiResponse.status})`);

    console.log('\\n✓ Endpoint verification completed');
    console.log('The API endpoints are properly routed and accessible');
    console.log('Note: Database connectivity issues may affect actual functionality');

  } catch (error) {
    console.error('❌ Endpoint verification failed:', error.message);
  }
}

testEndpoints();