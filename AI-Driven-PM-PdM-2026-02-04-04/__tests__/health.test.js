const request = require('supertest');
const app = require('../src/app');

describe('GET /health', () => {
  it('should return 200 status code', async () => {
    const response = await request(app).get('/health');
    expect(response.status).toBe(200);
  });

  it('should return JSON content type', async () => {
    const response = await request(app).get('/health');
    expect(response.headers['content-type']).toMatch(/json/);
  });

  it('should return status ok in response body', async () => {
    const response = await request(app).get('/health');
    expect(response.body).toHaveProperty('status');
    expect(response.body.status).toBe('ok');
  });

  it('should return exactly the expected structure', async () => {
    const response = await request(app).get('/health');
    expect(response.body).toEqual({
      status: 'ok'
    });
  });

  it('should handle multiple concurrent requests', async () => {
    const requests = Array(10).fill(null).map(() =>
      request(app).get('/health')
    );

    const responses = await Promise.all(requests);

    responses.forEach(response => {
      expect(response.status).toBe(200);
      expect(response.body.status).toBe('ok');
    });
  });
});

describe('Error handling', () => {
  it('should return 404 for non-existent routes', async () => {
    const response = await request(app).get('/nonexistent');
    expect(response.status).toBe(404);
  });
});
