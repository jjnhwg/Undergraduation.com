import { apiClient } from "./client";
import { Task, TaskCreate, TaskUpdate, TaskFilters } from "../../types";

export class TaskApiService {
  // Get all tasks with optional filters
  async getTasks(filters?: TaskFilters): Promise<Task[]> {
    return apiClient.get<Task[]>("/tasks", { params: filters });
  }

  // Get a single task by ID
  async getTask(id: string): Promise<Task> {
    return apiClient.get<Task>(`/tasks/${id}`);
  }

  // Create a new task
  async createTask(task: TaskCreate): Promise<Task> {
    return apiClient.post<Task>("/tasks", task);
  }

  // Update an existing task
  async updateTask(id: string, task: TaskUpdate): Promise<Task> {
    return apiClient.put<Task>(`/tasks/${id}`, task);
  }

  // Delete a task
  async deleteTask(id: string): Promise<void> {
    return apiClient.delete<void>(`/tasks/${id}`);
  }

  // Get tasks for a specific student
  async getStudentTasks(studentId: string): Promise<Task[]> {
    return apiClient.get<Task[]>(`/tasks/student/${studentId}`);
  }

  // Get tasks by assignee
  async getTasksByAssignee(assigneeUid: string): Promise<Task[]> {
    return apiClient.get<Task[]>(`/tasks/assignee/${assigneeUid}`);
  }
}

export const taskApiService = new TaskApiService();
