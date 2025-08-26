import React from 'react';
import { useAuth } from '../context/AuthContext';
import SupervisorDashboard from '../components/SupervisorDashboard';
import ManagerDashboard from '../components/ManagerDashboard';
import TechnicianDashboard from '../components/TechnicianDashboard';
import './DashboardPage.css';

const DashboardPage = () => {
    const { user, logoutUser } = useAuth();

    const renderDashboardByRole = () => {
        switch (user?.role) {
            case 'production_supervisor':
                return <SupervisorDashboard />;
            case 'maintenance_manager':
                return <ManagerDashboard />;
            case 'maintenance_technician':
                return <TechnicianDashboard />;
            // Add cases for 'plant_manager' and 'system_admin' if they have specific views
            default:
                // A default view for other roles or if role is not set
                return <div>Welcome! Your role ({user?.role}) does not have a specific dashboard yet.</div>;
        }
    };

    return (
        <div className="dashboard-container">
            <header className="dashboard-header">
                <h1>Easy-Maintenance</h1>
                <div className="user-info">
                    <span>Welcome, {user?.username} ({user?.role})</span>
                    <button onClick={logoutUser} className="logout-button">Logout</button>
                </div>
            </header>
            <main className="dashboard-main">
                {renderDashboardByRole()}
            </main>
        </div>
    );
};

export default DashboardPage;
