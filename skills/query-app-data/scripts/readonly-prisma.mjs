const BLOCKED_DELEGATE_METHODS = new Set([
  "aggregateRaw",
  "create",
  "createMany",
  "createManyAndReturn",
  "delete",
  "deleteMany",
  "findRaw",
  "update",
  "updateMany",
  "updateManyAndReturn",
  "upsert",
]);

const READ_ONLY_TRANSACTION_PROVIDERS = new Set([
  "postgresql",
  "cockroachdb",
]);

function fail(message) {
  throw new Error(`[readonly-prisma] ${message}`);
}

function wrapDelegate(delegate, label) {
  return new Proxy(delegate, {
    get(target, property, receiver) {
      if (typeof property === "string" && BLOCKED_DELEGATE_METHODS.has(property)) {
        return () => fail(`${label}.${property} is blocked`);
      }

      const value = Reflect.get(target, property, receiver);
      return typeof value === "function" ? value.bind(target) : value;
    },
  });
}

function createReadOnlyClient(client) {
  const delegateCache = new Map();

  return new Proxy(client, {
    get(target, property, receiver) {
      if (typeof property === "string" && property.startsWith("$")) {
        return () => fail(`${property} is blocked`);
      }

      const value = Reflect.get(target, property, receiver);
      if (
        typeof property === "string" &&
        !property.startsWith("$") &&
        value !== null &&
        typeof value === "object"
      ) {
        if (!delegateCache.has(property)) {
          delegateCache.set(property, wrapDelegate(value, property));
        }
        return delegateCache.get(property);
      }

      return typeof value === "function" ? value.bind(target) : value;
    },
  });
}

/**
 * Run analysis through a Prisma client that blocks known write operations.
 * PostgreSQL and CockroachDB additionally receive SET TRANSACTION READ ONLY.
 */
export async function withReadOnlyPrisma(
  client,
  { provider, transactionOptions } = {},
  work,
) {
  if (!client || typeof client.$transaction !== "function") {
    fail("expected an initialized Prisma client");
  }
  if (typeof work !== "function") {
    fail("expected an analysis callback");
  }

  const normalizedProvider = String(provider ?? "").toLowerCase();
  const databaseEnforced = READ_ONLY_TRANSACTION_PROVIDERS.has(normalizedProvider);

  return client.$transaction(
    async (transactionClient) => {
      if (databaseEnforced) {
        await transactionClient.$executeRawUnsafe("SET TRANSACTION READ ONLY");
      }

      const readOnlyClient = createReadOnlyClient(transactionClient);
      return work(readOnlyClient);
    },
    transactionOptions,
  );
}
