// Sidebar component for the dashboard
'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { getUserProfile } from '../../lib/auth';

const navigation = [
  { name: 'Overview', href: '/dashboard' },
  { name: 'Tasks', href: '/dashboard/tasks' },
  { name: 'Profile', href: '/dashboard/profile' },
  { name: 'Admin', href: '/dashboard/admin', adminOnly: true },
];

export default function Sidebar() {
  const pathname = usePathname();
  const [user, setUser] = useState<{ name: string; email: string; role: string } | null>(null);

  useEffect(() => {
    const fetchUserProfile = async () => {
      const userData = await getUserProfile();
      if (userData) {
        setUser({
          name: userData.full_name,
          email: userData.email,
          role: userData.role
        });
      }
    };

    fetchUserProfile();
  }, []);

  if (!user) {
    return (
      <div className="hidden md:flex md:w-64 md:flex-col md:fixed md:inset-y-0">
        <div className="flex-1 flex flex-col min-h-0 border-r border-gray-200 bg-white">
          <div className="flex-1 flex flex-col pt-5 pb-4 overflow-y-auto">
            <div className="flex items-center justify-center flex-shrink-0 px-4">
              <h1 className="text-xl font-bold text-indigo-600">TodoApp</h1>
            </div>
            <div className="mt-5 flex-1 px-2 space-y-1">
              <p className="text-gray-500 text-sm">Loading...</p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="hidden md:flex md:w-64 md:flex-col md:fixed md:inset-y-0">
      <div className="flex-1 flex flex-col min-h-0 border-r border-gray-200 bg-white">
        <div className="flex-1 flex flex-col pt-5 pb-4 overflow-y-auto">
          <div className="flex items-center justify-center flex-shrink-0 px-4">
            <h1 className="text-xl font-bold text-indigo-600">TodoApp</h1>
          </div>
          <nav className="mt-5 flex-1 px-2 space-y-1">
            {navigation
              .filter(item => !item.adminOnly || user.role === 'admin')
              .map((item) => (
                <Link
                  key={item.name}
                  href={item.href}
                  className={`${
                    pathname === item.href
                      ? 'bg-gray-100 text-gray-900'
                      : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
                  } group flex items-center px-2 py-2 text-sm font-medium rounded-md`}
                >
                  {item.name}
                </Link>
              ))}
          </nav>
        </div>
        <div className="flex-shrink-0 flex border-t border-gray-200 p-4">
          <div className="flex items-center">
            <div>
              <div className="text-sm font-medium text-gray-700">{user.name}</div>
              <div className="text-xs font-medium text-gray-500">{user.role}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}