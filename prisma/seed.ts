import { PrismaClient } from '@prisma/client';
import bcrypt from 'bcryptjs';
import { archiveDate } from '../src/lib/templates';

const prisma = new PrismaClient();

/** Backfill letterDate for pre-existing docs: derive from stored form data,
 *  fall back to createdAt. Idempotent — only touches rows where it's null. */
async function backfillLetterDate() {
  const docs = await prisma.document.findMany({
    where: { letterDate: null },
    select: { id: true, contentHtml: true, createdAt: true },
  });
  for (const d of docs) {
    let data: Record<string, string> = {};
    try { data = JSON.parse(d.contentHtml); } catch { /* keep {} */ }
    await prisma.document.update({
      where: { id: d.id },
      data: { letterDate: archiveDate(data) ?? d.createdAt },
    });
  }
  if (docs.length) console.log(`Backfilled letterDate on ${docs.length} document(s)`);
}

async function main() {
  const username = process.env.ADMIN_USERNAME ?? 'admin';
  // ponytail: dev default passes the 12-char check; production MUST set ADMIN_PASSWORD to a real secret.
  const password = process.env.ADMIN_PASSWORD ?? 'changeme_dev1';
  const name = process.env.ADMIN_NAME ?? 'Administrator PDL FORM';

  if (password.length < 12) {
    throw new Error('ADMIN_PASSWORD must be at least 12 characters');
  }

  const passwordHash = await bcrypt.hash(password, 10);

  await prisma.user.upsert({
    where: { username },
    update: {
      passwordHash,
      name,
    },
    create: {
      username,
      passwordHash,
      name,
    },
  });

  console.log(`Seeded admin user: ${username}`);

  await backfillLetterDate();
}

main()
  .catch(console.error)
  .finally(() => prisma.$disconnect());
