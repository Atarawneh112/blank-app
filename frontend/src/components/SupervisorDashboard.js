import React, { useState } from 'react';
import BreakdownReportList from './BreakdownReportList';
import BreakdownReportForm from './BreakdownReportForm';

const SupervisorDashboard = () => {
    const [showForm, setShowForm] = useState(false);
    // This state is used to trigger a re-fetch in the list component
    const [reportCreated, setReportCreated] = useState(false);

    const handleReportCreated = () => {
        setReportCreated(true); // Signal that a report was created
        setShowForm(false); // Hide the form
        // Reset after a short delay to allow re-triggering
        setTimeout(() => setReportCreated(false), 100);
    };

    return (
        <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <h2>Your Reported Issues</h2>
                <button onClick={() => setShowForm(!showForm)} style={{padding: '0.5rem 1rem'}}>
                    {showForm ? 'Cancel' : 'Create New Report'}
                </button>
            </div>

            {showForm && <BreakdownReportForm onReportCreated={handleReportCreated} />}

            <div style={{marginTop: '2rem'}}>
                <BreakdownReportList key={reportCreated} />
            </div>
        </div>
    );
};

export default SupervisorDashboard;
