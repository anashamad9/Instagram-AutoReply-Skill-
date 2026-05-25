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

function logHelp() {
  console.log('Instagram AutoReply Skill CLI');
  console.log('');
  console.log('Usage:');
  console.log('  instagram-autoreply-skill install');
  console.log('  instagram-autoreply-skill uninstall');
  console.log('  instagram-autoreply-skill validate');
  console.log('  instagram-autoreply-skill help');
}

function ensureDirectory(dirPath) {
  fs.mkdirSync(dirPath, { recursive: true });
}

function copyRecursive(src, dest) {
  const stat = fs.statSync(src);

  if (stat.isDirectory()) {
    ensureDirectory(dest);
    const entries = fs.readdirSync(src);
    entries.forEach((entry) => {
      copyRecursive(path.join(src, entry), path.join(dest, entry));
    });
    return;
  }

  fs.copyFileSync(src, dest);
}

function removeRecursiveSafe(targetDir) {
  fs.rmSync(targetDir, { recursive: true, force: true });
}

function getTargets(cwd) {
  return {
    '1': path.join(os.homedir(), '.agents', 'skills', SKILL_NAME),
    '2': path.join(cwd, '.agents', 'skills', SKILL_NAME),
    '3': path.join(os.homedir(), '.claude', 'skills', SKILL_NAME)
  };
}

function parseFrontmatter(text) {
  const lines = text.split(/\r?\n/);
  if (lines[0] !== '---') return null;

  const endIndex = lines.indexOf('---', 1);
  if (endIndex === -1) return null;

  const raw = lines.slice(1, endIndex);
  const fields = {};
  raw.forEach((line) => {
    const idx = line.indexOf(':');
    if (idx > -1) {
      const key = line.slice(0, idx).trim();
      const value = line.slice(idx + 1).trim();
      fields[key] = value;
    }
  });

  return fields;
}

function validateStructure(rootDir) {
  const errors = [];
  const skillDir = path.join(rootDir, 'skills', SKILL_NAME);
  const skillFile = path.join(skillDir, 'SKILL.md');

  if (!fs.existsSync(skillFile)) {
    errors.push('Missing SKILL.md');
  } else {
    const content = fs.readFileSync(skillFile, 'utf8');
    const frontmatter = parseFrontmatter(content);
    if (!frontmatter) {
      errors.push('SKILL.md is missing valid YAML frontmatter');
    } else {
      if (!frontmatter.name) errors.push('Frontmatter missing "name"');
      if (!frontmatter.description) errors.push('Frontmatter missing "description"');
    }
  }

  const requiredRefs = [
    'instagram-api-guide.md',
    'keyword-matching-patterns.md',
    'reply-templates-guide.md',
    'automation-platforms.md',
    'rate-limits-safety.md',
    'compliance-guide.md'
  ];

  requiredRefs.forEach((ref) => {
    const refPath = path.join(skillDir, 'references', ref);
    if (!fs.existsSync(refPath)) {
      errors.push(`Missing reference file: ${ref}`);
    }
  });

  const requiredScripts = [
    'generate_reply_config.py',
    'validate_skill_structure.py',
    'test_keyword_matcher.py'
  ];

  requiredScripts.forEach((script) => {
    const scriptPath = path.join(skillDir, 'scripts', script);
    if (!fs.existsSync(scriptPath)) {
      errors.push(`Missing script file: ${script}`);
    }
  });

  return errors;
}

async function handleInstall() {
  const cwd = process.cwd();
  const sourceSkillDir = path.join(__dirname, 'skills', SKILL_NAME);

  if (!fs.existsSync(sourceSkillDir)) {
    console.error('Error: Source skill folder not found:');
    console.error(`  ${sourceSkillDir}`);
    process.exit(1);
  }

  const targets = getTargets(cwd);
  const rl = createInterface();

  try {
    console.log('Select install target:');
    console.log(`  1) Codex user skills (global, all repos on this machine): ${targets['1']}`);
    console.log(`  2) Codex repo skills (current repo only): ${targets['2']}`);
    console.log(`  3) Claude local skills (global for Claude on this machine): ${targets['3']}`);
    console.log('  4) Custom path (you choose exact folder)');

    let choice = await ask(rl, 'Enter option (1-4): ');
    while (!['1', '2', '3', '4'].includes(choice)) {
      choice = await ask(rl, 'Invalid choice. Enter 1, 2, 3, or 4: ');
    }

    let destination;
    if (choice === '4') {
      const custom = await ask(rl, 'Enter full destination path for Instagram-AutoReply-Skill: ');
      if (!custom) {
        console.error('Error: Custom path cannot be empty.');
        process.exit(1);
      }
      destination = path.resolve(custom);
    } else {
      destination = targets[choice];
    }

    if (fs.existsSync(destination)) {
      const overwrite = await ask(rl, `Target exists at ${destination}. Overwrite? (y/N): `);
      if (!/^y(es)?$/i.test(overwrite)) {
        console.log('Installation cancelled.');
        return;
      }
      removeRecursiveSafe(destination);
    }

    ensureDirectory(path.dirname(destination));
    copyRecursive(sourceSkillDir, destination);

    console.log('');
    console.log('Install complete.');
    console.log(`Skill copied to: ${destination}`);
    console.log('');
    console.log('Next steps:');
    console.log('- Start your agent session where skills are enabled.');
    console.log('- Ask Claude or Codex to set up Instagram auto-comment replies.');
    console.log('');
    console.log('Example prompts:');
    console.log('  "Set up auto replies on my Instagram when someone comments PRICE"');
    console.log('  "Create keyword-triggered DM replies for my Instagram account"');
    console.log('  "Build an Instagram comment bot that replies to keywords with random responses"');
  } catch (error) {
    console.error('Installation failed:', error.message);
    process.exitCode = 1;
  } finally {
    rl.close();
  }
}

async function handleUninstall() {
  const uninstallModulePath = path.join(__dirname, 'uninstall.js');
  if (!fs.existsSync(uninstallModulePath)) {
    console.error('Error: uninstall.js not found.');
    process.exit(1);
  }

  const uninstall = require(uninstallModulePath);
  await uninstall.runUninstall();
}

function handleValidate() {
  const errors = validateStructure(__dirname);

  if (errors.length === 0) {
    console.log('Validation passed: required skill files are present.');
    return;
  }

  console.log('Validation failed with the following issues:');
  errors.forEach((err) => console.log(`- ${err}`));
  process.exitCode = 1;
}

async function main() {
  const command = (process.argv[2] || 'help').toLowerCase();

  if (command === 'help') {
    logHelp();
    return;
  }

  if (command === 'install') {
    await handleInstall();
    return;
  }

  if (command === 'uninstall') {
    await handleUninstall();
    return;
  }

  if (command === 'validate') {
    handleValidate();
    return;
  }

  console.error(`Unknown command: ${command}`);
  logHelp();
  process.exitCode = 1;
}

if (require.main === module) {
  main().catch((error) => {
    console.error('Unexpected error:', error.message);
    process.exit(1);
  });
}
