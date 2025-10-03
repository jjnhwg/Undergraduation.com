import React, { useState, useEffect, useCallback } from "react";
import { Link } from "react-router-dom";
import { studentApiService } from "../../services/api/students";
import { interactionApiService } from "../../services/api/interactions";
import { Student, Interaction } from "../../types";
import {
  Search,
  Phone,
  Clock,
  BookOpen,
  TrendingUp,
  Users,
  Target,
  FileText,
  Calendar,
} from "lucide-react";
import UserIcon from "../ui/UserIcon";
import Header from "../layout/Header";

const StudentDirectory: React.FC = () => {
  const [students, setStudents] = useState<Student[]>([]);
  const [interactions, setInteractions] = useState<Interaction[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState("");
  const [statusFilter, setStatusFilter] = useState("");
  const [quickFilter, setQuickFilter] = useState("");
  const [lastUpdate, setLastUpdate] = useState(Date.now());

  const loadStudents = useCallback(async () => {
    try {
      setLoading(true);
      const data = await studentApiService.getStudents({
        search: searchTerm || undefined,
        status: (statusFilter as any) || undefined,
      });
      setStudents(data);
    } catch (error) {
      console.error("Error loading students:", error);
    } finally {
      setLoading(false);
    }
  }, [searchTerm, statusFilter]);

  const loadInteractions = useCallback(async () => {
    try {
      const data = await interactionApiService.getInteractions({
        days_back: 30,
      }); // Last 30 days
      setInteractions(data);
    } catch (error) {
      console.error("Error loading interactions:", error);
    }
  }, []);

  useEffect(() => {
    loadStudents();
    loadInteractions();
  }, [loadStudents, loadInteractions, quickFilter, lastUpdate]);

  // Function to refresh data (can be called from other components)
  const refreshData = () => {
    setLastUpdate(Date.now());
  };

  // Expose refresh function globally for communication updates
  React.useEffect(() => {
    (window as any).refreshStudentDirectory = refreshData;
    return () => {
      delete (window as any).refreshStudentDirectory;
    };
  }, []);

  const getStatusColor = (status: string) => {
    switch (status) {
      case "Exploring":
        return "bg-blue-100 text-blue-800";
      case "Shortlisting":
        return "bg-yellow-100 text-yellow-800";
      case "Applying":
        return "bg-orange-100 text-orange-800";
      case "Submitted":
        return "bg-green-100 text-green-800";
      default:
        return "bg-gray-100 text-gray-800";
    }
  };

  const formatDate = (dateString?: string) => {
    if (!dateString) return "Never";
    try {
      const date = new Date(dateString);
      if (isNaN(date.getTime())) return "Never";
      return date.toLocaleDateString();
    } catch (error) {
      console.error("Error formatting date:", dateString, error);
      return "Never";
    }
  };

  // Calculate summary stats
  const getSummaryStats = () => {
    const totalStudents = students.length;
    const activeStudents = students.filter((s) => {
      if (!s.last_active) return false; // No last_active date means not active

      const daysSinceActive =
        (Date.now() - new Date(s.last_active).getTime()) /
        (1000 * 60 * 60 * 24);
      return daysSinceActive <= 7; // Active within the last 7 days
    }).length;
    const essayStageStudents = students.filter(
      (s) => s.status === "Applying"
    ).length;
    const notContactedIn7Days = students.filter((s) => {
      if (!s.last_outbound_at) return true;
      const daysSinceContact =
        (Date.now() - new Date(s.last_outbound_at).getTime()) /
        (1000 * 60 * 60 * 24);
      return daysSinceContact > 7;
    }).length;

    // High Intent students - based purely on interaction volume
    const highIntentStudents = students.filter((s) => {
      // Count total interactions for this student
      const studentInteractions = interactions.filter(
        (i) => i.student_id === s.id
      );

      // Simple logic: High interaction volume = High Intent
      // Students with 5+ interactions are considered "High Intent"
      return studentInteractions.length >= 5;
    }).length;

    // Low Intent students - based on low interaction volume
    const lowIntentStudents = students.filter((s) => {
      // Count total interactions for this student
      const studentInteractions = interactions.filter(
        (i) => i.student_id === s.id
      );

      // Simple logic: Low interaction volume = Low Intent
      // Students with 0-2 interactions are considered "Low Intent"
      return studentInteractions.length <= 2;
    }).length;

    // Not Active students - based on last_active date
    const notActiveStudents = students.filter((s) => {
      if (!s.last_active) return true; // No last_active date means not active

      const daysSinceActive =
        (Date.now() - new Date(s.last_active).getTime()) /
        (1000 * 60 * 60 * 24);
      return daysSinceActive > 7; // Not active for more than 7 days
    }).length;

    const needsEssayHelp = students.filter((s) =>
      s.tags?.includes("essay-help")
    ).length;

    // Remove "Highly Engaged" - we only need "High Intent" now
    const highlyEngagedStudents = 0;

    return {
      totalStudents,
      activeStudents,
      essayStageStudents,
      notContactedIn7Days,
      highIntentStudents,
      lowIntentStudents,
      needsEssayHelp,
      highlyEngagedStudents,
      notActiveStudents,
    };
  };

  // Apply quick filters
  const getFilteredStudents = () => {
    let filtered = [...students];

    if (quickFilter === "not-contacted-7-days") {
      filtered = filtered.filter((s) => {
        if (!s.last_outbound_at) return true;
        const daysSinceContact =
          (Date.now() - new Date(s.last_outbound_at).getTime()) /
          (1000 * 60 * 60 * 24);
        return daysSinceContact > 7;
      });
    } else if (quickFilter === "high-intent") {
      filtered = filtered.filter((s) => {
        // Count total interactions for this student
        const studentInteractions = interactions.filter(
          (i) => i.student_id === s.id
        );

        // Simple logic: High interaction volume = High Intent
        // Students with 5+ interactions are considered "High Intent"
        return studentInteractions.length >= 5;
      });
    } else if (quickFilter === "low-intent") {
      filtered = filtered.filter((s) => {
        // Count total interactions for this student
        const studentInteractions = interactions.filter(
          (i) => i.student_id === s.id
        );

        // Simple logic: Low interaction volume = Low Intent
        // Students with 0-2 interactions are considered "Low Intent"
        return studentInteractions.length <= 2;
      });
    } else if (quickFilter === "needs-essay-help") {
      filtered = filtered.filter((s) => s.tags?.includes("essay-help"));
    } else if (quickFilter === "not-active") {
      filtered = filtered.filter((s) => {
        if (!s.last_active) return true; // No last_active date means not active

        const daysSinceActive =
          (Date.now() - new Date(s.last_active).getTime()) /
          (1000 * 60 * 60 * 24);
        return daysSinceActive > 7; // Not active for more than 7 days
      });
    }

    return filtered;
  };

  const stats = getSummaryStats();
  const filteredStudents = getFilteredStudents();

  return (
    <div className="p-6">
      <Header title="Student Directory" showAddButton={false} />

      {/* Navigation Links */}
      <div className="mb-6">
        <Link
          to="/admin/todo"
          className="inline-flex items-center px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
        >
          <Calendar className="w-4 h-4 mr-2" />
          <span>Admin To-Do List</span>
        </Link>
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mb-6">
        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-blue-100 rounded-lg">
              <Users className="w-5 h-5 text-blue-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">
                Total Students
              </p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.totalStudents}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-green-100 rounded-lg">
              <Target className="w-5 h-5 text-green-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">
                Active Students
              </p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.activeStudents}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-orange-100 rounded-lg">
              <FileText className="w-5 h-5 text-orange-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">Essay Stage</p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.essayStageStudents}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-red-100 rounded-lg">
              <Clock className="w-5 h-5 text-red-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">Need Contact</p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.notContactedIn7Days}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-purple-100 rounded-lg">
              <Target className="w-5 h-5 text-purple-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">High Intent</p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.highIntentStudents}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-gray-100 rounded-lg">
              <Target className="w-5 h-5 text-gray-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">Low Intent</p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.lowIntentStudents}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white p-4 rounded-lg shadow-sm border">
          <div className="flex items-center">
            <div className="p-2 bg-red-100 rounded-lg">
              <Clock className="w-5 h-5 text-red-600" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium text-gray-600">Not Active</p>
              <p className="text-2xl font-semibold text-gray-900">
                {stats.notActiveStudents}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Quick Filters */}
      <div className="bg-white p-4 rounded-lg shadow-sm border mb-6">
        <h3 className="text-lg font-semibold text-gray-800 mb-4">
          Quick Filters
        </h3>
        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => setQuickFilter("")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              quickFilter === ""
                ? "bg-blue-600 text-white"
                : "bg-gray-100 text-gray-700 hover:bg-gray-200"
            }`}
          >
            All Students
          </button>
          <button
            onClick={() => setQuickFilter("not-contacted-7-days")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2 ${
              quickFilter === "not-contacted-7-days"
                ? "bg-red-600 text-white"
                : "bg-gray-100 text-gray-700 hover:bg-gray-200"
            }`}
          >
            <Clock className="w-4 h-4" />
            Not Contacted in 7 Days ({stats.notContactedIn7Days})
          </button>
          <button
            onClick={() => setQuickFilter("high-intent")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2 ${
              quickFilter === "high-intent"
                ? "bg-green-600 text-white"
                : "bg-gray-100 text-gray-700 hover:bg-gray-200"
            }`}
          >
            <TrendingUp className="w-4 h-4" />
            High Intent ({stats.highIntentStudents})
          </button>
          <button
            onClick={() => setQuickFilter("low-intent")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2 ${
              quickFilter === "low-intent"
                ? "bg-gray-600 text-white"
                : "bg-gray-100 text-gray-700 hover:bg-gray-200"
            }`}
          >
            <Target className="w-4 h-4" />
            Low Intent ({stats.lowIntentStudents})
          </button>
          <button
            onClick={() => setQuickFilter("needs-essay-help")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2 ${
              quickFilter === "needs-essay-help"
                ? "bg-orange-600 text-white"
                : "bg-gray-100 text-gray-700 hover:bg-gray-200"
            }`}
          >
            <BookOpen className="w-4 h-4" />
            Needs Essay Help ({stats.needsEssayHelp})
          </button>
          <button
            onClick={() => setQuickFilter("not-active")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2 ${
              quickFilter === "not-active"
                ? "bg-red-600 text-white"
                : "bg-gray-100 text-gray-700 hover:bg-gray-200"
            }`}
          >
            <Clock className="w-4 h-4" />
            Not Active ({stats.notActiveStudents})
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="bg-white p-4 rounded-lg shadow-sm border mb-6">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4" />
            <input
              type="text"
              placeholder="Search students..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>

          <select
            value={statusFilter}
            onChange={(e) => setStatusFilter(e.target.value)}
            className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
          >
            <option value="">All Statuses</option>
            <option value="Exploring">Exploring</option>
            <option value="Shortlisting">Shortlisting</option>
            <option value="Applying">Applying</option>
            <option value="Submitted">Submitted</option>
          </select>

          <button
            onClick={() => {
              setSearchTerm("");
              setStatusFilter("");
              setQuickFilter("");
            }}
            className="px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 flex items-center justify-center gap-2"
          >
            Clear Filters
          </button>
        </div>
      </div>

      {/* Students Table */}
      <div className="bg-white rounded-lg shadow-sm border overflow-hidden">
        {loading ? (
          <div className="p-8 text-center">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600 mx-auto"></div>
            <p className="mt-2 text-gray-600">Loading students...</p>
          </div>
        ) : filteredStudents.length === 0 ? (
          <div className="p-8 text-center">
            <UserIcon className="w-12 h-12 text-gray-400 mx-auto mb-4" />
            <p className="text-gray-600">No students found</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-800 uppercase tracking-wider">
                    Student
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-800 uppercase tracking-wider">
                    Contact
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-800 uppercase tracking-wider">
                    Country
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-800 uppercase tracking-wider">
                    Status
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-800 uppercase tracking-wider">
                    Last Active
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {filteredStudents.map((student) => (
                  <tr key={student.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4 whitespace-nowrap">
                      <Link
                        to={`/students/${student.id}`}
                        className="flex items-center"
                      >
                        <div className="flex-shrink-0 h-10 w-10">
                          <div className="h-10 w-10 rounded-full bg-primary-100 flex items-center justify-center">
                            <UserIcon className="h-5 w-5 text-primary-600" />
                          </div>
                        </div>
                        <div className="ml-4">
                          <div className="text-sm font-medium text-gray-900">
                            {student.name}
                          </div>
                        </div>
                      </Link>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="text-sm text-gray-900">
                        {student.email}
                      </div>
                      {student.phone && (
                        <div className="text-sm text-gray-500 flex items-center">
                          <Phone className="w-3 h-3 mr-1" />
                          {student.phone}
                        </div>
                      )}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      {student.country && (
                        <div className="text-sm text-gray-500">
                          {student.country}
                        </div>
                      )}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <span
                        className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${getStatusColor(
                          student.status
                        )}`}
                      >
                        {student.status}
                      </span>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {formatDate(student.last_active)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};

export default StudentDirectory;
