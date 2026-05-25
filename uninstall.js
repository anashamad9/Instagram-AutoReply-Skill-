#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const os = require('os');
const readline = require('readline');

const SKILL_NAME = 'Instagram-AutoReply-Skill';

function createInterface() {
  return readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });
}

function ask(rl, question) {
  return new Promise((resolve) => {
    rl.question(question, (answer) => resolve(answer.trim()));
  });
}

function getTargets(cwd) {
  return {
    '1': path.join(os.homedir(), '.agents', 'skills', SKILL_NAME),
    '2': path.join(cwd, '.agents', 'skills', SKILL_NAME),
    '3': path.join(os.homedir(), '.claude', 'skills', SKILL_NAME)
  };
}

function isSafeSkillPath(targetPath) {
  const normalized = path.resolve(targetPath);
  const base = path.basename(normalized);
  if (base !== SKILL_NAME) return false;

  const parent = path.dirname(normalized);
  const allowedParents = [
    path.join(os.homedir(), '.agents', 'skills'),
    path.join(os.homedir(), '.claude', 'skills'),
    path.join(process.cwd(), '.agents', 'skills')
  ].map((p) => path.resolve(p));

  if (allowedParents.includes(parent)) return true;

  return normalized.includes(path.sep + '.agents' + path.sep + 'skills' + path.sep) ||
    normalized.includes(path.sep + '.claude' + path.sep + 'skills' + path.sep);
}

async function runUninstall() {
  const cwd = process.cwd();
  const targets = getTargets(cwd);
  const rl = createInterface();

  try {
    console.log('Select uninstall target:');
    console.log(`  1) Codex user skills (global, all repos on this machine): ${targets['1']}`);
    console.log(`  2) Codex repo skills (current repo only): ${targets['2']}`);
    console.log(`  3) Claude local skills (global for Claude on this machine): ${targets['3']}`);
    console.log('  4) Custom path (you choose exact folder)');

    let choice = await ask(rl, 'Enter option (1-4): ');
    while (!['1', '2', '3', '4'].includes(choice)) {
      choice = await ask(rl, 'Invalid choice. Enter 1, 2, 3, or 4: ');
    }

    let target;
    if (choice === '4') {
      const custom = await ask(rl, 'Enter full path to Instagram-AutoReply-Skill folder: ');
      if (!custom) {
        console.error('Error: Custom path cannot be empty.');
        process.exit(1);
      }
      target = path.resolve(custom);
    } else {
      target = targets[choice];
    }

    if (!fs.existsSync(target)) {
      console.log(`No folder found at ${target}. Nothing to remove.`);
      return;
    }

    if (!isSafeSkillPath(target)) {
      console.error('Refusing to delete path that does not appear to be a safe skill target.');
      console.error(`Path: ${target}`);
      process.exit(1);
    }

    if (path.basename(target) !== SKILL_NAME) {
      console.error('Refusing to delete. Target folder name must be Instagram-AutoReply-Skill.');
      process.exit(1);
    }

    const confirm = await ask(rl, `Type DELETE to remove ${target}: `);
    if (confirm !== 'DELETE') {
      console.log('Uninstall cancelled.');
      return;
    }

    fs.rmSync(target, { recursive: true, force: false });

    console.log('Uninstall complete.');
    console.log(`Removed: ${target}`);
  } catch (error) {
    console.error('Uninstall failed:', error.message);
    process.exitCode = 1;
  } finally {
    rl.close();
  }
}

if (require.main === module) {
  runUninstall().catch((error) => {
    console.error('Unexpected error:', error.message);
    process.exit(1);
  });
}

module.exports = {
  runUninstall
};
