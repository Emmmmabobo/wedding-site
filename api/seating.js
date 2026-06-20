import { createClient } from '@supabase/supabase-js';

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_KEY;
const supabase = createClient(supabaseUrl, supabaseKey);

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    const { guestId } = req.query;

    if (!guestId) {
      return res.status(400).json({ error: 'guestId required' });
    }

    const { data, error } = await supabase
      .from('guests')
      .select('guest_id, name, table_number, category, rsvp_status')
      .eq('guest_id', guestId)
      .single();

    if (error) throw error;

    if (!data.table_number) {
      return res.status(404).json({ error: 'Seating not yet assigned' });
    }

    res.status(200).json(data);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}
