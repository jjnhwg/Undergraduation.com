import { apiClient } from "./client";
import { Communication, CommunicationCreate } from "../../types";

export class CommunicationApiService {
  // Get communications for a specific student
  async getStudentCommunications(studentId: string): Promise<Communication[]> {
    return apiClient.get<Communication[]>(
      `/students/${studentId}/communications`
    );
  }

  // Create a new communication for a student
  async createStudentCommunication(
    studentId: string,
    communication: CommunicationCreate
  ): Promise<Communication> {
    return apiClient.post<Communication>(
      `/students/${studentId}/communications`,
      communication
    );
  }
}

export const communicationApiService = new CommunicationApiService();
