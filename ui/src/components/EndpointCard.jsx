import React from 'react';

const EndpointCard = ({ endpoint }) => (
  <div className="border p-4 mb-2 rounded shadow-sm">
    <span className={`px-2 py-1 rounded text-xs font-bold ${endpoint.method === 'GET' ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'}`}>
      {endpoint.method}
    </span>
    <span className="ml-2 font-mono">{endpoint.path}</span>
  </div>
);

export default EndpointCard;
