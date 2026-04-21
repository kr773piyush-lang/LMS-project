import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import { useAuth } from "../hooks/useAuth";

const Register = () => {
  const navigate = useNavigate();
  const { register, isLoading, error, setError } = useAuth();
  const [success, setSuccess] = useState("");
  const [formData, setFormData] = useState({
    first_name: "",
    last_name: "",
    username: "",
    email: "",
    mob_no: "",
    course_interest: "",
    password: "",
    confirmPassword: "",
  });

  const handleChange = (event) => {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
    setSuccess("");
    if (error) {
      setError(null);
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (formData.password !== formData.confirmPassword) {
      setError("Passwords do not match");
      return;
    }

    try {
      await register({
        first_name: formData.first_name,
        last_name: formData.last_name,
        username: formData.username,
        email: formData.email,
        mob_no: formData.mob_no,
        course_interest: formData.course_interest,
        password: formData.password,
      });
      setSuccess("Registration completed. Your account is pending admin approval.");
      setTimeout(() => navigate("/login"), 1800);
    } catch (err) {
      return err;
    }
  };

  return (
    <div className="auth-shell">
      <div className="auth-card wide">
        <p className="eyebrow">Student Registration</p>
        <h1>Create your learning account</h1>
        <p className="auth-copy">
          Every new registration is automatically created as a student with pending status. An
          admin must approve the account before login is allowed.
        </p>
        {error ? <div className="alert error">{error}</div> : null}
        {success ? <div className="alert success">{success}</div> : null}
        <form className="auth-form two-column" onSubmit={handleSubmit}>
          <label>
            First Name
            <input name="first_name" value={formData.first_name} onChange={handleChange} />
          </label>
          <label>
            Last Name
            <input name="last_name" value={formData.last_name} onChange={handleChange} />
          </label>
          <label>
            Username
            <input name="username" value={formData.username} onChange={handleChange} />
          </label>
          <label>
            Email
            <input name="email" type="email" value={formData.email} onChange={handleChange} />
          </label>
          <label>
            Mobile Number
            <input name="mob_no" value={formData.mob_no} onChange={handleChange} />
          </label>
          <label>
            Preferred Course
            <input
              name="course_interest"
              value={formData.course_interest}
              onChange={handleChange}
              placeholder="Example: Spoken English"
            />
          </label>
          <label>
            Password
            <input name="password" type="password" value={formData.password} onChange={handleChange} />
          </label>
          <label>
            Confirm Password
            <input
              name="confirmPassword"
              type="password"
              value={formData.confirmPassword}
              onChange={handleChange}
            />
          </label>
          <button className="btn btn-primary full" disabled={isLoading} type="submit">
            {isLoading ? "Submitting..." : "Register"}
          </button>
        </form>
        <p className="auth-footer">
          Already registered? <Link to="/login">Go to login</Link>
        </p>
      </div>
    </div>
  );
};

export default Register;
