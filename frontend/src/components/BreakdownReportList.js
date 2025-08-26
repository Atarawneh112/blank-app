import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { useAuth } from '../context/AuthContext';
import './BreakdownReportList.css';

const BreakdownReportList = () => {
    const { user } = useAuth();
    const [reports, setReports] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    const fetchReports = async () => {
        try {
            setLoading(true);
            const response = await api.get('/reports/');
            setReports(response.data);
            setError('');
        } catch (err) {
            setError('Failed to fetch breakdown reports.');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchReports();
    }, []);

    const handleAssign = async (reportId) => {
        // This is a placeholder. In a real app, you'd show a modal to select a technician.
        // For now, we'll just assign it to the first available technician (user 'tech1' from seed).
        try {
            // In a real app, you'd fetch a list of technicians. We'll hardcode 'tech1's ID which is likely 3.
            // This is a big simplification for the MVP.
            const technicianId = 3;
            await api.put(`/reports/${reportId}/assign/`, { technician_id: technicianId });
            fetchReports(); // Refresh the list
        } catch (err) {
            alert('Failed to assign report.');
        }
    };

    const handleUpdateStatus = async (reportId, newStatus) => {
        // Placeholder for status update logic
        try {
            await api.put(`/reports/${reportId}/update-status/`, { status: newStatus });
            fetchReports(); // Refresh the list
        } catch (err) {
            alert('Failed to update status.');
        }
    };

    const renderActions = (report) => {
        if (user.role === 'maintenance_manager' && report.status === 'pending') {
            return <button onClick={() => handleAssign(report.id)}>Assign</button>;
        }
        if (user.role === 'maintenance_technician' && report.assigned_to?.id === user.user_id && report.status === 'in_progress') {
            return (
                <select onChange={(e) => handleUpdateStatus(report.id, e.target.value)} defaultValue="">
                    <option value="" disabled>Update Status</option>
                    <option value="completed">Completed</option>
                    <option value="closed">Closed</option>
                </select>
            );
        }
        return null;
    };

    if (loading) {
        return <div>Loading reports...</div>;
    }

    if (error) {
        return <div className="error-message">{error}</div>;
    }

    return (
        <div className="report-list-container">
            {/* The title is now in the parent component */}
            {reports.length === 0 ? (
                <p>No reports found.</p>
            ) : (
                <table className="report-table">
                    <thead>
                        <tr>
                            <th>Machine</th>
                            <th>Description</th>
                            <th>Priority</th>
                            <th>Status</th>
                            <th>Reported By</th>
                            <th>Assigned To</th>
                            <th>Created At</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {reports.map((report) => (
                            <tr key={report.id}>
                                <td>{report.machine.name}</td>
                                <td>{report.description}</td>
                                <td>{report.priority}</td>
                                <td>{report.status}</td>
                                <td>{report.reported_by.username}</td>
                                <td>{report.assigned_to ? report.assigned_to.username : 'N/A'}</td>
                                <td>{new Date(report.created_at).toLocaleString()}</td>
                                <td>{renderActions(report)}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            )}
        </div>
    );
};

export default BreakdownReportList;
