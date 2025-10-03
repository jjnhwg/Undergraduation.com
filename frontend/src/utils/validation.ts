import { VALIDATION } from "../constants";

// Email validation
export const isValidEmail = (email: string): boolean => {
  return VALIDATION.EMAIL_REGEX.test(email);
};

// Phone validation
export const isValidPhone = (phone: string): boolean => {
  return VALIDATION.PHONE_REGEX.test(phone);
};

// Password validation
export const isValidPassword = (password: string): boolean => {
  return password.length >= VALIDATION.MIN_PASSWORD_LENGTH;
};

// Name validation
export const isValidName = (name: string): boolean => {
  return name.length > 0 && name.length <= VALIDATION.MAX_NAME_LENGTH;
};

// Required field validation
export const isRequired = (value: any): boolean => {
  if (typeof value === "string") {
    return value.trim().length > 0;
  }
  return value !== null && value !== undefined;
};

// Number validation
export const isValidNumber = (
  value: any,
  min?: number,
  max?: number
): boolean => {
  const num = Number(value);
  if (isNaN(num)) return false;
  if (min !== undefined && num < min) return false;
  if (max !== undefined && num > max) return false;
  return true;
};

// Date validation
export const isValidDate = (date: string | Date): boolean => {
  const d = new Date(date);
  return !isNaN(d.getTime());
};

// URL validation
export const isValidUrl = (url: string): boolean => {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
};

// Form validation helper
export const validateForm = (
  data: Record<string, any>,
  rules: Record<string, any>
): Record<string, string> => {
  const errors: Record<string, string> = {};

  Object.entries(rules).forEach(([field, rule]: [string, any]) => {
    const value = data[field];

    if (rule.required && !isRequired(value)) {
      errors[field] = `${rule.label || field} is required`;
      return;
    }

    if (value && rule.email && !isValidEmail(value)) {
      errors[field] = "Please enter a valid email address";
      return;
    }

    if (value && rule.phone && !isValidPhone(value)) {
      errors[field] = "Please enter a valid phone number";
      return;
    }

    if (value && rule.minLength && value.length < rule.minLength) {
      errors[field] = `${rule.label || field} must be at least ${
        rule.minLength
      } characters`;
      return;
    }

    if (value && rule.maxLength && value.length > rule.maxLength) {
      errors[field] = `${rule.label || field} must be no more than ${
        rule.maxLength
      } characters`;
      return;
    }

    if (value && rule.pattern && !rule.pattern.test(value)) {
      errors[field] =
        rule.message || `${rule.label || field} format is invalid`;
      return;
    }
  });

  return errors;
};
