// Simple text-based mock for voice queries.
// In real app, replace with microphone input + STT.

import React, {useState} from 'react';
import { View, TextInput, Button, Alert } from 'react-native';
import axios from 'axios';

const API = 'http://YOUR_BACKEND_IP:5000';

export default function VoiceButton(){
  const [q, setQ] = useState('');
  const ask = async ()=>{
    try{
      const res = await axios.post(`${API}/voice`, {query: q, user_name: 'Grandma'});
      Alert.alert('Assistant', res.data.reply);
    }catch(e){
      Alert.alert('Error', 'Could not ask assistant');
    }
  }
  return (
    <View style={{marginTop:10}}>
      <TextInput placeholder="Type a voice query" value={q} onChangeText={setQ} style={{borderWidth:1, padding:8}} />
      <Button title="Ask" onPress={ask} />
    </View>
  )
}
