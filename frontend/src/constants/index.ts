// API Configuration
export const API_CONFIG = {
  BASE_URL: process.env.REACT_APP_API_URL || "http://localhost:8000",
  TIMEOUT: 10000,
} as const;

// Student Status Options
export const STUDENT_STATUSES = [
  {
    value: "Exploring",
    label: "Exploring",
    color: "bg-blue-100 text-blue-800",
  },
  {
    value: "Shortlisting",
    label: "Shortlisting",
    color: "bg-yellow-100 text-yellow-800",
  },
  {
    value: "Applying",
    label: "Applying",
    color: "bg-orange-100 text-orange-800",
  },
  {
    value: "Submitted",
    label: "Submitted",
    color: "bg-green-100 text-green-800",
  },
] as const;

// College Status Options
export const COLLEGE_STATUSES = [
  {
    value: "interested",
    label: "Interested",
    color: "bg-blue-100 text-blue-800",
  },
  {
    value: "shortlisting",
    label: "Shortlisting",
    color: "bg-yellow-100 text-yellow-800",
  },
  {
    value: "applying",
    label: "Applying",
    color: "bg-orange-100 text-orange-800",
  },
  {
    value: "applied",
    label: "Applied",
    color: "bg-purple-100 text-purple-800",
  },
  {
    value: "accepted",
    label: "Accepted",
    color: "bg-green-100 text-green-800",
  },
  { value: "rejected", label: "Rejected", color: "bg-red-100 text-red-800" },
  {
    value: "waitlisted",
    label: "Waitlisted",
    color: "bg-gray-100 text-gray-800",
  },
] as const;

// Task Priority Options
export const TASK_PRIORITIES = [
  { value: "low", label: "Low", color: "bg-gray-100 text-gray-800" },
  { value: "medium", label: "Medium", color: "bg-yellow-100 text-yellow-800" },
  { value: "high", label: "High", color: "bg-orange-100 text-orange-800" },
  { value: "urgent", label: "Urgent", color: "bg-red-100 text-red-800" },
] as const;

// Task Status Options
export const TASK_STATUSES = [
  { value: "pending", label: "Pending", color: "bg-gray-100 text-gray-800" },
  {
    value: "in_progress",
    label: "In Progress",
    color: "bg-blue-100 text-blue-800",
  },
  {
    value: "completed",
    label: "Completed",
    color: "bg-green-100 text-green-800",
  },
  { value: "cancelled", label: "Cancelled", color: "bg-red-100 text-red-800" },
] as const;

// Communication Channels
export const COMMUNICATION_CHANNELS = [
  { value: "email", label: "Email", icon: "📧" },
  { value: "sms", label: "SMS", icon: "📱" },
  { value: "call", label: "Call", icon: "📞" },
  { value: "meeting", label: "Meeting", icon: "🤝" },
  { value: "chat", label: "Chat", icon: "💬" },
] as const;

// User Roles
export const USER_ROLES = [
  { value: "admin", label: "Admin", color: "bg-red-100 text-red-800" },
  {
    value: "counselor",
    label: "Counselor",
    color: "bg-blue-100 text-blue-800",
  },
  { value: "readonly", label: "Read Only", color: "bg-gray-100 text-gray-800" },
] as const;

// Interaction Types
export const INTERACTION_TYPES = [
  { value: "login", label: "Login" },
  { value: "ai_question", label: "AI Question" },
  { value: "document_submit", label: "Document Submit" },
  { value: "page_view", label: "Page View" },
  { value: "form_submit", label: "Form Submit" },
  { value: "college_research", label: "College Research" },
] as const;

// Common Majors
export const COMMON_MAJORS = [
  "Computer Science",
  "Business Administration",
  "Engineering",
  "Medicine",
  "Law",
  "Psychology",
  "Economics",
  "Biology",
  "Chemistry",
  "Mathematics",
  "English",
  "History",
  "Political Science",
  "Art",
  "Music",
  "Architecture",
  "Nursing",
  "Education",
  "Communications",
  "Marketing",
] as const;

// US States
export const US_STATES = [
  "Alabama",
  "Alaska",
  "Arizona",
  "Arkansas",
  "California",
  "Colorado",
  "Connecticut",
  "Delaware",
  "Florida",
  "Georgia",
  "Hawaii",
  "Idaho",
  "Illinois",
  "Indiana",
  "Iowa",
  "Kansas",
  "Kentucky",
  "Louisiana",
  "Maine",
  "Maryland",
  "Massachusetts",
  "Michigan",
  "Minnesota",
  "Mississippi",
  "Missouri",
  "Montana",
  "Nebraska",
  "Nevada",
  "New Hampshire",
  "New Jersey",
  "New Mexico",
  "New York",
  "North Carolina",
  "North Dakota",
  "Ohio",
  "Oklahoma",
  "Oregon",
  "Pennsylvania",
  "Rhode Island",
  "South Carolina",
  "South Dakota",
  "Tennessee",
  "Texas",
  "Utah",
  "Vermont",
  "Virginia",
  "Washington",
  "West Virginia",
  "Wisconsin",
  "Wyoming",
] as const;

// Pagination
export const PAGINATION = {
  DEFAULT_PAGE_SIZE: 20,
  MAX_PAGE_SIZE: 100,
} as const;

// Date Formats
export const DATE_FORMATS = {
  DISPLAY: "MMM dd, yyyy",
  INPUT: "yyyy-MM-dd",
  DATETIME: "MMM dd, yyyy HH:mm",
} as const;

// Validation Rules
export const VALIDATION = {
  EMAIL_REGEX: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
  PHONE_REGEX: /^[+]?[1-9][\d]{0,15}$/,
  MIN_PASSWORD_LENGTH: 6,
  MAX_NAME_LENGTH: 100,
  MAX_EMAIL_LENGTH: 255,
  MAX_PHONE_LENGTH: 20,
} as const;
