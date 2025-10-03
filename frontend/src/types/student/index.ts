// Student Status Types
export type StudentStatus =
  | "Exploring"
  | "Shortlisting"
  | "Applying"
  | "Submitted";

// Student Interface
export interface Student {
  id?: string;
  name: string;
  email: string;
  phone?: string;
  country?: string;
  grade?: string;
  status: StudentStatus;
  last_active?: string;
  last_outbound_at?: string;
  tags: string[];
  notes?: string;

  // Academic Profile
  gpa?: number;
  school_year?: string;
  preferred_majors: string[];
  preferred_states: string[];
  class_size_preference?: string;
  tuition_budget?: number;

  // Test Scores
  act_score?: number;
  sat_score?: number;
  sat_english?: number;
  sat_math?: number;

  // AI Summary
  ai_summary?: string;

  created_at?: string;
  updated_at?: string;
}

// Student Create/Update Types
export interface StudentCreate {
  name: string;
  email: string;
  phone?: string;
  country?: string;
  grade?: string;
  status: StudentStatus;
  tags: string[];
  notes?: string;

  // Academic Profile
  gpa?: number;
  school_year?: string;
  preferred_majors: string[];
  preferred_states: string[];
  class_size_preference?: string;
  tuition_budget?: number;

  // Test Scores
  act_score?: number;
  sat_score?: number;
  sat_english?: number;
  sat_math?: number;
}

export interface StudentUpdate {
  name?: string;
  email?: string;
  phone?: string;
  country?: string;
  grade?: string;
  status?: StudentStatus;
  tags?: string[];
  notes?: string;

  // Academic Profile
  gpa?: number;
  school_year?: string;
  preferred_majors?: string[];
  preferred_states?: string[];
  class_size_preference?: string;
  tuition_budget?: number;

  // Test Scores
  act_score?: number;
  sat_score?: number;
  sat_english?: number;
  sat_math?: number;
}

// Student Form Types
export interface StudentFormData
  extends Omit<
    StudentCreate,
    "preferred_majors" | "preferred_states" | "tags"
  > {
  preferred_majors: string;
  preferred_states: string;
  tags: string;
}

// Student Search/Filter Types
export interface StudentFilters {
  search?: string;
  status?: StudentStatus;
  grade?: string;
  country?: string;
  preferred_majors?: string[];
  preferred_states?: string[];
  tags?: string[];
}

// Student Stats Types
export interface StudentStats {
  total: number;
  by_status: Record<StudentStatus, number>;
  by_grade: Record<string, number>;
  by_country: Record<string, number>;
  recent_activity: number;
}
