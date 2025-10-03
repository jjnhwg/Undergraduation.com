// Note Interface
export interface Note {
  id?: string;
  student_id: string;
  author: string;
  text: string;
  timestamp: string;
  created_at?: string;
  updated_at?: string;
}

// Note Create/Update Types
export interface NoteCreate {
  student_id: string;
  author: string;
  text: string;
}

export interface NoteUpdate {
  author?: string;
  text?: string;
}

// Note Filters
export interface NoteFilters {
  student_id?: string;
  author?: string;
  date_from?: string;
  date_to?: string;
}

// Note Stats
export interface NoteStats {
  total: number;
  by_author: Record<string, number>;
  recent_count: number;
}
