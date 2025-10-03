import React, { useState, useEffect, useCallback } from "react";
import { Plus, Edit, Trash2, MapPin, Calendar, FileText } from "lucide-react";
import { College, CollegeCreate, CollegeUpdate } from "../../types";
import { collegeApiService } from "../../services/api/colleges";

interface CollegeListProps {
  studentId: string;
}

const CollegeList: React.FC<CollegeListProps> = ({ studentId }) => {
  const [colleges, setColleges] = useState<College[]>([]);
  const [loading, setLoading] = useState(true);
  const [showAddForm, setShowAddForm] = useState(false);
  const [editingCollege, setEditingCollege] = useState<College | null>(null);
  const [formData, setFormData] = useState<CollegeCreate>({
    student_id: studentId,
    name: "",
    location: "",
    status: "interested",
    application_deadline: "",
    notes: "",
  });

  const loadColleges = useCallback(async () => {
    try {
      setLoading(true);
      const data = await collegeApiService.getStudentColleges(studentId);
      setColleges(data);
    } catch (error) {
      console.error("Error loading colleges:", error);
    } finally {
      setLoading(false);
    }
  }, [studentId]);

  useEffect(() => {
    loadColleges();
  }, [loadColleges]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editingCollege) {
        const updateData: CollegeUpdate = {
          name: formData.name,
          location: formData.location,
          status: formData.status,
          application_deadline: formData.application_deadline || undefined,
          notes: formData.notes || undefined,
        };
        await collegeApiService.updateStudentCollege(
          studentId,
          editingCollege.id!,
          updateData
        );
      } else {
        await collegeApiService.createStudentCollege(studentId, formData);
      }

      setFormData({
        student_id: studentId,
        name: "",
        location: "",
        status: "interested",
        application_deadline: "",
        notes: "",
      });
      setShowAddForm(false);
      setEditingCollege(null);
      loadColleges();
    } catch (error) {
      console.error("Error saving college:", error);
    }
  };

  const handleEdit = (college: College) => {
    setEditingCollege(college);
    setFormData({
      student_id: studentId,
      name: college.name,
      location: college.location,
      status: college.status,
      application_deadline: college.application_deadline || "",
      notes: college.notes || "",
    });
    setShowAddForm(true);
  };

  const handleDelete = async (collegeId: string) => {
    if (window.confirm("Are you sure you want to delete this college?")) {
      try {
        await collegeApiService.deleteStudentCollege(studentId, collegeId);
        loadColleges();
      } catch (error) {
        console.error("Error deleting college:", error);
      }
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case "interested":
        return "bg-blue-100 text-blue-800";
      case "shortlisting":
        return "bg-purple-100 text-purple-800";
      case "applying":
        return "bg-orange-100 text-orange-800";
      case "applied":
        return "bg-yellow-100 text-yellow-800";
      case "accepted":
        return "bg-green-100 text-green-800";
      case "rejected":
        return "bg-red-100 text-red-800";
      case "waitlisted":
        return "bg-orange-100 text-orange-800";
      default:
        return "bg-gray-100 text-gray-800";
    }
  };

  const formatDate = (dateString?: string) => {
    if (!dateString) return "No deadline";
    return new Date(dateString).toLocaleDateString();
  };

  if (loading) {
    return <div className="text-center py-4">Loading colleges...</div>;
  }

  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center">
        <h3 className="text-lg font-semibold text-gray-800">College List</h3>
        <button
          onClick={() => setShowAddForm(true)}
          className="flex items-center gap-2 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors"
        >
          <Plus className="w-4 h-4" />
          Add College
        </button>
      </div>

      {showAddForm && (
        <div className="bg-white p-6 rounded-lg shadow-sm border">
          <h4 className="text-lg font-semibold text-gray-800 mb-4">
            {editingCollege ? "Edit College" : "Add New College"}
          </h4>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-semibold text-gray-800 mb-2">
                  College Name
                </label>
                <input
                  type="text"
                  value={formData.name}
                  onChange={(e) =>
                    setFormData({ ...formData, name: e.target.value })
                  }
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-800 mb-2">
                  Location
                </label>
                <input
                  type="text"
                  value={formData.location}
                  onChange={(e) =>
                    setFormData({ ...formData, location: e.target.value })
                  }
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-800 mb-2">
                  Status
                </label>
                <select
                  value={formData.status}
                  onChange={(e) =>
                    setFormData({ ...formData, status: e.target.value as any })
                  }
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                >
                  <option value="interested">Interested</option>
                  <option value="shortlisting">Shortlisting</option>
                  <option value="applying">Applying</option>
                  <option value="applied">Applied</option>
                  <option value="accepted">Accepted</option>
                  <option value="rejected">Rejected</option>
                  <option value="waitlisted">Waitlisted</option>
                </select>
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-800 mb-2">
                  Application Deadline
                </label>
                <input
                  type="date"
                  value={formData.application_deadline}
                  onChange={(e) =>
                    setFormData({
                      ...formData,
                      application_deadline: e.target.value,
                    })
                  }
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                />
              </div>
            </div>
            <div>
              <label className="block text-sm font-semibold text-gray-800 mb-2">
                Notes
              </label>
              <textarea
                value={formData.notes}
                onChange={(e) =>
                  setFormData({ ...formData, notes: e.target.value })
                }
                rows={3}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                placeholder="Additional notes about this college..."
              />
            </div>
            <div className="flex gap-2">
              <button
                type="submit"
                className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors"
              >
                {editingCollege ? "Update College" : "Add College"}
              </button>
              <button
                type="button"
                onClick={() => {
                  setShowAddForm(false);
                  setEditingCollege(null);
                  setFormData({
                    student_id: studentId,
                    name: "",
                    location: "",
                    status: "interested",
                    application_deadline: "",
                    notes: "",
                  });
                }}
                className="px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors"
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      )}

      {colleges.length === 0 ? (
        <div className="text-center py-8 text-gray-500">
          <FileText className="w-12 h-12 mx-auto mb-4 text-gray-400" />
          <p>No colleges added yet.</p>
          <p className="text-sm">Click "Add College" to get started.</p>
        </div>
      ) : (
        <div className="space-y-3">
          {colleges.map((college) => (
            <div
              key={college.id}
              className="bg-white p-4 rounded-lg shadow-sm border"
            >
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-2">
                    <h4 className="font-semibold text-gray-800">
                      {college.name}
                    </h4>
                    <span
                      className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(
                        college.status
                      )}`}
                    >
                      {college.status.charAt(0).toUpperCase() +
                        college.status.slice(1)}
                    </span>
                  </div>
                  <div className="flex items-center gap-4 text-sm text-gray-600">
                    <div className="flex items-center gap-1">
                      <MapPin className="w-4 h-4" />
                      {college.location}
                    </div>
                    {college.application_deadline && (
                      <div className="flex items-center gap-1">
                        <Calendar className="w-4 h-4" />
                        {formatDate(college.application_deadline)}
                      </div>
                    )}
                  </div>
                  {college.notes && (
                    <p className="text-sm text-gray-600 mt-2">
                      {college.notes}
                    </p>
                  )}
                </div>
                <div className="flex gap-2">
                  <button
                    onClick={() => handleEdit(college)}
                    className="p-2 text-gray-400 hover:text-primary-600 transition-colors"
                  >
                    <Edit className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => handleDelete(college.id!)}
                    className="p-2 text-gray-400 hover:text-red-600 transition-colors"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default CollegeList;
