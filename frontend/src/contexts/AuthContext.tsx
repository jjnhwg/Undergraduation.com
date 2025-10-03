import React, { createContext, useContext, useEffect, useState } from "react";
import {
  User as FirebaseUser,
  signInWithEmailAndPassword,
  signOut,
  onAuthStateChanged,
} from "firebase/auth";
import { auth } from "../firebase/config";
import { User } from "../types";
import { API_CONFIG } from "../constants";

interface AuthContextType {
  currentUser: FirebaseUser | null;
  adminUser: User | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  isAdmin: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
};

interface AuthProviderProps {
  children: React.ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [currentUser, setCurrentUser] = useState<FirebaseUser | null>(null);
  const [adminUser, setAdminUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  const login = async (email: string, password: string) => {
    try {
      await signInWithEmailAndPassword(auth, email, password);
    } catch (error) {
      throw error;
    }
  };

  const logout = async () => {
    try {
      await signOut(auth);
      setAdminUser(null);
    } catch (error) {
      throw error;
    }
  };

  const fetchAdminUser = async (firebaseUser: FirebaseUser) => {
    try {
      const response = await fetch(
        `${API_CONFIG.BASE_URL}/users/by-email/${firebaseUser.email}`
      );
      if (response.ok) {
        const userData = await response.json();
        setAdminUser(userData);
      } else {
        // User not found in admin users, sign them out
        await signOut(auth);
        setAdminUser(null);
      }
    } catch (error) {
      console.error("Error fetching admin user:", error);
      await signOut(auth);
      setAdminUser(null);
    }
  };

  useEffect(() => {
    const unsubscribe = onAuthStateChanged(auth, async (user) => {
      setCurrentUser(user);
      if (user) {
        await fetchAdminUser(user);
      } else {
        setAdminUser(null);
      }
      setLoading(false);
    });

    return unsubscribe;
  }, []);

  const value = {
    currentUser,
    adminUser,
    loading,
    login,
    logout,
    isAdmin:
      !!adminUser &&
      (adminUser.role === "admin" || adminUser.role === "counselor"),
  };

  return (
    <AuthContext.Provider value={value}>
      {!loading && children}
    </AuthContext.Provider>
  );
};
