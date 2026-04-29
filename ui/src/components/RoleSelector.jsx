import React from 'react';

const RoleSelector = ({ roles, onChange }) => (
  <select className="border p-2 rounded" onChange={(e) => onChange(e.target.value)}>
    {roles.map(role => <option key={role} value={role}>{role}</option>)}
  </select>
);

export default RoleSelector;
