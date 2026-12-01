import { http, HttpResponse } from 'msw';

export const contactHandlers = [
  http.post('/api/contact', async ({ request }) => {
    const { email } = await request.json();
    if (email === 'error@example.invalid') {
      return HttpResponse.json({ message: 'Service unavailable' }, { status: 503 });
    }
    return HttpResponse.json({ sent: true }, { status: 201 });
  }),
];
