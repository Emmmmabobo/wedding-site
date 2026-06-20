const staffPassword = process.env.STAFF_PASSWORD || 'will0116emma';

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { password, role } = req.body;

  if (!password) {
    return res.status(400).json({ error: 'Password required' });
  }

  if (password !== staffPassword) {
    return res.status(401).json({ error: 'Invalid password' });
  }

  // Generate simple JWT token (in production use proper JWT library)
  const token = Buffer.from(JSON.stringify({
    role: role || 'staff',
    exp: Date.now() + 24 * 60 * 60 * 1000 // 24 hours
  })).toString('base64');

  res.status(200).json({
    success: true,
    token: token,
    role: role || 'staff'
  });
}
