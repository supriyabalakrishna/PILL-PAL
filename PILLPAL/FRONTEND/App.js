import React, {useState, useEffect} from 'react';
import { View, Text, Alert, FlatList, StyleSheet } from 'react-native';
import axios from 'axios';
import ScheduleForm from './components/ScheduleForm';
import ReminderCard from './components/ReminderCard';

const API = 'http://YOUR_BACKEND_IP:5000'; // replace with backend IP or ngrok

export default function App(){
  const [schedules, setSchedules] = useState([]);
  const [userId, setUserId] = useState(1); // demo user id

  useEffect(()=>{
    // Poll reminders every 30 seconds for demo
    const id = setInterval(async ()=>{
      try{
        const res = await axios.get(`${API}/reminders/${userId}`);
        if(res.data && res.data.length>0){
          Alert.alert('Pill Reminder', `Time for: ${res.data.map(d=>d.medicine).join(', ')}`);
          setSchedules(res.data);
        }
      }catch(e){
        console.log('poll error', e.message);
      }
    }, 30000);
    return ()=> clearInterval(id);
  },[])

  const addSchedule = async (medicine, time) =>{
    try{
      await axios.post(`${API}/schedule`, {user_id: userId, medicine, time});
      Alert.alert('Saved', 'Schedule added');
    }catch(e){
      Alert.alert('Error', 'Could not add schedule');
    }
  }

  const markTaken = async (id) =>{
    try{
      await axios.post(`${API}/mark_taken/${id}`);
      Alert.alert('Marked', 'Marked taken');
      // remove from list
      setSchedules(prev => prev.filter(item => item.id !== id));
    }catch(e){
      Alert.alert('Error', 'Could not mark taken');
    }
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>PillPal</Text>
      <ScheduleForm onAdd={addSchedule} />
      <Text style={{marginTop:20, fontWeight:'bold'}}>Active Reminders:</Text>
      <FlatList
        data={schedules}
        keyExtractor={(item)=>item.id?.toString()}
        renderItem={({item})=> (
          <ReminderCard item={item} onTake={()=>markTaken(item.id)} />
        )}
      />
    </View>
  )
}

const styles = StyleSheet.create({
  container:{padding:20, marginTop:40},
  title:{fontSize:24, fontWeight:'bold'}
})
