import React, { useState, useEffect, useCallback } from "react";
import { useParams, Link } from "react-router-dom";
import { studentApiService } from "../../services/api/students";
import { interactionApiService } from "../../services/api/interactions";
import { communicationApiService } from "../../services/api/communications";
import { noteApiService } from "../../services/api/notes";
import { collegeApiService } from "../../services/api/colleges";
import {
  Student,
  Interaction,
  Communication,
  Note,
  NoteCreate,
  College,
} from "../../types";
import {
  ArrowLeft,
  User,
  Mail,
  Phone,
  MapPin,
  GraduationCap,
  Calendar,
  MessageSquare,
  FileText,
  Plus,
  Trash2,
  Edit,
  Clock,
  CheckCircle,
  AlertCircle,
  TrendingUp,
  BookOpen,
  Users,
  Target,
  RefreshCw,
  Sparkles,
  Send,
  Inbox,
  PhoneCall,
  Video,
  Calendar as CalendarIcon,
  FileCheck,
  Award,
  ClipboardList,
  Upload,
  UserCheck,
  Mic,
  MicOff,
  DollarSign,
  School,
  Eye,
  Search,
  Star,
  ThumbsUp,
} from "lucide-react";
import CommunicationTools from "./CommunicationTools";
import CollegeList from "./CollegeList";
import UserIcon from "../ui/UserIcon";
import Header from "../layout/Header";

const StudentProfile: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [student, setStudent] = useState<Student | null>(null);
  const [interactions, setInteractions] = useState<Interaction[]>([]);
  const [communications, setCommunications] = useState<Communication[]>([]);
  const [notes, setNotes] = useState<Note[]>([]);
  const [colleges, setColleges] = useState<College[]>([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState<
    "timeline" | "communications" | "notes" | "colleges"
  >("timeline");
  const [showCommunicationTools, setShowCommunicationTools] = useState(false);
  const [regeneratingSummary, setRegeneratingSummary] = useState(false);

  // Form states
  const [newNote, setNewNote] = useState("");
  const [editingNoteId, setEditingNoteId] = useState<string | null>(null);
  const [editingNoteText, setEditingNoteText] = useState("");

  const loadStudent = useCallback(async () => {
    try {
      const studentData = await studentApiService.getStudent(id!);
      setStudent(studentData);
    } catch (error) {
      console.error("Error loading student:", error);
    }
  }, [id]);

  const loadColleges = useCallback(async () => {
    try {
      const collegesData = await collegeApiService.getStudentColleges(id!);
      setColleges(collegesData);
    } catch (error) {
      console.error("Error loading colleges:", error);
    }
  }, [id]);

  const handleRegenerateSummary = async () => {
    if (!student) return;

    try {
      setRegeneratingSummary(true);
      const updatedStudent = await studentApiService.regenerateAiSummary(
        student.id!
      );
      setStudent(updatedStudent);
    } catch (error) {
      console.error("Error regenerating AI summary:", error);
    } finally {
      setRegeneratingSummary(false);
    }
  };

  const loadInteractions = useCallback(async () => {
    try {
      const interactionsData =
        await interactionApiService.getStudentInteractions(id!);
      setInteractions(interactionsData);
    } catch (error) {
      console.error("Error loading interactions:", error);
    }
  }, [id]);

  const loadCommunications = useCallback(async () => {
    try {
      const communicationsData =
        await communicationApiService.getStudentCommunications(id!);
      setCommunications(communicationsData);
    } catch (error) {
      console.error("Error loading communications:", error);
    }
  }, [id]);

  const loadNotes = useCallback(async () => {
    try {
      const notesData = await noteApiService.getStudentNotes(id!);
      setNotes(notesData);
    } catch (error) {
      console.error("Error loading notes:", error);
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    if (id) {
      loadStudent();
      loadInteractions();
      loadCommunications();
      loadNotes();
      loadColleges();
    }
  }, [
    id,
    loadStudent,
    loadInteractions,
    loadCommunications,
    loadNotes,
    loadColleges,
  ]);

  const handleAddNote = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newNote.trim() || !id) return;

    try {
      const noteData: NoteCreate = {
        student_id: id,
        author: "Current User", // TODO: Get from auth context
        text: newNote,
      };

      const createdNote = await noteApiService.createStudentNote(id, noteData);
      setNotes([createdNote, ...notes]);
      setNewNote("");
    } catch (error) {
      console.error("Error creating note:", error);
    }
  };

  const handleDeleteNote = async (noteId: string) => {
    if (!id) return;

    try {
      await noteApiService.deleteStudentNote(id, noteId);
      setNotes(notes.filter((note) => note.id !== noteId));
    } catch (error) {
      console.error("Error deleting note:", error);
    }
  };

  const handleEditNote = (note: Note) => {
    setEditingNoteId(note.id!);
    setEditingNoteText(note.text);
  };

  const handleUpdateNote = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingNoteText.trim() || !id || !editingNoteId) return;

    try {
      const noteData: NoteCreate = {
        student_id: id,
        author: "Current User", // TODO: Get from auth context
        text: editingNoteText,
      };

      const updatedNote = await noteApiService.updateStudentNote(
        id,
        editingNoteId,
        noteData
      );
      setNotes(
        notes.map((note) => (note.id === editingNoteId ? updatedNote : note))
      );
      setEditingNoteId(null);
      setEditingNoteText("");
    } catch (error) {
      console.error("Error updating note:", error);
    }
  };

  const handleCancelEdit = () => {
    setEditingNoteId(null);
    setEditingNoteText("");
  };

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

  const getStatusProgress = (status: string) => {
    switch (status) {
      case "Exploring":
        return 25;
      case "Shortlisting":
        return 50;
      case "Applying":
        return 75;
      case "Submitted":
        return 100;
      default:
        return 0;
    }
  };

  const getInteractionIcon = (type: string) => {
    switch (type) {
      case "login":
        return <User className="w-4 h-4" />;
      case "ai_question":
        return <MessageSquare className="w-4 h-4" />;
      case "document_submit":
        return <FileText className="w-4 h-4" />;
      case "page_view":
        return <Eye className="w-4 h-4" />;
      case "form_submit":
        return <CheckCircle className="w-4 h-4" />;
      case "college_research":
        return <Search className="w-4 h-4" />;
      case "email_sent":
        return <Send className="w-4 h-4" />;
      case "email_received":
        return <Inbox className="w-4 h-4" />;
      case "call_made":
        return <PhoneCall className="w-4 h-4" />;
      case "call_received":
        return <Phone className="w-4 h-4" />;
      case "meeting_scheduled":
        return <CalendarIcon className="w-4 h-4" />;
      case "meeting_completed":
        return <Video className="w-4 h-4" />;
      case "application_started":
        return <ClipboardList className="w-4 h-4" />;
      case "application_submitted":
        return <FileCheck className="w-4 h-4" />;
      case "scholarship_applied":
        return <Award className="w-4 h-4" />;
      case "test_scheduled":
        return <Calendar className="w-4 h-4" />;
      case "test_completed":
        return <CheckCircle className="w-4 h-4" />;
      case "portfolio_uploaded":
        return <Upload className="w-4 h-4" />;
      case "recommendation_requested":
        return <UserCheck className="w-4 h-4" />;
      case "recommendation_received":
        return <ThumbsUp className="w-4 h-4" />;
      case "interview_scheduled":
        return <Mic className="w-4 h-4" />;
      case "interview_completed":
        return <MicOff className="w-4 h-4" />;
      case "decision_received":
        return <Star className="w-4 h-4" />;
      case "deposit_paid":
        return <DollarSign className="w-4 h-4" />;
      case "orientation_registered":
        return <School className="w-4 h-4" />;
      default:
        return <Clock className="w-4 h-4" />;
    }
  };

  const getCommunicationIcon = (channel: string) => {
    switch (channel) {
      case "email":
        return <Mail className="w-4 h-4" />;
      case "sms":
        return <MessageSquare className="w-4 h-4" />;
      case "call":
        return <Phone className="w-4 h-4" />;
      case "meeting":
        return <User className="w-4 h-4" />;
      case "chat":
        return <MessageSquare className="w-4 h-4" />;
      default:
        return <MessageSquare className="w-4 h-4" />;
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading student profile...</p>
        </div>
      </div>
    );
  }

  if (!student) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <AlertCircle className="w-12 h-12 text-red-500 mx-auto mb-4" />
          <h2 className="text-xl font-semibold text-gray-800 mb-2">
            Student Not Found
          </h2>
          <p className="text-gray-600 mb-4">
            The student you're looking for doesn't exist.
          </p>
          <Link
            to="/"
            className="text-blue-600 hover:text-blue-800 font-semibold"
          >
            ← Back to Student Directory
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Header title={`${student.name}`} subtitle="Student Profile" />

        {/* Back Button */}
        <div className="mb-8">
          <Link
            to="/"
            className="inline-flex items-center text-blue-600 hover:text-blue-800 mb-4"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to Student Directory
          </Link>

          <div className="bg-white rounded-lg shadow-sm p-6">
            <div className="flex items-start justify-between">
              <div className="flex items-center space-x-4">
                <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center">
                  <UserIcon className="w-8 h-8 text-blue-600" />
                </div>
                <div>
                  <h1 className="text-2xl font-semibold text-gray-800">
                    {student.name}
                  </h1>
                  <p className="text-gray-600">{student.email}</p>
                  <div className="flex items-center space-x-4 mt-2">
                    <span
                      className={`px-3 py-1 rounded-full text-sm font-semibold ${getStatusColor(
                        student.status
                      )}`}
                    >
                      {student.status}
                    </span>
                    {student.phone && (
                      <span className="text-gray-600 flex items-center">
                        <Phone className="w-4 h-4 mr-1" />
                        {student.phone}
                      </span>
                    )}
                  </div>
                </div>
              </div>
            </div>

            {/* Progress Bar */}
            <div className="mt-6">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm font-semibold text-gray-800">
                  Application Progress
                </span>
                <span className="text-sm text-gray-600">
                  {getStatusProgress(student.status)}%
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div
                  className="bg-blue-600 h-2 rounded-full transition-all duration-300"
                  style={{ width: `${getStatusProgress(student.status)}%` }}
                ></div>
              </div>
              <div className="mt-2 text-xs text-gray-500">
                Status is automatically calculated based on your college list
                progress
              </div>
            </div>
          </div>
        </div>

        {/* Basic Information */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-1">
            <div className="bg-white rounded-lg shadow-sm p-6">
              <div className="flex items-center mb-4">
                <div className="p-2 bg-gradient-to-r from-blue-500 to-blue-600 rounded-lg text-white mr-3">
                  <UserIcon className="h-6 w-6" />
                </div>
                <h3 className="text-lg font-semibold text-gray-800">
                  Basic Information
                </h3>
              </div>
              <div className="space-y-4">
                <div className="flex items-center">
                  <Mail className="w-5 h-5 text-gray-400 mr-3" />
                  <div>
                    <p className="text-sm text-gray-600">Email</p>
                    <p className="font-semibold text-gray-800">
                      {student.email}
                    </p>
                  </div>
                </div>

                {student.phone && (
                  <div className="flex items-center">
                    <Phone className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">Phone</p>
                      <p className="font-semibold text-gray-800">
                        {student.phone}
                      </p>
                    </div>
                  </div>
                )}

                {student.grade && (
                  <div className="flex items-center">
                    <GraduationCap className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">Grade</p>
                      <p className="font-semibold text-gray-800">
                        {student.grade}
                      </p>
                    </div>
                  </div>
                )}

                {student.last_active && (
                  <div className="flex items-center">
                    <Calendar className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">Last Active</p>
                      <p className="font-semibold text-gray-800">
                        {new Date(student.last_active).toLocaleDateString()}
                      </p>
                    </div>
                  </div>
                )}

                {student.tags.length > 0 && (
                  <div>
                    <p className="text-sm text-gray-600 mb-2">Tags</p>
                    <div className="flex flex-wrap gap-2">
                      {student.tags.map((tag: string, index: number) => (
                        <span
                          key={index}
                          className="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded"
                        >
                          {tag}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>

            {/* Academic Profile */}
            <div className="bg-white rounded-lg shadow-sm p-6 mt-6">
              <div className="flex items-center mb-4">
                <div className="p-2 bg-gradient-to-r from-blue-500 to-blue-600 rounded-lg text-white mr-3">
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    width="24"
                    height="24"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    className="lucide lucide-book-open h-6 w-6"
                  >
                    <path d="M12 7v14"></path>
                    <path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"></path>
                  </svg>
                </div>
                <h3 className="text-lg font-semibold text-gray-800">
                  Academic Profile
                </h3>
              </div>
              <div className="space-y-4">
                {student.gpa && (
                  <div className="flex items-center">
                    <TrendingUp className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">GPA</p>
                      <p className="font-semibold text-gray-800">
                        {student.gpa}
                      </p>
                    </div>
                  </div>
                )}

                {student.school_year && (
                  <div className="flex items-center">
                    <User className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">School Year</p>
                      <p className="font-semibold text-gray-800">
                        {student.school_year}
                      </p>
                    </div>
                  </div>
                )}

                {student.preferred_majors &&
                  student.preferred_majors.length > 0 && (
                    <div className="flex items-start">
                      <BookOpen className="w-5 h-5 text-gray-400 mr-3 mt-1" />
                      <div>
                        <p className="text-sm text-gray-600">
                          Preferred Majors
                        </p>
                        <div className="flex flex-wrap gap-1 mt-1">
                          {student.preferred_majors.map(
                            (major: string, index: number) => (
                              <span
                                key={index}
                                className="inline-flex items-center px-2 py-1 rounded-full text-xs bg-blue-100 text-blue-800"
                              >
                                {major}
                              </span>
                            )
                          )}
                        </div>
                      </div>
                    </div>
                  )}

                {student.preferred_states &&
                  student.preferred_states.length > 0 && (
                    <div className="flex items-start">
                      <MapPin className="w-5 h-5 text-gray-400 mr-3 mt-1" />
                      <div>
                        <p className="text-sm text-gray-600">
                          Preferred States
                        </p>
                        <div className="flex flex-wrap gap-1 mt-1">
                          {student.preferred_states.map(
                            (state: string, index: number) => (
                              <span
                                key={index}
                                className="inline-flex items-center px-2 py-1 rounded-full text-xs bg-green-100 text-green-800"
                              >
                                {state}
                              </span>
                            )
                          )}
                        </div>
                      </div>
                    </div>
                  )}

                {student.class_size_preference && (
                  <div className="flex items-center">
                    <Users className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">
                        Class Size Preference
                      </p>
                      <p className="font-semibold text-gray-800">
                        {student.class_size_preference}
                      </p>
                    </div>
                  </div>
                )}

                {student.tuition_budget && (
                  <div className="flex items-center">
                    <Target className="w-5 h-5 text-gray-400 mr-3" />
                    <div>
                      <p className="text-sm text-gray-600">Tuition Budget</p>
                      <p className="font-semibold text-gray-800">
                        ${student.tuition_budget.toLocaleString()}/year
                      </p>
                    </div>
                  </div>
                )}

                {/* Test Scores */}
                {(student.act_score ||
                  student.sat_score ||
                  student.sat_english ||
                  student.sat_math) && (
                  <div className="border-t pt-4">
                    <p className="text-sm text-gray-600 mb-2">Test Scores</p>
                    <div className="grid grid-cols-2 gap-4">
                      {student.act_score && (
                        <div className="flex items-center">
                          <Target className="w-4 h-4 text-gray-400 mr-2" />
                          <span className="text-sm text-gray-600">ACT:</span>
                          <span className="font-semibold text-gray-800 ml-1">
                            {student.act_score}
                          </span>
                        </div>
                      )}
                      {student.sat_score && (
                        <div className="flex items-center">
                          <Target className="w-4 h-4 text-gray-400 mr-2" />
                          <span className="text-sm text-gray-600">SAT:</span>
                          <span className="font-semibold text-gray-800 ml-1">
                            {student.sat_score}
                          </span>
                        </div>
                      )}
                      {student.sat_english && (
                        <div className="flex items-center">
                          <BookOpen className="w-4 h-4 text-gray-400 mr-2" />
                          <span className="text-sm text-gray-600">
                            SAT English:
                          </span>
                          <span className="font-semibold text-gray-800 ml-1">
                            {student.sat_english}
                          </span>
                        </div>
                      )}
                      {student.sat_math && (
                        <div className="flex items-center">
                          <BookOpen className="w-4 h-4 text-gray-400 mr-2" />
                          <span className="text-sm text-gray-600">
                            SAT Math:
                          </span>
                          <span className="font-semibold text-gray-800 ml-1">
                            {student.sat_math}
                          </span>
                        </div>
                      )}
                    </div>
                  </div>
                )}
              </div>
            </div>

            {/* AI Summary */}
            <div className="bg-white rounded-lg shadow-sm p-6 mt-6">
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center">
                  <div className="p-2 bg-gradient-to-r from-purple-500 to-purple-600 rounded-lg text-white mr-3">
                    <Sparkles className="h-6 w-6" />
                  </div>
                  <h3 className="text-lg font-semibold text-gray-800">
                    AI Summary
                  </h3>
                </div>
                <button
                  onClick={handleRegenerateSummary}
                  disabled={regeneratingSummary}
                  className="flex items-center gap-2 px-3 py-1 text-sm bg-purple-100 text-purple-700 rounded-lg hover:bg-purple-200 disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  <RefreshCw
                    className={`w-4 h-4 ${
                      regeneratingSummary ? "animate-spin" : ""
                    }`}
                  />
                  {regeneratingSummary ? "Regenerating..." : "Regenerate"}
                </button>
              </div>
              <div className="space-y-4">
                {student.ai_summary ? (
                  <div className="bg-gray-50 rounded-lg p-4">
                    <p className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                      {student.ai_summary}
                    </p>
                  </div>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    <Sparkles className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                    <p className="mb-4">No AI summary available</p>
                    <button
                      onClick={handleRegenerateSummary}
                      disabled={regeneratingSummary}
                      className="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 mx-auto"
                    >
                      <RefreshCw
                        className={`w-4 h-4 ${
                          regeneratingSummary ? "animate-spin" : ""
                        }`}
                      />
                      {regeneratingSummary
                        ? "Generating..."
                        : "Generate Summary"}
                    </button>
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Main Content */}
          <div className="lg:col-span-2">
            {/* Tabs */}
            <div className="bg-white rounded-lg shadow-sm">
              <div className="border-b border-gray-200">
                <nav className="-mb-px flex space-x-8 px-6">
                  {[
                    {
                      id: "timeline",
                      label: "Interaction Timeline",
                      count: interactions.length,
                    },
                    {
                      id: "communications",
                      label: "Communication Log",
                      count: communications.length,
                    },
                    {
                      id: "notes",
                      label: "Internal Notes",
                      count: notes.length,
                    },
                    {
                      id: "colleges",
                      label: "College List",
                      count: colleges.length,
                    },
                  ].map((tab) => (
                    <button
                      key={tab.id}
                      onClick={() => setActiveTab(tab.id as any)}
                      className={`py-4 px-1 border-b-2 font-semibold text-sm ${
                        activeTab === tab.id
                          ? "border-blue-500 text-blue-600"
                          : "border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300"
                      }`}
                    >
                      {tab.label} ({tab.count})
                    </button>
                  ))}
                </nav>
              </div>

              <div className="p-6">
                {/* Interaction Timeline */}
                {activeTab === "timeline" && (
                  <div>
                    <div className="flex items-center justify-between mb-6">
                      <h3 className="text-lg font-semibold text-gray-800">
                        Interaction Timeline
                      </h3>
                      <button className="text-blue-600 hover:text-blue-800 font-semibold text-sm">
                        <Plus className="w-4 h-4 inline mr-1" />
                        Add Interaction
                      </button>
                    </div>

                    <div className="space-y-4">
                      {interactions.map((interaction) => (
                        <div
                          key={interaction.id}
                          className="flex items-start space-x-3 p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
                        >
                          <div className="flex-shrink-0 w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
                            {getInteractionIcon(interaction.type)}
                          </div>
                          <div className="flex-1">
                            <div className="flex items-center justify-between">
                              <p className="font-semibold text-gray-800 capitalize">
                                {interaction.type.replace(/_/g, " ")}
                              </p>
                              <span className="text-sm text-gray-500">
                                {new Date(
                                  interaction.timestamp
                                ).toLocaleString()}
                              </span>
                            </div>
                            {interaction.message && (
                              <p className="text-gray-600 mt-1">
                                {interaction.message}
                              </p>
                            )}
                            {interaction.meta &&
                              Object.keys(interaction.meta).length > 0 && (
                                <div className="mt-2 flex flex-wrap gap-2">
                                  {Object.entries(interaction.meta).map(
                                    ([key, value]) => (
                                      <span
                                        key={key}
                                        className="inline-flex items-center px-2 py-1 rounded-full text-xs bg-blue-50 text-blue-700"
                                      >
                                        <span className="font-medium">
                                          {key.replace(/_/g, " ")}:
                                        </span>
                                        <span className="ml-1">
                                          {String(value)}
                                        </span>
                                      </span>
                                    )
                                  )}
                                </div>
                              )}
                          </div>
                        </div>
                      ))}

                      {interactions.length === 0 && (
                        <div className="text-center py-8 text-gray-500">
                          <Clock className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                          <p>No interactions recorded yet</p>
                        </div>
                      )}
                    </div>
                  </div>
                )}

                {/* Communication Log */}
                {activeTab === "communications" && (
                  <div>
                    <div className="flex items-center justify-between mb-6">
                      <h3 className="text-lg font-semibold text-gray-800">
                        Communication Log
                      </h3>
                      <button
                        onClick={() => setShowCommunicationTools(true)}
                        className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 flex items-center gap-2 font-semibold"
                      >
                        <Plus className="w-4 h-4" />
                        Add Communication
                      </button>
                    </div>

                    <div className="space-y-4">
                      {communications.map((comm) => (
                        <div
                          key={comm.id}
                          className="border border-gray-200 rounded-lg p-4"
                        >
                          <div className="flex items-start justify-between mb-2">
                            <div className="flex items-center space-x-2">
                              {getCommunicationIcon(comm.channel)}
                              <span className="font-semibold text-gray-800 capitalize">
                                {comm.channel}
                              </span>
                              <span
                                className={`px-2 py-1 text-xs rounded-full ${
                                  comm.direction === "inbound"
                                    ? "bg-green-100 text-green-800"
                                    : "bg-blue-100 text-blue-800"
                                }`}
                              >
                                {comm.direction}
                              </span>
                            </div>
                            <span className="text-sm text-gray-500">
                              {new Date(comm.timestamp).toLocaleString()}
                            </span>
                          </div>

                          {comm.subject && (
                            <p className="font-semibold text-gray-800 mb-2">
                              {comm.subject}
                            </p>
                          )}

                          <p className="text-gray-600">{comm.body}</p>
                        </div>
                      ))}

                      {communications.length === 0 && (
                        <div className="text-center py-8 text-gray-500">
                          <MessageSquare className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                          <p>No communications recorded yet</p>
                        </div>
                      )}
                    </div>
                  </div>
                )}

                {/* Notes */}
                {activeTab === "notes" && (
                  <div>
                    <div className="flex items-center justify-between mb-6">
                      <h3 className="text-lg font-semibold text-gray-800">
                        Internal Notes
                      </h3>
                    </div>

                    {/* Add Note Form */}
                    <form onSubmit={handleAddNote} className="mb-6">
                      <div className="flex space-x-2">
                        <input
                          type="text"
                          value={newNote}
                          onChange={(e) => setNewNote(e.target.value)}
                          placeholder="Add a note..."
                          className="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                        />
                        <button
                          type="submit"
                          className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        >
                          Add
                        </button>
                      </div>
                    </form>

                    <div className="space-y-4">
                      {notes.map((note) => (
                        <div
                          key={note.id}
                          className="border border-gray-200 rounded-lg p-4"
                        >
                          {editingNoteId === note.id ? (
                            // Edit mode
                            <form onSubmit={handleUpdateNote}>
                              <div className="flex items-start justify-between mb-2">
                                <div className="flex items-center space-x-2">
                                  <span className="font-semibold text-gray-800">
                                    {note.author}
                                  </span>
                                  <span className="text-sm text-gray-500">
                                    {new Date(note.timestamp).toLocaleString()}
                                  </span>
                                </div>
                                <div className="flex space-x-2">
                                  <button
                                    type="submit"
                                    className="text-green-600 hover:text-green-800"
                                  >
                                    <CheckCircle className="w-4 h-4" />
                                  </button>
                                  <button
                                    type="button"
                                    onClick={handleCancelEdit}
                                    className="text-gray-600 hover:text-gray-800"
                                  >
                                    <AlertCircle className="w-4 h-4" />
                                  </button>
                                </div>
                              </div>
                              <textarea
                                value={editingNoteText}
                                onChange={(e) =>
                                  setEditingNoteText(e.target.value)
                                }
                                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
                                rows={3}
                                placeholder="Edit note..."
                              />
                            </form>
                          ) : (
                            // View mode
                            <>
                              <div className="flex items-start justify-between mb-2">
                                <div className="flex items-center space-x-2">
                                  <span className="font-semibold text-gray-800">
                                    {note.author}
                                  </span>
                                  <span className="text-sm text-gray-500">
                                    {new Date(note.timestamp).toLocaleString()}
                                  </span>
                                  {note.updated_at && (
                                    <span className="text-xs text-gray-400">
                                      (edited{" "}
                                      {new Date(
                                        note.updated_at
                                      ).toLocaleString()}
                                      )
                                    </span>
                                  )}
                                </div>
                                <div className="flex space-x-2">
                                  <button
                                    onClick={() => handleEditNote(note)}
                                    className="text-blue-600 hover:text-blue-800"
                                  >
                                    <Edit className="w-4 h-4" />
                                  </button>
                                  <button
                                    onClick={() => handleDeleteNote(note.id!)}
                                    className="text-red-600 hover:text-red-800"
                                  >
                                    <Trash2 className="w-4 h-4" />
                                  </button>
                                </div>
                              </div>
                              <p className="text-gray-600">{note.text}</p>
                            </>
                          )}
                        </div>
                      ))}

                      {notes.length === 0 && (
                        <div className="text-center py-8 text-gray-500">
                          <FileText className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                          <p>No notes yet</p>
                        </div>
                      )}
                    </div>
                  </div>
                )}

                {/* Colleges */}
                {activeTab === "colleges" && student && student.id && (
                  <div>
                    <CollegeList studentId={student.id} />
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* Communication Tools Modal */}
        {showCommunicationTools && student && student.id && (
          <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <div className="bg-white rounded-lg shadow-xl max-w-4xl w-full mx-4 max-h-[90vh] overflow-y-auto">
              <div className="flex items-center justify-between p-6 border-b border-gray-200">
                <h3 className="text-lg font-semibold text-gray-800">
                  Communication Tools
                </h3>
                <button
                  onClick={() => setShowCommunicationTools(false)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  <svg
                    className="w-6 h-6"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M6 18L18 6M6 6l12 12"
                    />
                  </svg>
                </button>
              </div>
              <div className="p-6">
                <CommunicationTools
                  studentId={student.id}
                  studentName={student.name}
                  onCommunicationAdded={() => {
                    loadCommunications();
                    loadInteractions();
                    setShowCommunicationTools(false);
                    // Refresh the student directory to update insights
                    if ((window as any).refreshStudentDirectory) {
                      (window as any).refreshStudentDirectory();
                    }
                  }}
                  onTaskAdded={() => {
                    setShowCommunicationTools(false);
                  }}
                />
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default StudentProfile;
