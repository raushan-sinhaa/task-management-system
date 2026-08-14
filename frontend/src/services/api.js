const API = "http://127.0.0.1:8000/api";

async function request(path, options = {}) {
    const response = await fetch(API + path, {
        headers: {"Content-Type": "application/json"},
        ...options,
    });
    if (!response.ok) {
        let message = "Something went wrong.";
        try {
            const data = await response.json();
            message = data.title?.[0] || data.error || data.detail || message;
        } catch {}
        throw new Error(message);
    }
    return response.status === 204 ? null : response.json();
}
export const getBoard = () => request("/boards/1/");
export const createTask = data => request("/tasks/", {method:"POST", body:JSON.stringify(data)});
export const updateTask = (id,data) => request(`/tasks/${id}/`, {method:"PATCH", body:JSON.stringify(data)});
export const deleteTask = id => request(`/tasks/${id}/delete/`, {method:"DELETE"});
export const moveTask = (id,column) => request(`/tasks/${id}/move/`, {method:"PATCH", body:JSON.stringify({column})});
