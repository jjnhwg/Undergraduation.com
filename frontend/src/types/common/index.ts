// Common API Response Types
export interface ApiResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

export interface PaginatedResponse<T> {
  data: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

// Common Form Types
export interface FormField {
  name: string;
  label: string;
  type:
    | "text"
    | "email"
    | "tel"
    | "number"
    | "date"
    | "select"
    | "textarea"
    | "checkbox"
    | "radio";
  required?: boolean;
  placeholder?: string;
  options?: Array<{ value: string; label: string }>;
  validation?: {
    min?: number;
    max?: number;
    pattern?: string;
    message?: string;
  };
}

// Common Select Option Type
export interface SelectOption {
  value: string;
  label: string;
  disabled?: boolean;
}

// Common Status Type
export interface StatusOption {
  value: string;
  label: string;
  color: string;
}

// Common Error Types
export interface ApiError {
  message: string;
  code?: string;
  details?: Record<string, any>;
}

export interface ValidationError {
  field: string;
  message: string;
}

// Common Loading States
export interface LoadingState {
  isLoading: boolean;
  error?: string;
}

// Common Filter Types
export interface BaseFilters {
  search?: string;
  page?: number;
  page_size?: number;
  sort_by?: string;
  sort_order?: "asc" | "desc";
}

// Common Stats Type
export interface BaseStats {
  total: number;
  recent_count: number;
}
