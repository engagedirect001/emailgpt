import { pool } from './index';
import fs from 'fs';
import path from 'path';

async function migrate() {
  console.log('Running migrations...');
  
  const sqlDir = path.join(__dirname, '../../sql');
  const files = fs.readdirSync(sqlDir).filter(f => f.endsWith('.sql')).sort();
  
  for (const file of files) {
    console.log(`Executing ${file}...`);
    const sql = fs.readFileSync(path.join(sqlDir, file), 'utf8');
    await pool.query(sql);
    console.log(`${file} completed`);
  }
  
  console.log('Migrations complete');
  await pool.end();
}

migrate().catch(err => {
  console.error('Migration failed:', err);
  process.exit(1);
});
