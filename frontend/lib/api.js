const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

export function getToken() {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("token");
}

export function setSession(data) {
  localStorage.setItem("token", data.access_token);
  localStorage.setItem("user", JSON.stringify(data.user));
}

export function clearSession() {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
}

export function getUser() {
  if (typeof window === "undefined") return null;
  const raw = localStorage.getItem("user");
  return raw ? JSON.parse(raw) : null;
}

export async function apiFetch(path, options = {}) {
  const token = getToken();
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...(options.headers || {}),
    },
  });
  const data = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error(data?.detail || "Request failed");
  }
  return data;
}

async function apiFormFetch(path, formData) {
  const token = getToken();
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: {
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
    body: formData,
  });
  const data = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error(data?.detail || "Request failed");
  }
  return data;
}

export const authApi = {
  register: (payload) => apiFetch("/auth/register", { method: "POST", body: JSON.stringify(payload) }),
  login: (payload) => apiFetch("/auth/login", { method: "POST", body: JSON.stringify(payload) }),
};

export const profileApi = {
  get: () => apiFetch("/profile"),
  create: (payload) => apiFetch("/profile", { method: "POST", body: JSON.stringify(payload) }),
  update: (payload) => apiFetch("/profile", { method: "PUT", body: JSON.stringify(payload) }),
  uploadResume: (file) => {
    const formData = new FormData();
    formData.append("file", file);
    return apiFormFetch("/profile/upload-resume", formData);
  },
  saveFromResume: (payload) => apiFetch("/profile/save-from-resume", { method: "POST", body: JSON.stringify(payload) }),
  resumePreview: () => apiFetch("/profile/resume-preview"),
};

export const simulationApi = {
  run: (payload) => apiFetch("/simulate", { method: "POST", body: JSON.stringify(payload) }),
  list: () => apiFetch("/simulations"),
  get: (id) => apiFetch(`/simulations/${id}`),
  activities: (id) => apiFetch(`/simulations/${id}/activities`),
  dashboardSummary: () => apiFetch("/dashboard/summary"),
};

export const knowledgeApi = {
  categories: () => apiFetch("/knowledge/categories"),
  documents: () => apiFetch("/knowledge/documents"),
  upload: (file, category) => {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("category", category);
    return apiFormFetch("/knowledge/upload", formData);
  },
  deleteDocument: (id) => apiFetch(`/knowledge/documents/${id}`, { method: "DELETE" }),
  query: (question) => apiFetch("/knowledge/query", { method: "POST", body: JSON.stringify({ question }) }),
};

export const getSimulations = () => simulationApi.list();
export const getSimulationById = (id) => simulationApi.get(id);
export const getSimulationActivities = (id) => simulationApi.activities(id);
export const getDashboardSummary = () => simulationApi.dashboardSummary();
export const uploadResume = (file) => profileApi.uploadResume(file);
export const saveProfileFromResume = (data) => profileApi.saveFromResume(data);
export const getResumePreview = () => profileApi.resumePreview();
