// User Role Types
export type UserRole = "admin" | "counselor" | "readonly";

// User Interface
export interface User {
  id?: string;
  name: string;
  email: string;
  role: UserRole;
  created_at?: string;
  updated_at?: string;
}

// User Create/Update Types
export interface UserCreate {
  name: string;
  email: string;
  role: UserRole;
}

export interface UserUpdate {
  name?: string;
  email?: string;
  role?: UserRole;
}

// User Profile Types
export interface UserProfile extends User {
  last_login?: string;
  is_active: boolean;
  permissions: string[];
}

// User Session Types
export interface UserSession {
  user: User;
  token: string;
  expires_at: string;
}
