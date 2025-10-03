// Re-export all API services
export { studentApiService } from "./students";
export { taskApiService } from "./tasks";
export { communicationApiService } from "./communications";
export { collegeApiService } from "./colleges";
export { interactionApiService } from "./interactions";
export { noteApiService } from "./notes";
export { userApiService } from "./users";
export { apiClient } from "./client";

// Legacy API functions for backward compatibility
export * from "../api";
