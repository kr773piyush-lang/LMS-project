import react from 'react';
import '../styles/Sidebar.css';
import { Link } from 'react-router-dom';

const Sidebar = () => {
    return (
        <div className="sidebar">
            <h2>Navigation</h2>
            <ul>
                <li><Link to="/">Users</Link></li>
                <li><Link to="/Courses">Courses</Link></li>
                <li><Link to="/contact">Contact</Link></li>
                <li><Link to="/add_user">Add User</Link></li>
                <li><Link to="/add_course">Add Course</Link></li>
            </ul>
        </div>
    )
}