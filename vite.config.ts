import fs from 'node:fs'
import os from 'node:os'
import type { IncomingMessage } from 'node:http'
import { defineConfig, type Plugin } from 'vite'

// A real shell inside the slides, for `npm run dev` only.
//
// The <Terminal> component opens a WebSocket to /__ttm_terminal on the Slidev dev server.
// This plugin answers it with a login shell (node-pty), running as you, on your machine.
// It is never part of `npm run build`, so the GitHub Pages site has no shell behind it.
//
// Safety: only connections from this machine (127.0.0.1 / ::1) whose page is served by this
// same dev server are accepted. Don't start the deck with `slidev --remote` if you don't want
// the terminal reachable from other devices (it is refused anyway by the loopback check).

const PATH = '/__ttm_terminal'
const MAX_BUFFER = 200_000 // characters of scrollback replayed to a window that joins late

type Session = {
  pty: any
  clients: Set<any>
  buffer: string
}

function isLoopback(req: IncomingMessage) {
  const remote = req.socket.remoteAddress ?? ''
  return remote === '127.0.0.1' || remote === '::1' || remote === '::ffff:127.0.0.1'
}

function isSameOrigin(req: IncomingMessage) {
  try {
    return new URL(req.headers.origin ?? '').host === req.headers.host
  }
  catch {
    return false
  }
}

function localTerminal(): Plugin {
  return {
    name: 'ttm-local-terminal',
    apply: 'serve',
    async configureServer(server) {
      let spawn: any
      let WebSocketServer: any
      try {
        const pty: any = await import('node-pty')
        spawn = pty.spawn ?? pty.default?.spawn
        WebSocketServer = (await import('ws')).WebSocketServer
      }
      catch {
        server.config.logger.warn('[terminal] node-pty is not installed, so the live terminal is off. Run npm install.')
        return
      }

      const wss = new WebSocketServer({ noServer: true })
      // One shell per terminal id, shared by every window that shows it
      // (the audience tab and the presenter view type into the same shell).
      const sessions = new Map<string, Session>()

      function start(id: string, cwd: string): Session {
        const shell = process.env.SHELL || (process.platform === 'win32' ? 'powershell.exe' : '/bin/zsh')
        const pty = spawn(shell, process.platform === 'win32' ? [] : ['-l'], {
          name: 'xterm-256color',
          cols: 100,
          rows: 24,
          cwd,
          env: { ...process.env, TERM: 'xterm-256color', COLORTERM: 'truecolor' },
        })
        const session: Session = { pty, clients: new Set(), buffer: '' }
        pty.onData((data: string) => {
          session.buffer = (session.buffer + data).slice(-MAX_BUFFER)
          for (const ws of session.clients) {
            if (ws.readyState === 1)
              ws.send(data)
          }
        })
        pty.onExit(() => {
          sessions.delete(id)
          for (const ws of session.clients) ws.close()
        })
        sessions.set(id, session)
        return session
      }

      server.httpServer?.on('upgrade', (req, socket, head) => {
        const url = new URL(req.url ?? '', 'http://localhost')
        if (url.pathname !== PATH)
          return
        if (!isLoopback(req) || !isSameOrigin(req)) {
          socket.destroy()
          return
        }

        wss.handleUpgrade(req, socket, head, (ws: any) => {
          const id = url.searchParams.get('id') || 'default'
          const home = os.homedir()
          const wanted = (url.searchParams.get('cwd') || '').replace(/^~(?=$|\/)/, home)
          const cwd = wanted && fs.existsSync(wanted) ? wanted : home

          const session = sessions.get(id) ?? start(id, cwd)
          session.clients.add(ws)
          if (session.buffer)
            ws.send(session.buffer)

          ws.on('message', (raw: Buffer) => {
            const msg = raw.toString()
            if (msg.startsWith('\x00resize:')) {
              const [cols, rows] = msg.slice(8).split('x').map(Number)
              if (cols > 0 && rows > 0)
                session.pty.resize(cols, rows)
            }
            else {
              session.pty.write(msg)
            }
          })
          ws.on('close', () => session.clients.delete(ws))
        })
      })

      server.httpServer?.on('close', () => {
        for (const s of sessions.values()) s.pty.kill()
      })
    },
  }
}

export default defineConfig({
  plugins: [localTerminal()],
})
