import axios from "axios";
import { auth } from "../firebase/config";
import { API_CONFIG } from "../constants";
import {
  Student,
  StudentCreate,
  StudentUpdate,
  Interaction,
  InteractionCreate,
  Communication,
  CommunicationCreate,
  Note,
  NoteCreate,
  User,
  UserCreate,
  Task,
  TaskCreate,
  TaskUpdate,
  Audit,
  AuditCreate,
  College,
  CollegeCreate,
  CollegeUpdate,
} from "../types";

const API_BASE_URL = API_CONFIG.BASE_URL;

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Add request interceptor to include Firebase ID token
api.interceptors.request.use(async (config) => {
  const user = auth.currentUser;
  if (user) {
    try {
      const token = await user.getIdToken();
      config.headers.Authorization = `Bearer ${token}`;
    } catch (error) {
      console.error("Error getting ID token:", error);
    }
  }
  return config;
});

// Add response interceptor to handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid, redirect to login
      window.location.reload();
    }
    return Promise.reject(error);
  }
);

// Student API
export const getStudents = async (
  search?: string,
  status?: string
): Promise<Student[]> => {
  const params = new URLSearchParams();
  if (search) params.append("search", search);
  if (status) params.append("status", status);

  const response = await api.get(`/students?${params.toString()}`);
  return response.data;
};

export const getStudent = async (id: string): Promise<Student> => {
  const response = await api.get(`/students/${id}`);
  return response.data;
};

export const createStudent = async (
  student: StudentCreate
): Promise<Student> => {
  const response = await api.post("/students", student);
  return response.data;
};

export const updateStudent = async (
  id: string,
  student: StudentUpdate
): Promise<Student> => {
  const response = await api.put(`/students/${id}`, student);
  return response.data;
};

export const regenerateAiSummary = async (id: string): Promise<Student> => {
  const response = await api.post(`/students/${id}/regenerate-summary`);
  return response.data;
};

// Interaction API
export const getInteractions = async (
  studentId: string
): Promise<Interaction[]> => {
  const response = await api.get(`/students/${studentId}/interactions`);
  return response.data;
};

export const createInteraction = async (
  studentId: string,
  interaction: InteractionCreate
): Promise<Interaction> => {
  const response = await api.post(
    `/students/${studentId}/interactions`,
    interaction
  );
  return response.data;
};

export const getAllInteractions = async (
  studentId?: string,
  interactionType?: string,
  daysBack?: number
): Promise<Interaction[]> => {
  const params = new URLSearchParams();
  if (studentId) params.append("student_id", studentId);
  if (interactionType) params.append("interaction_type", interactionType);
  if (daysBack) params.append("days_back", daysBack.toString());

  const response = await api.get(`/interactions?${params.toString()}`);
  return response.data;
};

// Communication API
export const getCommunications = async (
  studentId: string
): Promise<Communication[]> => {
  const response = await api.get(`/students/${studentId}/communications`);
  return response.data;
};

export const createCommunication = async (
  studentId: string,
  communication: CommunicationCreate
): Promise<Communication> => {
  const response = await api.post(
    `/students/${studentId}/communications`,
    communication
  );
  return response.data;
};

// Note API
export const getNotes = async (studentId: string): Promise<Note[]> => {
  const response = await api.get(`/students/${studentId}/notes`);
  return response.data;
};

export const createNote = async (
  studentId: string,
  note: NoteCreate
): Promise<Note> => {
  const response = await api.post(`/students/${studentId}/notes`, note);
  return response.data;
};

export const updateNote = async (
  studentId: string,
  noteId: string,
  note: NoteCreate
): Promise<Note> => {
  const response = await api.put(
    `/students/${studentId}/notes/${noteId}`,
    note
  );
  return response.data;
};

export const deleteNote = async (
  studentId: string,
  noteId: string
): Promise<void> => {
  await api.delete(`/students/${studentId}/notes/${noteId}`);
};

// Task API
export const getTasks = async (
  assigneeUid?: string,
  studentId?: string,
  status?: string,
  priority?: string
): Promise<Task[]> => {
  const params = new URLSearchParams();
  if (assigneeUid) params.append("assignee_uid", assigneeUid);
  if (studentId) params.append("student_id", studentId);
  if (status) params.append("status", status);
  if (priority) params.append("priority", priority);

  const response = await api.get(`/tasks/?${params.toString()}`);
  return response.data;
};

export const getTask = async (taskId: string): Promise<Task> => {
  const response = await api.get(`/tasks/${taskId}`);
  return response.data;
};

export const createTask = async (task: TaskCreate): Promise<Task> => {
  const response = await api.post("/tasks/", task);
  return response.data;
};

export const updateTask = async (
  taskId: string,
  task: TaskUpdate
): Promise<Task> => {
  const response = await api.put(`/tasks/${taskId}`, task);
  return response.data;
};

export const deleteTask = async (taskId: string): Promise<void> => {
  await api.delete(`/tasks/${taskId}`);
};

export const getStudentTasks = async (studentId: string): Promise<Task[]> => {
  const response = await api.get(`/students/${studentId}/tasks`);
  return response.data;
};

// User API
export const getUsers = async (): Promise<User[]> => {
  const response = await api.get("/users");
  return response.data;
};

export const createUser = async (user: UserCreate): Promise<User> => {
  const response = await api.post("/users", user);
  return response.data;
};

// Audit API
export const getAudits = async (actorUid?: string): Promise<Audit[]> => {
  const params = new URLSearchParams();
  if (actorUid) params.append("actor_uid", actorUid);

  const response = await api.get(`/audits?${params.toString()}`);
  return response.data;
};

export const createAudit = async (audit: AuditCreate): Promise<Audit> => {
  const response = await api.post("/audits", audit);
  return response.data;
};

// College API functions
export const getStudentColleges = async (
  studentId: string
): Promise<College[]> => {
  const response = await api.get(`/students/${studentId}/colleges`);
  return response.data;
};

export const createStudentCollege = async (
  studentId: string,
  college: CollegeCreate
): Promise<College> => {
  const response = await api.post(`/students/${studentId}/colleges`, college);
  return response.data;
};

export const updateStudentCollege = async (
  studentId: string,
  collegeId: string,
  college: CollegeUpdate
): Promise<College> => {
  const response = await api.put(
    `/students/${studentId}/colleges/${collegeId}`,
    college
  );
  return response.data;
};

export const deleteStudentCollege = async (
  studentId: string,
  collegeId: string
): Promise<void> => {
  await api.delete(`/students/${studentId}/colleges/${collegeId}`);
};
