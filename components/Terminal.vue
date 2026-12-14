<script setup lang="ts">
// A real terminal inside a slide.
// With `npm run dev` it connects to your own shell (see vite.config.ts).
// On the built site (GitHub Pages) there is no shell, so it shows a note instead.
import { onBeforeUnmount, onMounted, ref } from 'vue'
import '@xterm/xterm/css/xterm.css'

const props = withDefaults(defineProps<{
  id?: string // windows with the same id share one shell
  cwd?: string // where the shell starts, ~ is your home folder
  height?: string
  fontSize?: number
}>(), {
  id: 'demo',
  cwd: '~/ttm-demo',
  height: '300px',
  fontSize: 16,
})

const el = ref<HTMLElement>()
const state = ref<'connecting' | 'live' | 'offline'>(import.meta.env.DEV ? 'connecting' : 'offline')

let term: any
let fit: any
let ws: WebSocket | undefined
let observer: ResizeObserver | undefined

function sendSize() {
  if (ws?.readyState === WebSocket.OPEN && term)
    ws.send(`\x00resize:${term.cols}x${term.rows}`)
}

onMounted(async () => {
  if (!import.meta.env.DEV || !el.value)
    return

  const { Terminal } = await import('@xterm/xterm')
  const { FitAddon } = await import('@xterm/addon-fit')

  term = new Terminal({
    fontFamily: '"FiraCode Nerd Font", "FiraCode Nerd Font Mono", "Fira Code", monospace',
    fontSize: props.fontSize,
    cursorBlink: true,
    allowProposedApi: true,
    theme: {
      background: '#1e1e2e',
      foreground: '#cdd6f4',
      cursor: '#f5e0dc',
      selectionBackground: '#585b70',
      black: '#45475a',
      red: '#f38ba8',
      green: '#a6e3a1',
      yellow: '#f9e2af',
      blue: '#89b4fa',
      magenta: '#f5c2e7',
      cyan: '#94e2d5',
      white: '#bac2de',
      brightBlack: '#585b70',
      brightRed: '#f38ba8',
      brightGreen: '#a6e3a1',
      brightYellow: '#f9e2af',
      brightBlue: '#89b4fa',
      brightMagenta: '#f5c2e7',
      brightCyan: '#94e2d5',
      brightWhite: '#a6adc8',
    },
  })
  fit = new FitAddon()
  term.loadAddon(fit)
  term.open(el.value)
  fit.fit()

  const scheme = location.protocol === 'https:' ? 'wss' : 'ws'
  const query = new URLSearchParams({ id: props.id, cwd: props.cwd })
  ws = new WebSocket(`${scheme}://${location.host}/__ttm_terminal?${query}`)
  ws.onopen = () => {
    state.value = 'live'
    sendSize()
  }
  ws.onmessage = e => term.write(e.data)
  ws.onclose = () => {
    if (state.value === 'live')
      term.write('\r\n\x1B[2m[shell closed, reload the slide for a new one]\x1B[0m\r\n')
    else
      state.value = 'offline'
  }

  term.onData((data: string) => {
    if (ws?.readyState === WebSocket.OPEN)
      ws.send(data)
  })
  // The window you type in decides the size of the shared shell.
  term.textarea?.addEventListener('focus', () => {
    fit.fit()
    sendSize()
  })

  observer = new ResizeObserver(() => {
    fit.fit()
    sendSize()
  })
  observer.observe(el.value)
})

onBeforeUnmount(() => {
  observer?.disconnect()
  ws?.close()
  term?.dispose()
})
</script>

<template>
  <div class="ttm-terminal" :style="{ height }">
    <div class="ttm-terminal__bar">
      <span class="dot red" /><span class="dot yellow" /><span class="dot green" />
      <span class="ttm-terminal__title">{{ state === 'live' ? `zsh · ${cwd}` : 'terminal' }}</span>
    </div>
    <div v-show="state !== 'offline'" ref="el" class="ttm-terminal__screen" />
    <div v-if="state === 'offline'" class="ttm-terminal__offline">
      <div>The live terminal runs when you present locally</div>
      <code>npm install &amp;&amp; npm run dev</code>
    </div>
  </div>
</template>

<style scoped>
.ttm-terminal {
  display: flex;
  flex-direction: column;
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid #45475a;
  background: #1e1e2e;
  text-align: left;
}
.ttm-terminal__bar {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  background: #181825;
}
.dot { width: 11px; height: 11px; border-radius: 50%; display: inline-block; }
.red { background: #ff5f57; }
.yellow { background: #febc2e; }
.green { background: #28c840; }
.ttm-terminal__title {
  flex: 1;
  text-align: center;
  font-family: 'Fira Code', monospace;
  font-size: 12px;
  color: #7f849c;
  margin-right: 50px;
}
.ttm-terminal__screen {
  flex: 1;
  min-height: 0;
  padding: 6px 8px;
}
.ttm-terminal__offline {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: #a6adc8;
  font-size: 15px;
}
.ttm-terminal__offline code {
  color: #a6e3a1;
  background: #313244;
  padding: 4px 10px;
  border-radius: 6px;
}
</style>
