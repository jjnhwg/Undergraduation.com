import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
import { getFirestore } from "firebase/firestore";

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyDWgdN_BQtGHZwfsr6UEfDAULlWC1RgbpY",
  authDomain: "undergraduation2.firebaseapp.com",
  projectId: "undergraduation2",
  storageBucket: "undergraduation2.firebasestorage.app",
  messagingSenderId: "943404399819",
  appId: "1:943404399819:web:b1de3a667a88c49f6baf4e",
  measurementId: "G-DX2TXTY0LT",
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Initialize Firebase services
export const auth = getAuth(app);
export const db = getFirestore(app);

export default app;
