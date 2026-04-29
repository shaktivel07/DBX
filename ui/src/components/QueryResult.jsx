import React from 'react';

const QueryResult = ({ data }) => (
  <div className="bg-zinc-900 text-green-400 p-4 font-mono text-sm rounded mt-4">
    <pre>{JSON.stringify(data, null, 2)}</pre>
  </div>
);

export default QueryResult;
