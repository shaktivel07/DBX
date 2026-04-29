import React from 'react';

const TableDetail = ({ table }) => (
  <div className="bg-white p-4 border rounded">
    <h3 className="font-bold">{table.name}</h3>
    <table className="w-full mt-2">
      <thead><tr><th className="text-left">Column</th><th className="text-left">Type</th></tr></thead>
      <tbody>
        {table.columns.map(col => (
          <tr key={col.name}><td>{col.name}</td><td>{col.type}</td></tr>
        ))}
      </tbody>
    </table>
  </div>
);

export default TableDetail;
