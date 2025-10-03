import { apiClient } from "./client";
import { Note, NoteCreate } from "../../types";

export class NoteApiService {
  // Get notes for a specific student
  async getStudentNotes(studentId: string): Promise<Note[]> {
    return apiClient.get<Note[]>(`/students/${studentId}/notes`);
  }

  // Create a new note for a student
  async createStudentNote(studentId: string, note: NoteCreate): Promise<Note> {
    return apiClient.post<Note>(`/students/${studentId}/notes`, note);
  }

  // Update a note for a student
  async updateStudentNote(
    studentId: string,
    noteId: string,
    note: NoteCreate
  ): Promise<Note> {
    return apiClient.put<Note>(`/students/${studentId}/notes/${noteId}`, note);
  }

  // Delete a note for a student
  async deleteStudentNote(studentId: string, noteId: string): Promise<void> {
    return apiClient.delete<void>(`/students/${studentId}/notes/${noteId}`);
  }
}

export const noteApiService = new NoteApiService();
