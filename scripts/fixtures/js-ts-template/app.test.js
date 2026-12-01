import assert from 'node:assert/strict';
import test from 'node:test';
import { greeting } from './app.js';

test('greets the visitor', () => {
  assert.equal(greeting('visitor'), 'Hello, visitor!');
});
