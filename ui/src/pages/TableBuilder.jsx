import React, { useState } from 'react';
import client from '../api/client';

const TableBuilder = () => {
  const [tableName, setTableName] = useState('');
  const [columns, setColumns] = useState([{ name: '', type: 'TEXT' }]);

  const addColumn = () => setColumns([...columns, { name: '', type: 'TEXT' }]);

  const createTable = async () => {
    await client.post('/schema/create-table', { table_name: tableName, columns });
    alert('Table created!');
  };

  return (
    <div className="p-4 bg-white border">
      <h2 className="text-xl font-bold mb-4">No-Code Table Builder</h2>
      <input 
        className="border p-2 w-full mb-4" 
        placeholder="Table Name" 
        onChange={(e) => setTableName(e.target.value)}
      />
      {columns.map((col, i) => (
        <div key={i} className="flex gap-2 mb-2">
          <input className="border p-1" placeholder="Col Name" onChange={(e) => {
            const newCols = [...columns]; newCols[i].name = e.target.value; setColumns(newCols);
          }} />
          <select className="border p-1" onChange={(e) => {
            const newCols = [...columns]; newCols[i].type = e.target.value; setColumns(newCols);
          }}>
            <option>TEXT</option>
            <option>INTEGER</option>
            <option>BOOLEAN</option>
          </select>
        </div>
      ))}
      <button className="bg-zinc-800 text-white p-2" onClick={addColumn}>+ Add Column</button>
      <button className="bg-indigo-600 text-white p-2 ml-2" onClick={createTable}>Create Table</button>
    </div>
  );
};

export default TableBuilder;
