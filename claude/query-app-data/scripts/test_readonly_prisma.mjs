import assert from "node:assert/strict";
import { withReadOnlyPrisma } from "./readonly-prisma.mjs";

const transactionClient = {
  $executeRawUnsafe: async () => undefined,
  $queryRaw: async () => ["unsafe"],
  user: {
    findMany: async () => ["safe"],
    aggregateRaw: async () => ["unsafe"],
  },
};
const client = {
  $transaction: async (work) => work(transactionClient),
};

await withReadOnlyPrisma(client, { provider: "postgresql" }, async (db) => {
  assert.deepEqual(await db.user.findMany(), ["safe"]);
  assert.throws(() => db.$queryRaw`SELECT pg_terminate_backend(${123})`, /blocked/);
  assert.throws(
    () => db.user.aggregateRaw({ pipeline: [{ $merge: "target" }] }),
    /blocked/,
  );
  assert.throws(() => db.$extends({}).user.create({ data: {} }), /blocked/);
});
