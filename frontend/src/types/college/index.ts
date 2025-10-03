// College Status Types
export type CollegeStatus =
  | "interested"
  | "shortlisting"
  | "applying"
  | "applied"
  | "accepted"
  | "rejected"
  | "waitlisted";

// College Interface
export interface College {
  id?: string;
  student_id: string;
  name: string;
  location: string;
  status: CollegeStatus;
  application_deadline?: string;
  notes?: string;
  created_at?: string;
  updated_at?: string;
}

// College Create/Update Types
export interface CollegeCreate {
  student_id: string;
  name: string;
  location: string;
  status: CollegeStatus;
  application_deadline?: string;
  notes?: string;
}

export interface CollegeUpdate {
  name?: string;
  location?: string;
  status?: CollegeStatus;
  application_deadline?: string;
  notes?: string;
}

// College Filters
export interface CollegeFilters {
  student_id?: string;
  status?: CollegeStatus;
  location?: string;
  deadline_before?: string;
  deadline_after?: string;
}

// College Stats
export interface CollegeStats {
  total: number;
  by_status: Record<CollegeStatus, number>;
  by_location: Record<string, number>;
  upcoming_deadlines: number;
}
