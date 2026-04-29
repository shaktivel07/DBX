import React from 'react';
import SchemaGraph from '../components/SchemaGraph';

const SchemaView = () => (
  <div className="h-full">
    <h2 className="text-xl font-bold mb-4">Schema View</h2>
    <div className="bg-white border h-[500px]">
      <SchemaGraph />
    </div>
  </div>
);

export default SchemaView;
