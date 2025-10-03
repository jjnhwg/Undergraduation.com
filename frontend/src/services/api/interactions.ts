import { apiClient } from "./client";
import { Interaction, InteractionCreate } from "../../types";

export class InteractionApiService {
  // Get interactions for a specific student
  async getStudentInteractions(studentId: string): Promise<Interaction[]> {
    return apiClient.get<Interaction[]>(`/students/${studentId}/interactions`);
  }

  // Create a new interaction for a student
  async createStudentInteraction(
    studentId: string,
    interaction: InteractionCreate
  ): Promise<Interaction> {
    return apiClient.post<Interaction>(
      `/students/${studentId}/interactions`,
      interaction
    );
  }

  // Get all interactions with optional filters
  async getInteractions(filters?: {
    student_id?: string;
    interaction_type?: string;
    days_back?: number;
  }): Promise<Interaction[]> {
    return apiClient.get<Interaction[]>("/interactions", { params: filters });
  }
}

export const interactionApiService = new InteractionApiService();
