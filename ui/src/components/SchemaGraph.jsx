import React, { useEffect, useState } from 'react';
import ReactFlow from 'react-flow-renderer';
import client from '../api/client';

const SchemaGraph = () => {
  const [elements, setElements] = useState([]);

  useEffect(() => {
    client.get('/schema')
      .then(res => {
        const tables = res.data.tables || [];
        const nodes = tables.map((t, i) => ({
          id: t.table_name,
          data: { label: t.table_name },
          position: { x: i * 150, y: 50 },
        }));
        setElements(nodes);
      })
      .catch(err => console.error("Failed to load schema", err));
  }, []);

  return <ReactFlow elements={elements} />;
};

export default SchemaGraph;
