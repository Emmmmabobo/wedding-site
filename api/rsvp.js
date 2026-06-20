import { createClient } from '@supabase/supabase-js';

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_KEY;
const supabase = createClient(supabaseUrl, supabaseKey);

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method === 'GET') {
    const { guestId } = req.query;
    try {
      const { data, error } = await supabase
        .from('guests')
        .select('guest_id, name, rsvp_status, expected_count, actual_count, diet, children, notes')
        .eq('guest_id', guestId)
        .single();

      if (error) throw error;
      return res.status(200).json(data);
    } catch (error) {
      return res.status(404).json({ error: 'Guest not found' });
    }
  }

  if (req.method === 'POST') {
    const { guestId, rsvpStatus, actualCount, diet, children, notes } = req.body;

    if (!guestId || !rsvpStatus) {
      return res.status(400).json({ error: 'Missing required fields' });
    }

    try {
      const { data, error } = await supabase
        .from('guests')
        .update({
          rsvp_status: rsvpStatus,
          actual_count: actualCount || 0,
          diet: diet || '',
          children: children || '',
          notes: notes || '',
          synced_at: new Date().toISOString()
        })
        .eq('guest_id', guestId)
        .select();

      if (error) throw error;

      res.status(200).json({ success: true, data: data[0] });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
}
