import React, { useState } from "react";
import {
  Phone,
  Mail,
  Calendar,
  MessageSquare,
  Send,
  CheckCircle,
  AlertCircle,
  Plus,
} from "lucide-react";
import { communicationApiService } from "../../services/api/communications";
import { taskApiService } from "../../services/api/tasks";
import { CommunicationCreate, TaskCreate } from "../../types";
import { useAuth } from "../../contexts/AuthContext";
import { useTaskContext } from "../../contexts/TaskContext";

interface CommunicationToolsProps {
  studentId: string;
  studentName: string;
  onCommunicationAdded?: () => void;
  onTaskAdded?: () => void;
}

const CommunicationTools: React.FC<CommunicationToolsProps> = ({
  studentId,
  studentName,
  onCommunicationAdded,
  onTaskAdded,
}) => {
  const { currentUser } = useAuth();
  const { triggerRefresh } = useTaskContext();
  const [activeTab, setActiveTab] = useState<"log" | "email" | "task">("log");
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState<string | null>(null);

  // Log Communication Form
  const [logForm, setLogForm] = useState({
    channel: "phone",
    direction: "outbound",
    subject: "",
    body: "",
  });

  // Email Form
  const [emailForm, setEmailForm] = useState({
    subject: "",
    body: "",
    template: "follow_up",
  });

  // Task Form
  const [taskForm, setTaskForm] = useState({
    title: "",
    notes: "",
    dueDate: "",
    priority: "medium",
  });

  const handleLogCommunication = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setSuccess(null);

    try {
      const communicationData: CommunicationCreate = {
        student_id: studentId,
        channel:
          logForm.channel === "phone"
            ? "call"
            : (logForm.channel as "email" | "sms"),
        direction: logForm.direction as "inbound" | "outbound",
        subject: logForm.subject || undefined,
        body: logForm.body,
      };

      await communicationApiService.createStudentCommunication(
        studentId,
        communicationData
      );

      setSuccess("Communication logged successfully!");
      setLogForm({
        channel: "phone",
        direction: "outbound",
        subject: "",
        body: "",
      });
      onCommunicationAdded?.();

      setTimeout(() => setSuccess(null), 3000);
    } catch (error) {
      console.error("Error logging communication:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleSendEmail = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setSuccess(null);

    try {
      // Mock email sending - just log as communication
      const communicationData: CommunicationCreate = {
        student_id: studentId,
        channel: "email",
        direction: "outbound",
        subject: emailForm.subject,
        body: emailForm.body,
      };

      await communicationApiService.createStudentCommunication(
        studentId,
        communicationData
      );

      setSuccess("Email sent successfully! (Mock)");
      setEmailForm({ subject: "", body: "", template: "follow_up" });
      onCommunicationAdded?.();

      setTimeout(() => setSuccess(null), 3000);
    } catch (error) {
      console.error("Error sending email:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateTask = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setSuccess(null);

    try {
      const taskData: TaskCreate = {
        student_id: studentId,
        assignee_uid: currentUser?.uid || "current_user",
        title: taskForm.title,
        description: taskForm.notes,
        due_at: taskForm.dueDate
          ? new Date(taskForm.dueDate).toISOString()
          : new Date().toISOString(),
        status: "pending",
        priority: taskForm.priority as "low" | "medium" | "high" | "urgent",
      };

      await taskApiService.createTask(taskData);

      setSuccess("Task created successfully!");
      setTaskForm({ title: "", notes: "", dueDate: "", priority: "medium" });
      onTaskAdded?.();
      triggerRefresh(); // Trigger refresh of todo list

      setTimeout(() => setSuccess(null), 3000);
    } catch (error) {
      console.error("Error creating task:", error);
    } finally {
      setLoading(false);
    }
  };

  const getEmailTemplate = (template: string) => {
    const templates = {
      follow_up: {
        subject: `Follow-up: College Application Progress - ${studentName}`,
        body: `Hi ${studentName},\n\nI wanted to follow up on your college application progress. How are things going with your essays and applications?\n\nLet me know if you need any assistance!\n\nBest regards,\n[Your Name]`,
      },
      essay_reminder: {
        subject: `Reminder: Essay Deadline Approaching - ${studentName}`,
        body: `Hi ${studentName},\n\nJust a friendly reminder that your essay deadline is approaching. Do you need any help with your essays?\n\nI'm here to support you!\n\nBest regards,\n[Your Name]`,
      },
      application_check: {
        subject: `Application Status Check - ${studentName}`,
        body: `Hi ${studentName},\n\nI wanted to check in on your application status. Have you submitted all your applications?\n\nLet me know if you need any guidance!\n\nBest regards,\n[Your Name]`,
      },
    };
    return templates[template as keyof typeof templates] || templates.follow_up;
  };

  const applyEmailTemplate = (template: string) => {
    const templateData = getEmailTemplate(template);
    setEmailForm((prev) => ({
      ...prev,
      subject: templateData.subject,
      body: templateData.body,
    }));
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6">
      <div className="flex items-center gap-2 mb-6">
        <MessageSquare className="w-5 h-5 text-primary-600" />
        <h3 className="text-lg font-semibold text-gray-800">
          Communication Tools
        </h3>
      </div>

      {/* Success Message */}
      {success && (
        <div className="mb-4 p-3 bg-green-50 border border-green-200 rounded-lg flex items-center gap-2">
          <CheckCircle className="w-4 h-4 text-green-600" />
          <span className="text-green-800 text-sm">{success}</span>
        </div>
      )}

      {/* Tab Navigation */}
      <div className="flex border-b border-gray-200 mb-6">
        <button
          onClick={() => setActiveTab("log")}
          className={`px-4 py-2 text-sm font-medium border-b-2 transition-colors ${
            activeTab === "log"
              ? "border-primary-500 text-primary-600"
              : "border-transparent text-gray-500 hover:text-gray-700"
          }`}
        >
          <Phone className="w-4 h-4 inline mr-2" />
          Log Communication
        </button>
        <button
          onClick={() => setActiveTab("email")}
          className={`px-4 py-2 text-sm font-medium border-b-2 transition-colors ${
            activeTab === "email"
              ? "border-primary-500 text-primary-600"
              : "border-transparent text-gray-500 hover:text-gray-700"
          }`}
        >
          <Mail className="w-4 h-4 inline mr-2" />
          Send Email
        </button>
        <button
          onClick={() => setActiveTab("task")}
          className={`px-4 py-2 text-sm font-medium border-b-2 transition-colors ${
            activeTab === "task"
              ? "border-primary-500 text-primary-600"
              : "border-transparent text-gray-500 hover:text-gray-700"
          }`}
        >
          <Calendar className="w-4 h-4 inline mr-2" />
          Schedule Task
        </button>
      </div>

      {/* Log Communication Tab */}
      {activeTab === "log" && (
        <form onSubmit={handleLogCommunication} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-semibold text-gray-800 mb-2">
                Communication Channel
              </label>
              <select
                value={logForm.channel}
                onChange={(e) =>
                  setLogForm((prev) => ({ ...prev, channel: e.target.value }))
                }
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              >
                <option value="phone">Phone Call</option>
                <option value="email">Email</option>
                <option value="sms">SMS</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-semibold text-gray-800 mb-2">
                Direction
              </label>
              <select
                value={logForm.direction}
                onChange={(e) =>
                  setLogForm((prev) => ({ ...prev, direction: e.target.value }))
                }
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              >
                <option value="outbound">Outbound (We initiated)</option>
                <option value="inbound">Inbound (Student initiated)</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Subject (Optional)
            </label>
            <input
              type="text"
              value={logForm.subject}
              onChange={(e) =>
                setLogForm((prev) => ({ ...prev, subject: e.target.value }))
              }
              placeholder="e.g., Called to discuss essays"
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Notes
            </label>
            <textarea
              value={logForm.body}
              onChange={(e) =>
                setLogForm((prev) => ({ ...prev, body: e.target.value }))
              }
              placeholder="Describe what was discussed..."
              rows={4}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              required
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center justify-center gap-2"
          >
            {loading ? (
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
            ) : (
              <Plus className="w-4 h-4" />
            )}
            Log Communication
          </button>
        </form>
      )}

      {/* Send Email Tab */}
      {activeTab === "email" && (
        <form onSubmit={handleSendEmail} className="space-y-4">
          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Email Template
            </label>
            <select
              value={emailForm.template}
              onChange={(e) => {
                setEmailForm((prev) => ({ ...prev, template: e.target.value }));
                applyEmailTemplate(e.target.value);
              }}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            >
              <option value="follow_up">Follow-up</option>
              <option value="essay_reminder">Essay Reminder</option>
              <option value="application_check">Application Check</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Subject
            </label>
            <input
              type="text"
              value={emailForm.subject}
              onChange={(e) =>
                setEmailForm((prev) => ({ ...prev, subject: e.target.value }))
              }
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              required
            />
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Message
            </label>
            <textarea
              value={emailForm.body}
              onChange={(e) =>
                setEmailForm((prev) => ({ ...prev, body: e.target.value }))
              }
              rows={6}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              required
            />
          </div>

          <div className="bg-blue-50 border border-blue-200 rounded-lg p-3">
            <div className="flex items-center gap-2 mb-2">
              <AlertCircle className="w-4 h-4 text-blue-600" />
              <span className="text-sm font-medium text-blue-800">
                Mock Email
              </span>
            </div>
            <p className="text-sm text-blue-700">
              This is a mock email system. In production, this would integrate
              with your email service.
            </p>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center justify-center gap-2"
          >
            {loading ? (
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
            ) : (
              <Send className="w-4 h-4" />
            )}
            Send Email (Mock)
          </button>
        </form>
      )}

      {/* Schedule Task Tab */}
      {activeTab === "task" && (
        <form onSubmit={handleCreateTask} className="space-y-4">
          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Task Title
            </label>
            <input
              type="text"
              value={taskForm.title}
              onChange={(e) =>
                setTaskForm((prev) => ({ ...prev, title: e.target.value }))
              }
              placeholder="e.g., Follow up on essay progress"
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              required
            />
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-semibold text-gray-800 mb-2">
                Due Date
              </label>
              <input
                type="datetime-local"
                value={taskForm.dueDate}
                onChange={(e) =>
                  setTaskForm((prev) => ({ ...prev, dueDate: e.target.value }))
                }
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
            <div>
              <label className="block text-sm font-semibold text-gray-800 mb-2">
                Priority
              </label>
              <select
                value={taskForm.priority}
                onChange={(e) =>
                  setTaskForm((prev) => ({ ...prev, priority: e.target.value }))
                }
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              >
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-800 mb-2">
              Notes
            </label>
            <textarea
              value={taskForm.notes}
              onChange={(e) =>
                setTaskForm((prev) => ({ ...prev, notes: e.target.value }))
              }
              placeholder="Additional details about the task..."
              rows={3}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center justify-center gap-2"
          >
            {loading ? (
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
            ) : (
              <Calendar className="w-4 h-4" />
            )}
            Schedule Task
          </button>
        </form>
      )}
    </div>
  );
};

export default CommunicationTools;
