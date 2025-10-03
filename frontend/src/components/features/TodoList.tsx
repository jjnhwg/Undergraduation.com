import React, { useState, useEffect } from "react";
import { CheckCircle, Clock, AlertCircle, Trash2, ArrowLeft } from "lucide-react";
import { Link } from "react-router-dom";
import { taskApiService } from "../../services/api/tasks";
import { Task } from "../../types";
import { useTaskContext } from "../../contexts/TaskContext";
import Header from "../layout/Header";

const TodoList: React.FC = () => {
  const { refreshTrigger } = useTaskContext();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadTasks();
  }, [refreshTrigger]);

  const loadTasks = async () => {
    try {
      const tasksData = await taskApiService.getTasks();
      setTasks(tasksData);
    } catch (error) {
      console.error("Error loading tasks:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleCompleteTask = async (taskId: string) => {
    try {
      await taskApiService.updateTask(taskId, { status: "completed" });
      loadTasks();
    } catch (error) {
      console.error("Error completing task:", error);
    }
  };

  const handleDeleteTask = async (taskId: string) => {
    if (window.confirm("Are you sure you want to delete this task?")) {
      try {
        await taskApiService.deleteTask(taskId);
        loadTasks();
      } catch (error) {
        console.error("Error deleting task:", error);
      }
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case "completed":
        return <CheckCircle className="w-4 h-4 text-green-600" />;
      case "in_progress":
        return <Clock className="w-4 h-4 text-blue-600" />;
      case "pending":
        return <AlertCircle className="w-4 h-4 text-yellow-600" />;
      default:
        return <AlertCircle className="w-4 h-4 text-gray-600" />;
    }
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString();
  };

  const isOverdue = (dueDate: string) => {
    return new Date(dueDate) < new Date();
  };

  if (loading) {
    return (
      <div className="text-center py-8">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto"></div>
        <p className="mt-2 text-gray-600">Loading tasks...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Header title="Admin To-Do List" />
        
        {/* Back Button */}
        <div className="mb-6">
          <Link
            to="/"
            className="inline-flex items-center text-blue-600 hover:text-blue-800 mb-4"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to Student Directory
          </Link>
        </div>

        <div className="bg-white rounded-lg shadow-sm p-6">
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center space-x-4 text-sm text-gray-500">
              <span className="bg-blue-100 text-blue-800 px-2 py-1 rounded-full">
                {tasks.filter((task) => task.status === "pending").length}{" "}
                pending
              </span>
              <span className="bg-yellow-100 text-yellow-800 px-2 py-1 rounded-full">
                {tasks.filter((task) => task.status === "in_progress").length}{" "}
                in progress
              </span>
              <span className="bg-green-100 text-green-800 px-2 py-1 rounded-full">
                {tasks.filter((task) => task.status === "completed").length}{" "}
                completed
              </span>
            </div>
          </div>

          {tasks.length === 0 ? (
            <div className="text-center py-12 text-gray-500">
              <AlertCircle className="w-16 h-16 mx-auto mb-4 text-gray-300" />
              <p className="text-lg">No tasks scheduled yet</p>
              <p className="text-sm mt-2">
                Tasks will appear here when they are created
              </p>
            </div>
          ) : (
            <div className="space-y-4">
              {tasks.map((task) => (
                <div
                  key={task.id}
                  className={`border rounded-xl p-5 transition-all duration-200 hover:shadow-md ${
                    task.status === "completed"
                      ? "bg-gray-50 opacity-75 border-gray-200"
                      : isOverdue(task.due_at) && (task.status as string) !== "completed"
                      ? "bg-red-50 border-red-200"
                      : "bg-white border-gray-200 hover:border-gray-300"
                  }`}
                >
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-3">
                        {getStatusIcon(task.status)}
                        <h3 className="font-semibold text-gray-800 text-lg">
                          {task.title}
                        </h3>
                        {(task.status as string) !== "completed" &&
                          isOverdue(task.due_at) && (
                            <span className="bg-red-100 text-red-800 text-xs font-medium px-2 py-1 rounded-full">
                              OVERDUE
                            </span>
                          )}
                      </div>

                      {task.description && (
                        <p className="text-gray-600 text-sm mb-3 leading-relaxed">
                          {task.description}
                        </p>
                      )}

                      <div className="flex flex-wrap items-center gap-4 text-sm">
                        <div className="flex items-center space-x-2">
                          <span className="text-gray-500">Due:</span>
                          <span
                            className={`font-medium ${
                              isOverdue(task.due_at) &&
                              (task.status as string) !== "completed"
                                ? "text-red-600"
                                : "text-gray-700"
                            }`}
                          >
                            {formatDate(task.due_at)}
                          </span>
                        </div>

                        <div className="flex items-center space-x-2">
                          <span className="text-gray-500">Student:</span>
                          <span className="font-medium text-gray-700">
                            {task.student_name || "Unknown Student"}
                          </span>
                          {task.student_email && (
                            <span className="text-gray-400 text-xs">
                              ({task.student_email})
                            </span>
                          )}
                          {!task.student_name && (
                            <span className="text-gray-400 text-xs">
                              (ID: {task.student_id})
                            </span>
                          )}
                        </div>

                        {task.priority && (
                          <span
                            className={`px-3 py-1 rounded-full text-xs font-medium ${
                              task.priority === "urgent"
                                ? "bg-red-100 text-red-800"
                                : task.priority === "high"
                                ? "bg-orange-100 text-orange-800"
                                : task.priority === "medium"
                                ? "bg-yellow-100 text-yellow-800"
                                : "bg-green-100 text-green-800"
                            }`}
                          >
                            {task.priority.toUpperCase()}
                          </span>
                        )}
                      </div>
                    </div>

                    <div className="flex items-center space-x-2 ml-6">
                      {(task.status as string) !== "completed" && (
                        <button
                          onClick={() => handleCompleteTask(task.id!)}
                          className="p-2 text-green-600 hover:text-green-800 hover:bg-green-50 rounded-lg transition-colors"
                          title="Mark as completed"
                        >
                          <CheckCircle className="w-5 h-5" />
                        </button>
                      )}

                      <button
                        onClick={() => handleDeleteTask(task.id!)}
                        className="p-2 text-red-600 hover:text-red-800 hover:bg-red-50 rounded-lg transition-colors"
                        title="Delete task"
                      >
                        <Trash2 className="w-5 h-5" />
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default TodoList;
