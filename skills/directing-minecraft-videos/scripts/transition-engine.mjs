/**
 * skills/directing-minecraft-videos/scripts/transition-engine.mjs
 * ==============================================================================
 * Node.js ESM bridge to the Python/FFmpeg Transition Engine for YouTube Shorts.
 * Supports: cut, fade, wipeleft, wiperight, zoomin, glitch.
 * Output: 1080x1920 (9:16 vertical), 30/60 fps, -14 LUFS, upper-third subtitles.
 * ==============================================================================
 */

import { spawn } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '../../..');
const PY_SCRIPT = path.join(ROOT_DIR, 'scripts', 'transition_engine.py');

/**
 * Execute the transition engine CLI via child_process.
 */
export function runTransitionEngine(args = []) {
  return new Promise((resolve, reject) => {
    const pythonExe = process.platform === 'win32' ? 'python' : 'python3';
    const proc = spawn(pythonExe, [PY_SCRIPT, ...args], {
      cwd: ROOT_DIR,
      stdio: ['ignore', 'pipe', 'pipe'],
      env: { ...process.env },
    });

    let stdout = '';
    let stderr = '';

    proc.stdout.on('data', (d) => { stdout += d.toString(); });
    proc.stderr.on('data', (d) => { stderr += d.toString(); });

    proc.on('close', (code) => {
      if (code === 0) {
        resolve({ stdout, stderr, code });
      } else {
        reject(new Error(`Transition engine exited with code ${code}: ${stderr || stdout}`));
      }
    });
  });
}

/**
 * Render transition test video.
 */
export async function renderTransitionTest(options = {}) {
  const transitions = options.transitions || 'cut,fade,wipeleft,wiperight,zoomin,glitch';
  const output = options.output || 'output/transition_test.mp4';
  const fps = options.fps || 60;

  const res = await runTransitionEngine([
    'test',
    '--transitions', transitions,
    '--output', output,
    '--fps', String(fps)
  ]);
  return res;
}

/**
 * Generate kinetic subtitles in ASS format.
 */
export async function generateKineticSubtitles(text, duration = 5.0, outputPath = 'output/subtitles.ass') {
  const res = await runTransitionEngine([
    'subtitles',
    '--text', text,
    '--duration', String(duration),
    '--output', outputPath
  ]);
  return res;
}

export default {
  runTransitionEngine,
  renderTransitionTest,
  generateKineticSubtitles,
};
