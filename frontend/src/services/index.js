import apiClient from "./apiClient";

export const authService = {
  register: (payload) => apiClient.post("/api/auth/register", payload),
  login: (payload) => apiClient.post("/api/auth/login", payload),
  getProfile: () => apiClient.get("/api/auth/profile"),
  getUsers: () => apiClient.get("/api/auth/users"),
  createUser: (payload) => apiClient.post("/api/auth/users", payload),
  updateUser: (id, payload) => apiClient.put(`/api/auth/users/${id}`, payload),
  getNotifications: () => apiClient.get("/api/auth/notifications"),
  logout: () => localStorage.removeItem("access_token"),
};

export const courseService = {
  getPublic: () => apiClient.get("/api/courses/public"),
  getAll: () => apiClient.get("/api/courses"),
  getById: (id) => apiClient.get(`/api/courses/${id}`),
  create: (payload) => apiClient.post("/api/courses", payload),
  update: (id, payload) => apiClient.put(`/api/courses/${id}`, payload),
  remove: (id) => apiClient.delete(`/api/courses/${id}`),
  purchase: (id) => apiClient.post(`/api/courses/${id}/purchase`),
  enrollStudent: (id, payload) => apiClient.post(`/api/courses/${id}/enrollments`, payload),
  createMaterial: (id, payload) => apiClient.post(`/api/courses/${id}/materials`, payload),
  updateMaterial: (id, payload) => apiClient.put(`/api/courses/materials/${id}`, payload),
  removeMaterial: (id) => apiClient.delete(`/api/courses/materials/${id}`),
};

export const dashboardService = {
  getSummary: () => apiClient.get("/api/dashboard/summary"),
};
