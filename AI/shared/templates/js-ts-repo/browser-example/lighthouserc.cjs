module.exports = {
  ci: {
    collect: {
      startServerCommand: 'node server.mjs',
      startServerReadyPattern: 'Listening on',
      url: ['http://127.0.0.1:4175/'],
      numberOfRuns: 3,
    },
    assert: {
      assertions: { 'largest-contentful-paint': ['warn', { maxNumericValue: 2500 }] },
    },
    upload: {
      target: 'filesystem',
      outputDir: './lighthouse-results',
    },
  },
};
