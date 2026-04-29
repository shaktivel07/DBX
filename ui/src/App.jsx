import React, { useState } from 'react';
import SchemaView from './pages/SchemaView';
import ApiExplorer from './pages/ApiExplorer';
import QueryAnalyzer from './pages/QueryAnalyzer';
import PermissionSim from './pages/PermissionSim';
import SchemaDiff from './pages/SchemaDiff';
import NLtoSQL from './pages/NLtoSQL';
import TableBuilder from './pages/TableBuilder';

function App() {
  const [currentPage, setCurrentPage] = useState('schema');

  const pages = {
    schema: { name: 'Schema View', component: <SchemaView /> },
    builder: { name: 'Table Builder', component: <TableBuilder /> },
    api: { name: 'API Explorer', component: <ApiExplorer /> },
    query: { name: 'Query Analyzer', component: <QueryAnalyzer /> },
    permissions: { name: 'Permission Sim', component: <PermissionSim /> },
    diff: { name: 'Schema Diff', component: <SchemaDiff /> },
    nlsql: { name: 'NL to SQL', component: <NLtoSQL /> },
  };

  return (
    <div className="flex h-screen">
      <nav className="w-64 bg-zinc-900 text-zinc-300 p-4">
        <h1 className="text-xl font-bold mb-8 text-indigo-400">DBX</h1>
        <ul className="space-y-2">
          {Object.entries(pages).map(([key, page]) => (
            <li 
              key={key} 
              className={`cursor-pointer p-2 rounded ${currentPage === key ? 'bg-zinc-800 text-white' : 'hover:bg-zinc-800'}`}
              onClick={() => setCurrentPage(key)}
            >
              {page.name}
            </li>
          ))}
        </ul>
      </nav>
      <main className="flex-1 p-8 bg-zinc-50 overflow-auto">
        {pages[currentPage].component}
      </main>
    </div>
  );
}

export default App;
