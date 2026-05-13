'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  LayoutDashboard, 
  Users, 
  UserSquare2, 
  CalendarCheck, 
  Trophy, 
  Wallet, 
  ShoppingBag, 
  BarChart3, 
  Settings,
  Menu,
  X
} from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { Button } from '@heroui/react';

const menuItems = [
  { name: 'لوحة التحكم', icon: LayoutDashboard, href: '/' },
  { name: 'اللاعبون', icon: Users, href: '/players' },
  { name: 'المدربون', icon: UserSquare2, href: '/coaches' },
  { name: 'المجموعات', icon: Trophy, href: '/groups' },
  { name: 'الحضور', icon: CalendarCheck, href: '/attendance' },
  { name: 'المالية', icon: Wallet, href: '/finance' },
  { name: 'المتجر', icon: ShoppingBag, href: '/shop' },
  { name: 'التقارير', icon: BarChart3, href: '/reports' },
  { name: 'الإعدادات', icon: Settings, href: '/settings' },
];

export function Sidebar() {
  const pathname = usePathname();
  const [isOpen, setIsOpen] = React.useState(true);

  return (
    <>
      {/* Mobile Menu Button */}
      <div className="lg:hidden fixed top-4 right-4 z-50">
        <Button 
          isIconOnly 
          variant="outline" 
          onPress={() => setIsOpen(!isOpen)}
          className="bg-white/10 backdrop-blur-md border border-white/20"
        >
          {isOpen ? <X /> : <Menu />}
        </Button>
      </div>

      <motion.aside
        initial={false}
        animate={{ width: isOpen ? 280 : 80 }}
        className="fixed top-0 right-0 h-screen bg-black/90 backdrop-blur-xl border-l border-white/10 text-white z-40 hidden lg:flex flex-col"
      >
        <div className="p-6 flex items-center justify-between">
          <AnimatePresence mode="wait">
            {isOpen && (
              <motion.h1
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                exit={{ opacity: 0, x: 20 }}
                className="text-xl font-bold bg-gradient-to-l from-blue-400 to-purple-500 bg-clip-text text-transparent"
              >
                أكاديمية ستيتش
              </motion.h1>
            )}
          </AnimatePresence>
          <Button 
            isIconOnly 
            variant="ghost" 
            size="sm"
            onPress={() => setIsOpen(!isOpen)}
            className="text-white/50 hover:text-white"
          >
            <Menu size={20} />
          </Button>
        </div>

        <nav className="flex-1 px-4 space-y-2 mt-4">
          {menuItems.map((item) => {
            const isActive = pathname === item.href;
            return (
              <Link key={item.href} href={item.href}>
                <motion.div
                  whileHover={{ x: -5 }}
                  className={`
                    flex items-center p-3 rounded-xl transition-all relative
                    ${isActive ? 'bg-blue-600/20 text-blue-400' : 'text-white/60 hover:bg-white/5 hover:text-white'}
                  `}
                >
                  <item.icon size={24} className={isActive ? 'text-blue-400' : 'text-white/60'} />
                  <AnimatePresence>
                    {isOpen && (
                      <motion.span
                        initial={{ opacity: 0, x: 10 }}
                        animate={{ opacity: 1, x: 0 }}
                        exit={{ opacity: 0, x: 10 }}
                        className="mr-4 font-medium whitespace-nowrap"
                      >
                        {item.name}
                      </motion.span>
                    )}
                  </AnimatePresence>
                  {isActive && (
                    <motion.div
                      layoutId="active-nav"
                      className="absolute right-0 top-1/4 bottom-1/4 w-1 bg-blue-500 rounded-l-full"
                    />
                  )}
                </motion.div>
              </Link>
            );
          })}
        </nav>
      </motion.aside>
    </>
  );
}
