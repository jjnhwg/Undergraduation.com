import { useState, useEffect, useCallback } from "react";
import { taskApiService } from "../services/api/tasks";
import { Task, TaskCreate, TaskUpdate, TaskFilters } from "../types";
import { useApi } from "./useApi";

export function useTasks(filters?: TaskFilters) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchTasks = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await taskApiService.getTasks(filters);
      setTasks(data);
    } catch (err: any) {
      setError(err.message || "Failed to fetch tasks");
    } finally {
      setLoading(false);
    }
  }, [filters]);

  useEffect(() => {
    fetchTasks();
  }, [fetchTasks]);

  const createTask = useCallback(async (taskData: TaskCreate) => {
    try {
      const newTask = await taskApiService.createTask(taskData);
      setTasks((prev) => [...prev, newTask]);
      return newTask;
    } catch (err: any) {
      setError(err.message || "Failed to create task");
      throw err;
    }
  }, []);

  const updateTask = useCallback(async (id: string, taskData: TaskUpdate) => {
    try {
      const updatedTask = await taskApiService.updateTask(id, taskData);
      setTasks((prev) => prev.map((t) => (t.id === id ? updatedTask : t)));
      return updatedTask;
    } catch (err: any) {
      setError(err.message || "Failed to update task");
      throw err;
    }
  }, []);

  const deleteTask = useCallback(async (id: string) => {
    try {
      await taskApiService.deleteTask(id);
      setTasks((prev) => prev.filter((t) => t.id !== id));
    } catch (err: any) {
      setError(err.message || "Failed to delete task");
      throw err;
    }
  }, []);

  const refreshTasks = useCallback(() => {
    fetchTasks();
  }, [fetchTasks]);

  return {
    tasks,
    loading,
    error,
    createTask,
    updateTask,
    deleteTask,
    refreshTasks,
  };
}

export function useTask(id: string) {
  return useApi(() => taskApiService.getTask(id), { immediate: true });
}

export function useStudentTasks(studentId: string) {
  return useApi(() => taskApiService.getStudentTasks(studentId), {
    immediate: true,
  });
}
