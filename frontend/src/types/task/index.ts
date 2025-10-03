// Task Status Types
export type TaskStatus = "pending" | "in_progress" | "completed" | "cancelled";

// Task Priority Types
export type TaskPriority = "low" | "medium" | "high" | "urgent";

// Task Interface
export interface Task {
  id?: string;
  student_id: string;
  assignee_uid: string;
  due_at: string;
  status: TaskStatus;
  title: string;
  description?: string;
  priority: TaskPriority;
  category?: string;
  created_at?: string;
  updated_at?: string;
  completed_at?: string;
  // Student information (populated by backend)
  student_name?: string;
  student_email?: string;
}

// Task Create/Update Types
export interface TaskCreate {
  student_id: string;
  assignee_uid: string;
  due_at: string;
  status?: TaskStatus;
  title: string;
  description?: string;
  priority?: TaskPriority;
  category?: string;
}

export interface TaskUpdate {
  status?: TaskStatus;
  title?: string;
  description?: string;
  priority?: TaskPriority;
  category?: string;
  due_at?: string;
}

// Task Filters
export interface TaskFilters {
  assignee_uid?: string;
  student_id?: string;
  status?: TaskStatus;
  priority?: TaskPriority;
  category?: string;
  due_before?: string;
  due_after?: string;
}

// Task Stats
export interface TaskStats {
  total: number;
  by_status: Record<TaskStatus, number>;
  by_priority: Record<TaskPriority, number>;
  overdue: number;
  due_today: number;
  due_this_week: number;
}
