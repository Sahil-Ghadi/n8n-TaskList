import { initializeApp } from 'firebase/app';
import { getAuth, GoogleAuthProvider } from 'firebase/auth';

const firebaseConfig = {
  apiKey: "AIzaSyD4gEezdbCyYMXiDoF8qoYrnxloszUB7JQ",
  authDomain: "n8n-saas-78aef.firebaseapp.com",
  projectId: "n8n-saas-78aef",
  storageBucket: "n8n-saas-78aef.firebasestorage.app",
  messagingSenderId: "844319653583",
  appId: "1:844319653583:web:6464f619d7b675d8d2c1ba",
  measurementId: "G-7RPMM8KC4K"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const googleProvider = new GoogleAuthProvider();
export default app;