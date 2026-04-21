// Navbar.js
import React, { useContext } from 'react';
import '../styles/Navbar.css';
import { Link } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';


const Navbar = () => {
  const { user, isAuthenticated, logout } = useContext(AuthContext);

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-logo">LMS Portal</Link>
        <ul className="navbar-menu">
          <li><Link to="/courses">Courses</Link></li>
          <li><Link to="/about">About</Link></li>
          <li><Link to="/contactUs">Contact</Link></li>
        </ul>
        <ul className="navbar-menu">
          {isAuthenticated ? (
            <>
              <li><Link to="/dashboard">{user?.username || "Profile"}</Link></li>
              <li><button onClick={logout} className="logout-btn">Logout</button></li>
            </>
          ) : (
            <li><Link to="/login">Login</Link></li>
          )}
        </ul>
      </div>
    </nav>
  );
};

export default Navbar;
