import { createClient } from '@supabase/supabase-js';
import fetch from 'node-fetch';

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_KEY;
const googleSheetId = process.env.GOOGLE_SHEET_ID;
const googleServiceAccount = JSON.parse(process.env.GOOGLE_SERVICE_ACCOUNT || '{}');

const supabase = createClient(supabaseUrl, supabaseKey);

// Get Google Sheets access token using service account
async function getGoogleToken() {
  const now = Math.floor(Date.now() / 1000);
  const exp = now + 3600;

  const header = {
    alg: 'RS256',
    typ: 'JWT',
    kid: googleServiceAccount.private_key_id
  };

  const payload = {
    iss: googleServiceAccount.client_email,
    sub: googleServiceAccount.client_email,
    scope: 'https://www.googleapis.com/auth/spreadsheets.readonly',
    aud: 'https://oauth2.googleapis.com/token',
    exp: exp,
    iat: now
  };

  // JWT encoding (simplified - in production use jsonwebtoken library)
  const headerEncoded = Buffer.from(JSON.stringify(header)).toString('base64').replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');
  const payloadEncoded = Buffer.from(JSON.stringify(payload)).toString('base64').replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');

  // Simple signature mock (should use proper JWT signing)
  const signature = 'signature';
  const jwt = `${headerEncoded}.${payloadEncoded}.${signature}`;

  try {
    const response = await fetch('https://oauth2.googleapis.com/token', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: `grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer&assertion=${jwt}`
    });

    const data = await response.json();
    return data.access_token;
  } catch (error) {
    console.error('Failed to get Google token:', error);
    throw error;
  }
}

// Sync Google Sheet to Supabase
async function syncGuestMaster() {
  try {
    const token = await getGoogleToken();

    // Get Guest_Master sheet data
    const sheetRange = 'Guest_Master!A:R'; // All columns A to R
    const url = `https://sheets.googleapis.com/v4/spreadsheets/${googleSheetId}/values/${sheetRange}`;

    const response = await fetch(url, {
      headers: { Authorization: `Bearer ${token}` }
    });

    const data = await response.json();
    const values = data.values || [];

    if (values.length < 2) {
      console.log('No guest data found');
      return;
    }

    // Parse header row
    const headers = values[0];
    const guestIdIndex = headers.indexOf('賓客ID');
    const nameIndex = headers.indexOf('姓名');
    const categoryIndex = headers.indexOf('分類');
    const relationIndex = headers.indexOf('關係');
    const phoneIndex = headers.indexOf('電話');
    const lineIndex = headers.indexOf('LINE');
    const addressIndex = headers.indexOf('地址');
    const expectedCountIndex = headers.indexOf('預計人數');
    const rsvpStatusIndex = headers.indexOf('是否出席');
    const actualCountIndex = headers.indexOf('實際人數');
    const dietIndex = headers.indexOf('葷素');
    const childIndex = headers.indexOf('小孩');
    const tableIndex = headers.indexOf('桌次');
    const giftIndex = headers.indexOf('禮金');
    const checkinIndex = headers.indexOf('是否報到');
    const notesIndex = headers.indexOf('備註');

    // Process guest data
    const guests = [];
    for (let i = 1; i < values.length; i++) {
      const row = values[i];
      if (!row[guestIdIndex]) continue;

      guests.push({
        guest_id: row[guestIdIndex] || '',
        name: row[nameIndex] || '',
        category: row[categoryIndex] || '',
        relation: row[relationIndex] || '',
        phone: row[phoneIndex] || '',
        line: row[lineIndex] || '',
        address: row[addressIndex] || '',
        expected_count: parseInt(row[expectedCountIndex]) || 0,
        rsvp_status: row[rsvpStatusIndex] || '',
        actual_count: parseInt(row[actualCountIndex]) || 0,
        diet: row[dietIndex] || '',
        children: row[childIndex] || '',
        table_number: row[tableIndex] || '',
        gift_amount: parseInt(row[giftIndex]) || 0,
        checked_in: row[checkinIndex] === 'TRUE' ? true : false,
        notes: row[notesIndex] || '',
        synced_at: new Date().toISOString()
      });
    }

    // Upsert into Supabase
    const { data, error } = await supabase
      .from('guests')
      .upsert(guests, { onConflict: 'guest_id' });

    if (error) {
      console.error('Supabase upsert error:', error);
      throw error;
    }

    console.log(`Successfully synced ${guests.length} guests`);
    return { success: true, count: guests.length };

  } catch (error) {
    console.error('Sync error:', error);
    throw error;
  }
}

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    const result = await syncGuestMaster();
    res.status(200).json(result);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}
