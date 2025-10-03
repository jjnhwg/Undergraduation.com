// Audit Interface
export interface Audit {
  id?: string;
  actor_uid: string;
  action: string;
  target: string;
  timestamp: string;
  diff: Record<string, any>;
  created_at?: string;
}

// Audit Create Types
export interface AuditCreate {
  actor_uid: string;
  action: string;
  target: string;
  diff: Record<string, any>;
}

// Audit Filters
export interface AuditFilters {
  actor_uid?: string;
  action?: string;
  target?: string;
  date_from?: string;
  date_to?: string;
}

// Audit Stats
export interface AuditStats {
  total: number;
  by_action: Record<string, number>;
  by_actor: Record<string, number>;
  recent_count: number;
}
