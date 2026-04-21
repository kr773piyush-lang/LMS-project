import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import { useAuth } from "../hooks/useAuth";

const Login = () => {
  const navigate = useNavigate();
  const { login, isLoading, error, setError } = useAuth();
  const [formData, setFormData] = useState({ username: "", password: "" });

  const handleChange = (event) => {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
    if (error) {
      setError(null);
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    try {
      await login(formData.username, formData.password);
      navigate("/dashboard");
    } catch (err) {
      return err;
    }
  };

  return (
    <div className="auth-shell">
      <div className="auth-card">
        <p className="eyebrow">Login</p>
        <h1>Enter your school portal</h1>
        <p className="auth-copy">
          Students can log in only after admin approval. Teachers, head teachers, and admins all
          use the same login.
        </p>
        {error ? <div className="alert error">{error}</div> : null}
        <form className="auth-form" onSubmit={handleSubmit}>
          <label>
            Username or Email
            <input
              name="username"
              value={formData.username}
              onChange={handleChange}
              placeholder="Enter username or email"
            />
          </label>
          <label>
            Password
            <input
              name="password"
              type="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="Enter password"
            />
          </label>
          <button className="btn btn-primary" disabled={isLoading} type="submit">
            {isLoading ? "Checking account..." : "Login"}
          </button>
        </form>
        <p className="auth-footer">
          Need an account? <Link to="/register">Register as student</Link>
        </p>
      </div>
    </div>
  );
};

export default Login;
