// Communication Channel Types
export type CommunicationChannel =
  | "email"
  | "sms"
  | "call"
  | "meeting"
  | "chat";

// Communication Direction Types
export type CommunicationDirection = "inbound" | "outbound";

// Communication Interface
export interface Communication {
  id?: string;
  student_id: string;
  channel: CommunicationChannel;
  direction: CommunicationDirection;
  timestamp: string;
  subject?: string;
  body: string;
  created_at?: string;
}

// Communication Create/Update Types
export interface CommunicationCreate {
  student_id: string;
  channel: CommunicationChannel;
  direction: CommunicationDirection;
  subject?: string;
  body: string;
}

export interface CommunicationUpdate {
  subject?: string;
  body?: string;
}

// Communication Filters
export interface CommunicationFilters {
  student_id?: string;
  channel?: CommunicationChannel;
  direction?: CommunicationDirection;
  date_from?: string;
  date_to?: string;
}

// Communication Stats
export interface CommunicationStats {
  total: number;
  by_channel: Record<CommunicationChannel, number>;
  by_direction: Record<CommunicationDirection, number>;
  recent_count: number;
}
