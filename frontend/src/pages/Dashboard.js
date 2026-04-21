import React, { useCallback, useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { useAuth } from "../hooks/useAuth";
import { authService, courseService, dashboardService } from "../services";

const emptyCourse = { name: "", description: "", price: "", folder_id: "" };
const emptyUser = {
  first_name: "",
  last_name: "",
  username: "",
  email: "",
  mob_no: "",
  course_interest: "",
  password: "",
  role: "teacher",
  status: "approved",
};
const emptyMaterial = { title: "", description: "", content: "", resource_link: "" };

const Dashboard = () => {
  const { user, logout, refreshProfile } = useAuth();
  const [summary, setSummary] = useState({});
  const [users, setUsers] = useState([]);
  const [courses, setCourses] = useState([]);
  const [notifications, setNotifications] = useState([]);
  const [selectedCourseId, setSelectedCourseId] = useState("");
  const [feedback, setFeedback] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [courseForm, setCourseForm] = useState(emptyCourse);
  const [userForm, setUserForm] = useState(emptyUser);
  const [materialForm, setMaterialForm] = useState(emptyMaterial);
  const [enrollmentUserId, setEnrollmentUserId] = useState("");
  const [editingCourseId, setEditingCourseId] = useState(null);
  const [editingMaterialId, setEditingMaterialId] = useState(null);

  const isAdmin = user?.role === "admin";
  const canViewUsers = ["admin", "head_teacher", "teacher"].includes(user?.role);
  const canManageCourses = ["admin", "head_teacher", "teacher"].includes(user?.role);

  const loadDashboard = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const requests = [dashboardService.getSummary(), courseService.getAll()];
      if (canViewUsers) {
        requests.push(authService.getUsers());
      }
      if (isAdmin) {
        requests.push(authService.getNotifications());
      }

      const responses = await Promise.all(requests);
      setSummary(responses[0].data.summary || {});
      setCourses(responses[1].data.courses || []);

      let offset = 2;
      if (canViewUsers) {
        setUsers(responses[offset].data.users || []);
        offset += 1;
      } else {
        setUsers([]);
      }

      if (isAdmin) {
        setNotifications(responses[offset].data.notifications || []);
      } else {
        setNotifications([]);
      }
    } catch (err) {
      setError(err.response?.data?.message || "Failed to load dashboard data");
    } finally {
      setLoading(false);
    }
  }, [canViewUsers, isAdmin]);

  useEffect(() => {
    loadDashboard();
  }, [loadDashboard]);

  const handleCreateUser = async (event) => {
    event.preventDefault();
    setFeedback("");
    setError("");
    try {
      await authService.createUser(userForm);
      setFeedback("User created successfully.");
      setUserForm(emptyUser);
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to create user");
    }
  };

  const handleUserStatusChange = async (targetUser, payload) => {
    setFeedback("");
    setError("");
    try {
      await authService.updateUser(targetUser.id, payload);
      setFeedback("User updated successfully.");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to update user");
    }
  };

  const handleCreateCourse = async (event) => {
    event.preventDefault();
    setFeedback("");
    setError("");
    try {
      const payload = {
        ...courseForm,
        price: Number(courseForm.price || 0),
      };
      if (editingCourseId) {
        await courseService.update(editingCourseId, payload);
      } else {
        await courseService.create(payload);
      }
      setCourseForm(emptyCourse);
      setEditingCourseId(null);
      setFeedback(editingCourseId ? "Course updated successfully." : "Course saved successfully.");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to save course");
    }
  };

  const handleDeleteCourse = async (courseId) => {
    setFeedback("");
    setError("");
    try {
      await courseService.remove(courseId);
      setFeedback("Course deleted.");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to delete course");
    }
  };

  const handlePurchase = async (courseId) => {
    setFeedback("");
    setError("");
    try {
      await courseService.purchase(courseId);
      await refreshProfile();
      setFeedback("Course purchased successfully.");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to purchase course");
    }
  };

  const handleCreateMaterial = async (event) => {
    event.preventDefault();
    if (!selectedCourseId) {
      setError("Select a course first");
      return;
    }
    setFeedback("");
    setError("");
    try {
      if (editingMaterialId) {
        await courseService.updateMaterial(editingMaterialId, materialForm);
      } else {
        await courseService.createMaterial(selectedCourseId, materialForm);
      }
      setMaterialForm(emptyMaterial);
      setEditingMaterialId(null);
      setFeedback(editingMaterialId ? "Course material updated." : "Course material added.");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to add material");
    }
  };

  const handleDeleteMaterial = async (materialId) => {
    setFeedback("");
    setError("");
    try {
      await courseService.removeMaterial(materialId);
      setFeedback("Material deleted.");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to delete material");
    }
  };

  const handleEnrollStudent = async (event) => {
    event.preventDefault();
    if (!selectedCourseId || !enrollmentUserId) {
      setError("Choose both course and student");
      return;
    }
    setFeedback("");
    setError("");
    try {
      await courseService.enrollStudent(selectedCourseId, { user_id: Number(enrollmentUserId) });
      setFeedback("Student enrolled successfully.");
      setEnrollmentUserId("");
      loadDashboard();
    } catch (err) {
      setError(err.response?.data?.message || "Failed to enroll student");
    }
  };

  const purchasedCourseIds = new Set(
    (user?.role === "student" ? courses.map((course) => course.id) : []).map(Number)
  );

  const startCourseEdit = (course) => {
    setEditingCourseId(course.id);
    setCourseForm({
      name: course.name || "",
      description: course.description || "",
      price: course.price || "",
      folder_id: course.folder_id || "",
    });
  };

  const startMaterialEdit = (material, courseId) => {
    setSelectedCourseId(String(courseId));
    setEditingMaterialId(material.id);
    setMaterialForm({
      title: material.title || "",
      description: material.description || "",
      content: material.content || "",
      resource_link: material.resource_link || "",
    });
  };

  if (loading) {
    return <div className="page-shell">Loading dashboard...</div>;
  }

  return (
    <div className="page-shell">
      {error ? <div className="alert error">{error}</div> : null}
      {feedback ? <div className="alert success">{feedback}</div> : null}

      <section className="stats-grid">
        {Object.entries(summary).map(([key, value]) => (
          <article className="stat-card" key={key}>
            <p className="stat-label">{key.replaceAll("_", " ")}</p>
            <h2>{String(value)}</h2>
          </article>
        ))}
      </section>

      {isAdmin ? (
        <section className="section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Admin Notifications</p>
              <h2>Pending registration alerts</h2>
            </div>
          </div>
          <div className="stack">
            {notifications.length ? (
              notifications.map((notification) => (
                <article className="card" key={notification.id}>
                  <h3>{notification.title}</h3>
                  <p>{notification.message}</p>
                </article>
              ))
            ) : (
              <div className="empty-state">No notifications right now.</div>
            )}
          </div>
        </section>
      ) : null}

      {(isAdmin || canManageCourses) && (
        <section className="section two-up">
          {isAdmin ? (
            <form className="card form-card" onSubmit={handleCreateUser}>
              <p className="eyebrow">User Management</p>
              <h2>Add user</h2>
              <div className="form-grid">
                {Object.entries(userForm).map(([key, value]) => (
                  <label key={key}>
                    {key.replaceAll("_", " ")}
                    {key === "role" || key === "status" ? (
                      <select
                        value={value}
                        onChange={(event) =>
                          setUserForm((current) => ({ ...current, [key]: event.target.value }))
                        }
                      >
                        {key === "role" ? (
                          <>
                            <option value="teacher">teacher</option>
                            <option value="head_teacher">head_teacher</option>
                            <option value="student">student</option>
                            <option value="admin">admin</option>
                          </>
                        ) : (
                          <>
                            <option value="approved">approved</option>
                            <option value="pending">pending</option>
                            <option value="rejected">rejected</option>
                          </>
                        )}
                      </select>
                    ) : (
                      <input
                        type={key === "password" ? "password" : "text"}
                        value={value}
                        onChange={(event) =>
                          setUserForm((current) => ({ ...current, [key]: event.target.value }))
                        }
                      />
                    )}
                  </label>
                ))}
              </div>
              <button className="btn btn-primary" type="submit">
                Create user
              </button>
            </form>
          ) : null}

          <form className="card form-card" onSubmit={handleCreateCourse}>
            <p className="eyebrow">Course Management</p>
            <h2>{editingCourseId ? "Update course" : "Create course"}</h2>
            <div className="form-grid">
              <label>
                Course name
                <input
                  value={courseForm.name}
                  onChange={(event) =>
                    setCourseForm((current) => ({ ...current, name: event.target.value }))
                  }
                />
              </label>
              <label>
                Price
                <input
                  value={courseForm.price}
                  onChange={(event) =>
                    setCourseForm((current) => ({ ...current, price: event.target.value }))
                  }
                />
              </label>
              <label className="full-span">
                Description
                <textarea
                  rows="3"
                  value={courseForm.description}
                  onChange={(event) =>
                    setCourseForm((current) => ({ ...current, description: event.target.value }))
                  }
                />
              </label>
              <label>
                Folder ID
                <input
                  value={courseForm.folder_id}
                  onChange={(event) =>
                    setCourseForm((current) => ({ ...current, folder_id: event.target.value }))
                  }
                />
              </label>
            </div>
            <button className="btn btn-primary" type="submit">
              {editingCourseId ? "Update course" : "Save course"}
            </button>
            {editingCourseId ? (
              <button
                className="btn btn-secondary"
                onClick={() => {
                  setEditingCourseId(null);
                  setCourseForm(emptyCourse);
                }}
                type="button"
              >
                Cancel editing
              </button>
            ) : null}
          </form>
        </section>
      )}

      {canManageCourses ? (
        <section className="section two-up">
          <form className="card form-card" onSubmit={handleCreateMaterial}>
            <p className="eyebrow">Course Materials</p>
            <h2>{editingMaterialId ? "Update material" : "Add material"}</h2>
            <label>
              Select course
              <select value={selectedCourseId} onChange={(event) => setSelectedCourseId(event.target.value)}>
                <option value="">Choose course</option>
                {courses.map((course) => (
                  <option key={course.id} value={course.id}>
                    {course.name}
                  </option>
                ))}
              </select>
            </label>
            <div className="form-grid">
              <label>
                Title
                <input
                  value={materialForm.title}
                  onChange={(event) =>
                    setMaterialForm((current) => ({ ...current, title: event.target.value }))
                  }
                />
              </label>
              <label>
                Resource Link
                <input
                  value={materialForm.resource_link}
                  onChange={(event) =>
                    setMaterialForm((current) => ({
                      ...current,
                      resource_link: event.target.value,
                    }))
                  }
                />
              </label>
              <label className="full-span">
                Description
                <textarea
                  rows="2"
                  value={materialForm.description}
                  onChange={(event) =>
                    setMaterialForm((current) => ({
                      ...current,
                      description: event.target.value,
                    }))
                  }
                />
              </label>
              <label className="full-span">
                Content
                <textarea
                  rows="4"
                  value={materialForm.content}
                  onChange={(event) =>
                    setMaterialForm((current) => ({ ...current, content: event.target.value }))
                  }
                />
              </label>
            </div>
            <button className="btn btn-primary" type="submit">
              {editingMaterialId ? "Update material" : "Add material"}
            </button>
            {editingMaterialId ? (
              <button
                className="btn btn-secondary"
                onClick={() => {
                  setEditingMaterialId(null);
                  setMaterialForm(emptyMaterial);
                }}
                type="button"
              >
                Cancel editing
              </button>
            ) : null}
          </form>

          {isAdmin ? (
            <form className="card form-card" onSubmit={handleEnrollStudent}>
              <p className="eyebrow">Student Access</p>
              <h2>Assign purchased course</h2>
              <label>
                Course
                <select value={selectedCourseId} onChange={(event) => setSelectedCourseId(event.target.value)}>
                  <option value="">Choose course</option>
                  {courses.map((course) => (
                    <option key={course.id} value={course.id}>
                      {course.name}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                Student
                <select value={enrollmentUserId} onChange={(event) => setEnrollmentUserId(event.target.value)}>
                  <option value="">Choose student</option>
                  {users
                    .filter((entry) => entry.role === "student")
                    .map((student) => (
                      <option key={student.id} value={student.id}>
                        {student.full_name}
                      </option>
                    ))}
                </select>
              </label>
              <button className="btn btn-primary" type="submit">
                Grant access
              </button>
            </form>
          ) : null}
        </section>
      ) : null}

      {canViewUsers ? (
        <section className="section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">User Directory</p>
              <h2>Visible to admin, head teacher, and teacher</h2>
            </div>
          </div>
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Name</th>
                  <th>Role</th>
                  <th>Status</th>
                  <th>Email</th>
                  <th>Mobile</th>
                  {isAdmin ? <th>Actions</th> : null}
                </tr>
              </thead>
              <tbody>
                {users.map((entry) => (
                  <tr key={entry.id}>
                    <td>{entry.full_name}</td>
                    <td>{entry.role}</td>
                    <td>{entry.status}</td>
                    <td>{entry.email}</td>
                    <td>{entry.mob_no || "-"}</td>
                    {isAdmin ? (
                      <td className="action-row">
                        <button
                          className="btn-link"
                          onClick={() => handleUserStatusChange(entry, { status: "approved" })}
                          type="button"
                        >
                          Approve
                        </button>
                        <button
                          className="btn-link"
                          onClick={() => handleUserStatusChange(entry, { status: "rejected" })}
                          type="button"
                        >
                          Reject
                        </button>
                        <button
                          className="btn-link"
                          onClick={() =>
                            handleUserStatusChange(entry, {
                              role: entry.role === "teacher" ? "head_teacher" : "teacher",
                            })
                          }
                          type="button"
                        >
                          Toggle role
                        </button>
                      </td>
                    ) : null}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      ) : null}

      <section className="section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">{user?.role === "student" ? "My Learning" : "Courses"}</p>
            <h2>
              {user?.role === "student"
                ? "Only purchased courses are visible here"
                : "Manage courses and materials"}
            </h2>
          </div>
        </div>
        {courses.length ? (
          <div className="card-grid">
            {courses.map((course) => (
              <Link to={`/courses/course_overview/${course.id}`}>
                <article className="card" key={course.id}>
                  <div className="pill-row">
                    <span className="pill">{course.created_by?.role || "course"}</span>
                    <span className="pill light">Rs. {Number(course.price || 0).toFixed(2)}</span>
                  </div>
                  <h3>{course.name}</h3>
                  <p>{course.description || "No description added yet."}</p>
                  <div className="card-meta">
                    <span>{course.students_count} learners</span>
                    <span>{course.materials_count} materials</span>
                  </div>
                  {user?.role === "student" ? null : (
                    <div className="action-row">
                      <button className="btn btn-secondary" onClick={() => startCourseEdit(course)} type="button">
                        Edit course
                      </button>
                      <button className="btn btn-secondary" onClick={() => handleDeleteCourse(course.id)} type="button">
                        Delete course
                      </button>
                    </div>
                  )}
                </article>
              </Link>
            ))}
          </div>
        ) : user?.role === "student" ? (
          <div className="empty-state">
            You have not purchased a course yet. Visit the home page to browse available options.
          </div>
        ) : (
          <div className="empty-state">No courses yet.</div>
        )}
      </section>

      {user?.role === "student" ? (
        <section className="section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Buy Course</p>
              <h2>Available courses to purchase</h2>
            </div>
          </div>
          <div className="card-grid">
            {courses.length ? (
              <div className="empty-state">
                Purchased courses are shown above. Browse all courses from the home page and use admin
                assignment if you want controlled enrollment.
              </div>
            ) : null}
          </div>
          <Link className="btn btn-primary" to="/courses">
            Browse catalog
          </Link>
        </section>
      ) : null}

      {user?.role === "student" && purchasedCourseIds.size === 0 ? (
        <section className="section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Quick Start</p>
              <h2>Direct purchase from dashboard</h2>
            </div>
          </div>
          <PublicPurchasePanel onPurchase={handlePurchase} />
        </section>
      ) : null}
    </div>
  );
};

const PublicPurchasePanel = ({ onPurchase }) => {
  const [catalog, setCatalog] = useState([]);

  useEffect(() => {
    const loadCatalog = async () => {
      const response = await courseService.getPublic();
      setCatalog(response.data.courses || []);
    };

    loadCatalog();
  }, []);

  if (!catalog.length) {
    return <div className="empty-state">No public courses available yet.</div>;
  }

  return (
    <div className="card-grid">
      {catalog.map((course) => (
        <article className="card" key={course.id}>
          <h3>{course.name}</h3>
          <p>{course.description || "Course details not added yet."}</p>
          <button className="btn btn-primary" onClick={() => onPurchase(course.id)} type="button">
            Purchase course
          </button>
        </article>
      ))}
    </div>
  );
};

export default Dashboard;
