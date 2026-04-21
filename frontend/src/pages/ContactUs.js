import React from "react";

const Contact = () => {
    return (
        <div className="page-container">
            <div className="contact-info">
                <h1>Contact Us</h1>
                <p>
                    We’d love to hear from you! Whether you have questions, feedback, or
                    need support, feel free to reach out.
                </p>
                <h3>Email</h3>
                <p>support@lmsportal.com</p>

                <h3>Phone</h3>
                <p>+91 98765 43210</p>

                <h3>Address</h3>
                <p>
                    LMS Portal Headquarters <br />
                    Sector 62, Sahibzada Ajit Singh Nagar, Punjab, India
                </p>
            </div>
            <div className="contact-form">
                <h2>Send Us a Message</h2>
                <form>
                    <label htmlFor="name">Name:</label>
                    <input type="text" id="name" name="name" required />
                    <label htmlFor="email">Email:</label>
                    <input type="email" id="email" name="email" required />
                    <label htmlFor="message">Message:</label>
                    <textarea id="message" name="message" rows="5" required></textarea>
                    <button type="submit">Submit</button>
                </form>
            </div>
        </div>
    );
};

export default Contact;
