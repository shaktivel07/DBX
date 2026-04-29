import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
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
      <Sidebar currentPage={currentPage} setCurrentPage={setCurrentPage} pages={pages} />
      <main className="flex-1 p-8 bg-zinc-50 overflow-auto">
        {pages[currentPage].component}
      </main>
    </div>
  );
}

export default App;
