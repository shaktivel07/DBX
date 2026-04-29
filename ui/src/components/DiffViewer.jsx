import React from 'react';

const DiffViewer = ({ diff }) => (
  <div className="grid grid-cols-2 gap-4">
    <div className="bg-red-50 p-2 text-red-700">Removed: {diff.removed_tables.join(', ')}</div>
    <div className="bg-green-50 p-2 text-green-700">Added: {diff.added_tables.join(', ')}</div>
  </div>
);

export default DiffViewer;
