import react, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { courseService } from '../services';

const courseOverview = (props) => {
    const { courseId } = useParams();
    const [course, setCourse] = useState(null);
    const [loading, setLoading] = useState(true);
    useEffect(() => {
        const loadCourse = async () => {
            try {
                const response = await courseService.getById(courseId);
                setCourse(response.data.course);
            }
            finally {
                setLoading(false);
            }
        };
        loadCourse();
    }, [courseId]);
    return (
        <div>
            <h1>Course Overview</h1>
            <p>Welcome to the Course Overview page!</p>
        </div>
    );
}

export default courseOverview;