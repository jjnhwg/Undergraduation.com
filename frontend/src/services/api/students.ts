import { apiClient } from "./client";
import {
  Student,
  StudentCreate,
  StudentUpdate,
  StudentFilters,
} from "../../types";

export class StudentApiService {
  // Get all students with optional filters
  async getStudents(filters?: StudentFilters): Promise<Student[]> {
    return apiClient.get<Student[]>("/students", { params: filters });
  }

  // Get a single student by ID
  async getStudent(id: string): Promise<Student> {
    return apiClient.get<Student>(`/students/${id}`);
  }

  // Create a new student
  async createStudent(student: StudentCreate): Promise<Student> {
    return apiClient.post<Student>("/students", student);
  }

  // Update an existing student
  async updateStudent(id: string, student: StudentUpdate): Promise<Student> {
    return apiClient.put<Student>(`/students/${id}`, student);
  }

  // Regenerate AI summary for a student
  async regenerateAiSummary(id: string): Promise<Student> {
    return apiClient.post<Student>(`/students/${id}/regenerate-summary`);
  }

  // Get student interactions
  async getStudentInteractions(studentId: string): Promise<any[]> {
    return apiClient.get<any[]>(`/students/${studentId}/interactions`);
  }
}

export const studentApiService = new StudentApiService();
