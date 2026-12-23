'use strict'
// A deterministic JS harness, with synthetic DOM, clock and WebKit messages.
// Only the fixed in-tree diagnostic and the reviewed reference bytes run here.
const assert = require('node:assert/strict')
const { readFileSync } = require('node:fs')
const { createHash } = require('node:crypto')
const { join } = require('node:path')
const vm = require('node:vm')

const window = new EventTarget()
const elements = Object.fromEntries(['pulse', 'event', 'seats', 'mode', 'result'].map(id => [id, new EventTarget()]))
elements.seats.children = Array.from({ length: 4 }, () => ({
  lastElementChild: {}, toggleAttribute() {}
}))
const document = Object.assign(new EventTarget(), {
  getElementById: id => elements[id],
  getAnimations: () => []
})
let time = 0
const messages = []
window.webkit = { messageHandlers: { consoleHost: { postMessage: message => messages.push(message) } } }
const context = vm.createContext({
  window, document, navigator: {}, Event, DOMException, setTimeout, clearTimeout,
  performance: { now: () => time }, requestAnimationFrame: () => 1, cancelAnimationFrame() {},
  MutationObserver: class {}, PageTransitionEvent: class extends Event {
    constructor(type, options) { super(type); this.persisted = options.persisted }
  }
})
const execute = code => vm.runInContext(code, context, { timeout: 1500 })
const reference = process.argv[2] === '--reference'
if (reference) {
  const data = readFileSync(0)
  assert.equal(createHash('sha256').update(data).digest('hex'),
    'b45710bbca1be996ed27877e92417bf91fb98b3b1b852e4aba6ea725240c6769')
  const options = { id: 'example.bench', maxPlayers: 4, frames: Array(4).fill(null),
    maxRumbleTime: 5000, switchRumbleMagnitudes: [], managed: true }
  execute(data.toString().replace('__TELEOS_OPTIONS__', JSON.stringify(options)))
}
const diagnostic = readFileSync(join(__dirname, '../contract/fixtures/Bench/site/bench.js'))
assert.equal(createHash('sha256').update(diagnostic).digest('hex'),
  '9ef58f579931113998e9095c215089cb9eb35e08e02dc1b39ca8b1ac1a6c07e8')
execute(diagnostic.toString())
assert.equal(elements.result.textContent, reference ? 'Bridge checks passed' : 'Local page only · host checks skipped')
elements.pulse.dispatchEvent(new Event('click'))
assert.equal(elements.event.value, 'Pulse 1')
window.dispatchEvent(Object.assign(new Event('keydown'), { key: 'Enter', repeat: false }))
assert.equal(elements.event.value, 'Pulse 2')
console.log('Diagnostic JS simulation passed · click and Return produced two pulses')

if (reference) {
  const host = window.__teleos
  const api = window.TeleOS
  assert.deepEqual(messages, ['players:2', 'players:4'])
  assert.ok(Object.isFrozen(api))
  const frame = n => ({ id: 'Test', index: 2, axes: [0, 0, 0, 0],
    buttons: [n, ...Array(15).fill(0)], switchLayout: false })
  const events = []
  for (const type of ['gamepadconnected', 'gamepaddisconnected', 'blur', 'teleos:suspend',
    'focus', 'teleos:resume', 'teleos:close', 'pagehide']) {
    window.addEventListener(type, event => events.push([type, event.persisted]))
  }
  host.inputAt(2, frame(0))
  assert.equal(api.pollGamepads()[2].buttons.length, 17)
  assert.equal(api.getRumbleCapabilities(2), null)
  assert.ok(Object.isFrozen(api.pollGamepads()[2].axes))
  for (const delay of [80, 81]) {
    host.inputAt(2, frame(1))
    host.inputAt(2, frame(0))
    time += delay
    assert.equal(context.navigator.getGamepads()[2].buttons[0].pressed, false)
    assert.equal(api.pollGamepads()[2].buttons[0].pressed, delay <= 80)
    assert.equal(api.pollGamepads()[2].buttons[0].pressed, false)
  }
  api.setPlayerCount(2)
  assert.equal(api.pollGamepads()[2], null)
  assert.equal(api.setPlayerCount(1.5), false)
  const before = context.performance.now()
  host.suspend()
  host.suspend()
  time += 550
  assert.equal(context.performance.now(), before)
  assert.equal(api.suspended, true)
  host.resume(Array(4).fill(null))
  assert.equal(elements.event.value, 'teleos:resume')
  assert.equal(context.performance.now(), before)
  elements.pulse.dispatchEvent(new Event('click'))
  assert.equal(elements.event.value, 'Pulse 3')
  host.close()
  assert.deepEqual(events.map(e => e[0]), ['gamepadconnected', 'gamepaddisconnected', 'blur',
    'teleos:suspend', 'focus', 'teleos:resume', 'teleos:close', 'pagehide'])
  assert.equal(events.at(-1)[1], false)
  console.log('Pinned bridge JS passed · four seats, 80 ms tap limit, managed clock and lifecycle order')
}
console.log('Synthetic JS only · no desktop, WebKit, physical device or native parity result')
