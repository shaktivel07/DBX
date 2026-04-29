import React from 'react';

const Sidebar = ({ currentPage, setCurrentPage, pages }) => (
  <nav className="w-64 bg-zinc-900 text-zinc-300 p-4 h-screen">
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
);

export default Sidebar;
