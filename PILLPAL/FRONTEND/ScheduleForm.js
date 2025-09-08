import React, {useState} from 'react';
import { View, TextInput, Button, Alert } from 'react-native';

export default function ScheduleForm({onAdd}){
  const [medicine, setMedicine] = useState('');
  const [time, setTime] = useState('');

  return (
    <View>
      <TextInput placeholder="Medicine name" value={medicine} onChangeText={setMedicine} style={{borderWidth:1, padding:8, marginVertical:6}} />
      <TextInput placeholder="Time (HH:MM)" value={time} onChangeText={setTime} style={{borderWidth:1, padding:8, marginVertical:6}} />
      <Button title="Add Schedule" onPress={()=>{
        if(medicine && time){
          onAdd(medicine, time);
          setMedicine(''); setTime('');
        } else {
          Alert.alert('Fill both fields');
        }
      }} />
    </View>
  )
}
