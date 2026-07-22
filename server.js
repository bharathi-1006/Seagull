const http = require('http');
const fs = require('fs/promises');
const path = require('path');
const crypto = require('crypto');
require('dotenv').config();
const { MongoClient } = require('mongodb');

const ROOT = __dirname;
const DATA_DIR = path.join(ROOT, 'data');
const PORT = Number(process.env.PORT || 3000);
const MONGODB_URI = process.env.MONGODB_URI;
const DB_NAME = process.env.DB_NAME || 'seagull_school';
const ADMIN_USER = process.env.ADMIN_USER || 'admin';
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'admin123';
const ADMIN_TOKEN = process.env.ADMIN_TOKEN || crypto.createHash('sha256').update(`${ADMIN_USER}:${ADMIN_PASSWORD}`).digest('hex');
let mongoClient;
let mongoDb;

const defaults = {
  gallery: [
    { id: 1, url: 'images/imge1.webp', category: 'therapy', title: 'Occupational Therapy', description: 'Students engaging in fine motor skill exercises.' },
    { id: 2, url: 'images/2.webp', category: 'campus', title: 'Sensory Garden', description: 'Our new sensory garden designed for relaxation and exploration.' },
    { id: 3, url: 'images/3.webp', category: 'celebrations', title: 'Annual Sports Day', description: 'Celebrating achievements on our annual sports day.' }
  ],
  events: [
    { id: 1, image: 'images/3.webp', date: 'August 15, 2026', title: 'Annual Sports Meet', location: 'Main Campus Ground', description: 'A day filled with fun, adaptive sports, and celebration of physical development.' },
    { id: 2, image: 'images/6.webp', date: 'September 10, 2026', title: 'Autism Awareness Walk', location: 'City Central Park', description: 'Join our students, staff, and the local community as we walk to spread awareness.' }
  ],
  messages: []
};

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webp': 'image/webp',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon'
};

async function ensureStore(name) {
  const collection = await getCollection(name);
  const count = await collection.estimatedDocumentCount();

  if (count === 0) {
    const seedData = await readSeedData(name);
    if (seedData.length > 0) {
      await collection.insertMany(seedData);
    }
  }

  return collection;
}

async function readStore(name) {
  const collection = await ensureStore(name);
  const items = await collection.find({}).toArray();
  return items.map(toApiItem);
}

async function writeStore(name, data) {
  const collection = await getCollection(name);
  await collection.deleteMany({});
  if (data.length > 0) {
    await collection.insertMany(data);
  }
}

async function connectDb() {
  if (!MONGODB_URI) {
    throw new Error('MONGODB_URI is missing. Add it to D:\\Downloads\\Seagull\\.env');
  }

  if (!mongoClient) {
    mongoClient = new MongoClient(MONGODB_URI);
    await mongoClient.connect();
    mongoDb = mongoClient.db(DB_NAME);
    await Promise.all([
      mongoDb.collection('gallery').createIndex({ id: 1 }, { unique: true }),
      mongoDb.collection('events').createIndex({ id: 1 }, { unique: true }),
      mongoDb.collection('messages').createIndex({ id: 1 }, { unique: true })
    ]);
  }

  return mongoDb;
}

async function getCollection(name) {
  const db = await connectDb();
  return db.collection(name);
}

async function readSeedData(name) {
  const file = path.join(DATA_DIR, `${name}.json`);
  try {
    const raw = await fs.readFile(file, 'utf8');
    const data = JSON.parse(raw || '[]');
    return Array.isArray(data) ? data : [];
  } catch {
    return defaults[name] || [];
  }
}

function toApiItem(item) {
  const { _id, ...apiItem } = item;
  return apiItem;
}

function sendJson(res, status, data) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(data));
}

function sendError(res, status, message) {
  sendJson(res, status, { error: message });
}

function isAuthorized(req) {
  const header = req.headers.authorization || '';
  return header === `Bearer ${ADMIN_TOKEN}`;
}

async function readBody(req) {
  let body = '';
  for await (const chunk of req) {
    body += chunk;
    if (body.length > 8 * 1024 * 1024) {
      throw new Error('Request body is too large');
    }
  }
  return body ? JSON.parse(body) : {};
}

function normalizeId(id) {
  const parsed = Number(id);
  return Number.isFinite(parsed) ? parsed : id;
}

async function handleCollection(req, res, name) {
  if (req.method === 'GET') {
    return sendJson(res, 200, await readStore(name));
  }

  if (!isAuthorized(req)) {
    return sendError(res, 401, 'Unauthorized');
  }

  if (req.method === 'POST') {
    const collection = await ensureStore(name);
    const item = await readBody(req);
    const created = { ...item, id: Date.now() };
    await collection.insertOne(created);
    return sendJson(res, 201, created);
  }

  sendError(res, 405, 'Method not allowed');
}

async function handleItem(req, res, name, id) {
  if (!isAuthorized(req)) {
    return sendError(res, 401, 'Unauthorized');
  }

  const itemId = normalizeId(id);
  const collection = await ensureStore(name);
  const existing = await collection.findOne({ id: itemId });

  if (!existing) {
    return sendError(res, 404, 'Item not found');
  }

  if (req.method === 'PUT') {
    const updates = await readBody(req);
    delete updates._id;
    delete updates.id;
    await collection.updateOne({ id: itemId }, { $set: updates });
    const updated = await collection.findOne({ id: itemId });
    return sendJson(res, 200, toApiItem(updated));
  }

  if (req.method === 'DELETE') {
    await collection.deleteOne({ id: itemId });
    return sendJson(res, 200, toApiItem(existing));
  }

  sendError(res, 405, 'Method not allowed');
}

async function handleMessages(req, res, id) {
  if (req.method === 'POST' && !id) {
    const body = await readBody(req);
    const collection = await ensureStore('messages');
    const created = {
      id: Date.now(),
      name: String(body.name || '').trim(),
      email: String(body.email || '').trim(),
      phone: String(body.phone || '').trim(),
      subject: String(body.subject || '').trim(),
      message: String(body.message || '').trim(),
      date: new Date().toLocaleDateString('en-IN')
    };

    if (!created.name || !created.email || !created.subject || created.message.length < 10) {
      return sendError(res, 400, 'Missing required message fields');
    }

    await collection.insertOne(created);
    return sendJson(res, 201, created);
  }

  if (!isAuthorized(req)) {
    return sendError(res, 401, 'Unauthorized');
  }

  if (req.method === 'GET' && !id) {
    return sendJson(res, 200, await readStore('messages'));
  }

  if (req.method === 'DELETE' && id) {
    const collection = await ensureStore('messages');
    const itemId = normalizeId(id);
    const existing = await collection.findOne({ id: itemId });
    if (!existing) return sendError(res, 404, 'Message not found');
    await collection.deleteOne({ id: itemId });
    return sendJson(res, 200, toApiItem(existing));
  }

  sendError(res, 405, 'Method not allowed');
}

async function handleApi(req, res, pathname) {
  const parts = pathname.split('/').filter(Boolean);

  if (req.method === 'POST' && pathname === '/api/login') {
    const body = await readBody(req);
    if (body.username === ADMIN_USER && body.password === ADMIN_PASSWORD) {
      return sendJson(res, 200, { token: ADMIN_TOKEN });
    }
    return sendError(res, 401, 'Invalid username or password');
  }

  if (parts[1] === 'gallery') {
    return parts[2] ? handleItem(req, res, 'gallery', parts[2]) : handleCollection(req, res, 'gallery');
  }

  if (parts[1] === 'events') {
    return parts[2] ? handleItem(req, res, 'events', parts[2]) : handleCollection(req, res, 'events');
  }

  if (parts[1] === 'messages') {
    return handleMessages(req, res, parts[2]);
  }

  sendError(res, 404, 'API route not found');
}

async function serveStatic(req, res, pathname) {
  const requested = pathname === '/' ? '/index.html' : decodeURIComponent(pathname);
  const safePath = path.normalize(requested).replace(/^[/\\]+/, '').replace(/^(\.\.[/\\])+/, '');
  const filePath = path.join(ROOT, safePath);

  if (!filePath.startsWith(ROOT)) {
    res.writeHead(403);
    return res.end('Forbidden');
  }

  try {
    const stat = await fs.stat(filePath);
    const finalPath = stat.isDirectory() ? path.join(filePath, 'index.html') : filePath;
    const ext = path.extname(finalPath).toLowerCase();
    const content = await fs.readFile(finalPath);
    res.writeHead(200, { 'Content-Type': mimeTypes[ext] || 'application/octet-stream' });
    res.end(content);
  } catch {
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('Not found');
  }
}

const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, `http://${req.headers.host}`);
    if (url.pathname.startsWith('/api/')) {
      return await handleApi(req, res, url.pathname);
    }
    return await serveStatic(req, res, url.pathname);
  } catch (error) {
    console.error(error);
    sendError(res, 500, error.message || 'Server error');
  }
});

server.listen(PORT, () => {
  console.log(`DOLPHIN School site running at http://localhost:${PORT}`);
});
