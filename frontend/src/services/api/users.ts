import { apiClient } from "./client";
import { User, UserCreate } from "../../types";

export class UserApiService {
  // Get all users
  async getUsers(): Promise<User[]> {
    return apiClient.get<User[]>("/users");
  }

  // Get a single user by ID
  async getUser(id: string): Promise<User> {
    return apiClient.get<User>(`/users/${id}`);
  }

  // Create a new user
  async createUser(user: UserCreate): Promise<User> {
    return apiClient.post<User>("/users", user);
  }

  // Update an existing user
  async updateUser(id: string, user: Partial<UserCreate>): Promise<User> {
    return apiClient.put<User>(`/users/${id}`, user);
  }

  // Delete a user
  async deleteUser(id: string): Promise<void> {
    return apiClient.delete<void>(`/users/${id}`);
  }
}

export const userApiService = new UserApiService();
