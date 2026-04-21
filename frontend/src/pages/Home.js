import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { useAuth } from "../hooks/useAuth";
import { courseService } from "../services";

const Home = () => {
  const { isAuthenticated, user } = useAuth();
  const [courses, setCourses] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadCourses = async () => {
      try {
        const response = await courseService.getPublic();
        setCourses(response.data.courses || []);
      } finally {
        setLoading(false);
      }
    };

    loadCourses();
  }, []);

  return (
    <div className="page-shell">
      <section className="section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">Course Catalog</p>
            <h2>Public course preview</h2>
          </div>
        </div>
        {loading ? (
          <div className="empty-state">Loading courses...</div>
        ) : courses.length ? (
          <div className="card-grid">
            {courses.map((course) => (
              <article className="card" key={course.id}>
                <div className="pill-row">
                  <span className="pill">Course</span>
                  <span className="pill light">Rs. {Number(course.price || 0).toFixed(2)}</span>
                </div>
                <h3>{course.name}</h3>
                <p>{course.description || "Course details will appear here."}</p>
                <div className="card-meta">
                  <span>{course.materials_count} materials</span>
                  <span>{course.students_count} students</span>
                </div>
              </article>
            ))}
          </div>
        ) : (
          <div className="empty-state">No courses yet. Admin or teachers can add them from the dashboard.</div>
        )}
      </section>
    </div>
  );
};

export default Home;
