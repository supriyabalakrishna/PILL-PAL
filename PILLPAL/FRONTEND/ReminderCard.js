import React from 'react';
import { View, Text, Button, StyleSheet } from 'react-native';

export default function ReminderCard({item, onTake}){
  return (
    <View style={styles.card}>
      <Text style={{fontSize:16, marginBottom:8}}>{item.medicine} at {item.time}</Text>
      <Button title="Mark Taken" onPress={onTake} />
    </View>
  )
}

const styles = StyleSheet.create({
  card:{padding:12, borderWidth:1, marginVertical:8, borderRadius:8}
})
