import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './BreakdownReportForm.css';

const BreakdownReportForm = ({ onReportCreated }) => {
    const [machines, setMachines] = useState([]);
    const [machineId, setMachineId] = useState('');
    const [description, setDescription] = useState('');
    const [priority, setPriority] = useState('medium');
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');

    useEffect(() => {
        // Fetch the list of machines to populate the dropdown
        const fetchMachines = async () => {
            try {
                const response = await api.get('/machines/');
                setMachines(response.data);
            } catch (err) {
                setError('Failed to load machines.');
            }
        };
        fetchMachines();
    }, []);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setSuccess('');

        if (!machineId) {
            setError('Please select a machine.');
            return;
        }

        try {
            const reportData = {
                machine_id: machineId,
                description,
                priority,
            };
            await api.post('/reports/', reportData);
            setSuccess('Report created successfully!');

            // Clear the form
            setMachineId('');
            setDescription('');
            setPriority('medium');

            // Notify parent component to refresh the list
            if (onReportCreated) {
                onReportCreated();
            }
        } catch (err) {
            setError('Failed to create report. Please try again.');
            console.error(err);
        }
    };

    return (
        <div className="form-container">
            <h3>Create New Breakdown Report</h3>
            <form onSubmit={handleSubmit}>
                <div className="form-group">
                    <label htmlFor="machine">Machine</label>
                    <select id="machine" value={machineId} onChange={(e) => setMachineId(e.target.value)} required>
                        <option value="">-- Select a Machine --</option>
                        {machines.map(machine => (
                            <option key={machine.id} value={machine.id}>{machine.name} ({machine.serial_number})</option>
                        ))}
                    </select>
                </div>
                <div className="form-group">
                    <label htmlFor="description">Description</label>
                    <textarea id="description" value={description} onChange={(e) => setDescription(e.target.value)} required />
                </div>
                <div className="form-group">
                    <label htmlFor="priority">Priority</label>
                    <select id="priority" value={priority} onChange={(e) => setPriority(e.target.value)} required>
                        <option value="low">Low</option>
                        <option value="medium">Medium</option>
                        <option value="high">High</option>
                    </select>
                </div>
                {error && <p className="error-message">{error}</p>}
                {success && <p className="success-message">{success}</p>}
                <button type="submit">Submit Report</button>
            </form>
        </div>
    );
};

export default BreakdownReportForm;
