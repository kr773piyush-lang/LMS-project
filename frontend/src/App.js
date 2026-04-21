import React from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";

import ProtectedRoute from "./components/ProtectedRoute";
import { AuthProvider } from "./context/AuthContext";
import Dashboard from "./pages/Dashboard";
import Home from "./pages/Home";
import Login from "./pages/Login";
import Register from "./pages/Register";
import "./styles/index.css";
import navBar from "./components/Navbar";
import Navbar from "./components/Navbar";
import Course from "./pages/Course";
import About from "./pages/About";
import Contact from "./pages/ContactUs";
import CourseOverview from "./pages/CourseOverview";

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/courses" element={<Course />} />
          <Route path="/about" element={<About />} />
          <Route path="/contactUs" element={<Contact />} />
          <Route path="/courses/course_overview/:id" element={
            <ProtectedRoute>
            <CourseOverview />
            </ProtectedRoute>} />
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            }
          />
          <Route path="*" element={<Navigate replace to="/" />} />
        </Routes>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
