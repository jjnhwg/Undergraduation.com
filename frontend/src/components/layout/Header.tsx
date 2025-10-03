import React from "react";
import { Link } from "react-router-dom";
import { LogOut, User } from "lucide-react";
import undergradLogo from "../../assets/undergradlogo.png";
import { useAuth } from "../../contexts/AuthContext";

interface HeaderProps {
  title: string;
  subtitle?: string;
  showAddButton?: boolean;
  addButtonText?: string;
  addButtonLink?: string;
}

const Header: React.FC<HeaderProps> = ({
  title,
  subtitle,
  showAddButton = false,
  addButtonText = "Add Student",
  addButtonLink = "/students/new",
}) => {
  const { adminUser, logout } = useAuth();

  const handleLogout = async () => {
    try {
      await logout();
    } catch (error) {
      console.error("Logout error:", error);
    }
  };

  return (
    <div className="flex items-center justify-between mb-8">
      <div className="flex items-center">
        <Link to="/" className="flex items-center">
          <img
            src={undergradLogo}
            alt="Undergraduation Logo"
            className="h-12 w-auto mr-4"
          />
        </Link>
        <div className="flex-1">
          <h1 className="text-3xl font-semibold text-gray-800">{title}</h1>
          {subtitle && <p className="text-gray-600 mt-1">{subtitle}</p>}
        </div>
      </div>

      <div className="flex items-center gap-4">
        {showAddButton && (
          <Link
            to={addButtonLink}
            className="bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 flex items-center gap-2"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M12 4v16m8-8H4"
              />
            </svg>
            {addButtonText}
          </Link>
        )}

        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 text-sm text-gray-600">
            <User className="w-4 h-4" />
            <span>{adminUser?.name}</span>
            <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded">
              {adminUser?.role}
            </span>
          </div>
          <button
            onClick={handleLogout}
            className="flex items-center gap-2 text-sm text-gray-600 hover:text-gray-800 transition-colors"
          >
            <LogOut className="w-4 h-4" />
            Logout
          </button>
        </div>
      </div>
    </div>
  );
};

export default Header;
