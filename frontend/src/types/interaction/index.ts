// Interaction Type Types
export type InteractionType =
  | "login"
  | "ai_question"
  | "document_submit"
  | "page_view"
  | "form_submit"
  | "college_research"
  | "email_sent"
  | "email_received"
  | "call_made"
  | "call_received"
  | "meeting_scheduled"
  | "meeting_completed"
  | "application_started"
  | "application_submitted"
  | "scholarship_applied"
  | "test_scheduled"
  | "test_completed"
  | "portfolio_uploaded"
  | "recommendation_requested"
  | "recommendation_received"
  | "interview_scheduled"
  | "interview_completed"
  | "decision_received"
  | "deposit_paid"
  | "orientation_registered";

// Interaction Interface
export interface Interaction {
  id?: string;
  student_id: string;
  type: InteractionType;
  timestamp: string;
  message?: string;
  meta: Record<string, any>;
  created_at?: string;
}

// Interaction Create/Update Types
export interface InteractionCreate {
  student_id: string;
  type: InteractionType;
  message?: string;
  meta: Record<string, any>;
}

export interface InteractionUpdate {
  message?: string;
  meta?: Record<string, any>;
}

// Interaction Filters
export interface InteractionFilters {
  student_id?: string;
  type?: InteractionType;
  date_from?: string;
  date_to?: string;
  days_back?: number;
}

// Interaction Stats
export interface InteractionStats {
  total: number;
  by_type: Record<InteractionType, number>;
  recent_count: number;
  unique_students: number;
}
