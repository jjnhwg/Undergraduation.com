import { apiClient } from "./client";
import { College, CollegeCreate, CollegeUpdate } from "../../types";

export class CollegeApiService {
  // Get colleges for a specific student
  async getStudentColleges(studentId: string): Promise<College[]> {
    return apiClient.get<College[]>(`/students/${studentId}/colleges`);
  }

  // Create a new college for a student
  async createStudentCollege(
    studentId: string,
    college: CollegeCreate
  ): Promise<College> {
    return apiClient.post<College>(`/students/${studentId}/colleges`, college);
  }

  // Update an existing college
  async updateStudentCollege(
    studentId: string,
    collegeId: string,
    college: CollegeUpdate
  ): Promise<College> {
    return apiClient.put<College>(
      `/students/${studentId}/colleges/${collegeId}`,
      college
    );
  }

  // Delete a college
  async deleteStudentCollege(
    studentId: string,
    collegeId: string
  ): Promise<void> {
    return apiClient.delete<void>(
      `/students/${studentId}/colleges/${collegeId}`
    );
  }
}

export const collegeApiService = new CollegeApiService();
