import { useState, useEffect, useCallback } from "react";
import { studentApiService } from "../services/api/students";
import {
  Student,
  StudentCreate,
  StudentUpdate,
  StudentFilters,
} from "../types";
import { useApi } from "./useApi";

export function useStudents(filters?: StudentFilters) {
  const [students, setStudents] = useState<Student[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchStudents = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await studentApiService.getStudents(filters);
      setStudents(data);
    } catch (err: any) {
      setError(err.message || "Failed to fetch students");
    } finally {
      setLoading(false);
    }
  }, [filters]);

  useEffect(() => {
    fetchStudents();
  }, [fetchStudents]);

  const createStudent = useCallback(async (studentData: StudentCreate) => {
    try {
      const newStudent = await studentApiService.createStudent(studentData);
      setStudents((prev) => [...prev, newStudent]);
      return newStudent;
    } catch (err: any) {
      setError(err.message || "Failed to create student");
      throw err;
    }
  }, []);

  const updateStudent = useCallback(
    async (id: string, studentData: StudentUpdate) => {
      try {
        const updatedStudent = await studentApiService.updateStudent(
          id,
          studentData
        );
        setStudents((prev) =>
          prev.map((s) => (s.id === id ? updatedStudent : s))
        );
        return updatedStudent;
      } catch (err: any) {
        setError(err.message || "Failed to update student");
        throw err;
      }
    },
    []
  );

  const refreshStudents = useCallback(() => {
    fetchStudents();
  }, [fetchStudents]);

  return {
    students,
    loading,
    error,
    createStudent,
    updateStudent,
    refreshStudents,
  };
}

export function useStudent(id: string) {
  return useApi(() => studentApiService.getStudent(id), { immediate: true });
}
