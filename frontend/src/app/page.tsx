'use client';

import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { 
  Users, 
  Trophy, 
  CalendarCheck, 
  TrendingUp,
  ArrowUpRight,
  ArrowDownRight
} from 'lucide-react';
import { Card, CardContent, Skeleton } from '@heroui/react';
import { 
  AreaChart, 
  Area, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer 
} from 'recharts';
import { motion } from 'framer-motion';
import apiClient from '@/lib/api';
import { DashboardStats } from '@/types';

const fetchStats = async (): Promise<DashboardStats> => {
  const { data } = await apiClient.get('/dashboard/stats/');
  return data;
};

export default function DashboardPage() {
  const { data: stats, isLoading } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: fetchStats,
  });

  const chartData = stats?.chart_labels.map((label, i) => ({
    name: label,
    revenue: stats.revenue_data[i],
    expense: stats.expense_data[i],
  })) || [];

  const StatCard = ({ title, value, icon: Icon, color, trend }: any) => (
    <Card className="bg-black/40 backdrop-blur-md border border-white/10 hover:border-white/20 transition-all">
      <CardContent className="p-6">
        <div className="flex justify-between items-start">
          <div>
            <p className="text-white/50 text-sm">{title}</p>
            <h3 className="text-2xl font-bold mt-1 text-white">{value}</h3>
            {trend && (
              <div className={`flex items-center mt-2 text-xs ${trend > 0 ? 'text-green-400' : 'text-red-400'}`}>
                {trend > 0 ? <ArrowUpRight size={14} /> : <ArrowDownRight size={14} />}
                <span className="mr-1">{Math.abs(trend)}% من الشهر الماضي</span>
              </div>
            )}
          </div>
          <div className={`p-3 rounded-xl bg-${color}-500/20 text-${color}-400`}>
            <Icon size={24} />
          </div>
        </div>
      </CardContent>
    </Card>
  );

  if (isLoading) {
    return (
      <div className="p-8 space-y-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {[1, 2, 3, 4].map(i => <Skeleton key={i} className="h-32 rounded-2xl bg-white/5" />)}
        </div>
        <Skeleton className="h-[400px] rounded-2xl bg-white/5" />
      </div>
    );
  }

  return (
    <div className="p-8 space-y-8">
      <header>
        <motion.h2 
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-3xl font-bold text-white"
        >
          أهلاً بك مرة أخرى 👋
        </motion.h2>
        <p className="text-white/50 mt-2">إليك ملخص ما يحدث في الأكاديمية اليوم.</p>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard 
          title="إجمالي اللاعبين" 
          value={stats?.players_count} 
          icon={Users} 
          color="blue" 
          trend={12} 
        />
        <StatCard 
          title="المجموعات النشطة" 
          value={stats?.groups_count} 
          icon={Trophy} 
          color="purple" 
          trend={5} 
        />
        <StatCard 
          title="حضور اليوم" 
          value={stats?.today_attendance} 
          icon={CalendarCheck} 
          color="green" 
          trend={-2} 
        />
        <StatCard 
          title="إيرادات الشهر" 
          value={`${stats?.monthly_revenue} د.ل`} 
          icon={TrendingUp} 
          color="orange" 
          trend={8} 
        />
      </div>

      <Card className="bg-black/40 backdrop-blur-md border border-white/10 p-6">
        <h4 className="text-white font-medium mb-6">تحليل الإيرادات والمصروفات</h4>
        <div className="h-[400px] w-full">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={chartData}>
              <defs>
                <linearGradient id="colorRev" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                </linearGradient>
                <linearGradient id="colorExp" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#ef4444" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#ef4444" stopOpacity={0}/>
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
              <XAxis dataKey="name" stroke="#ffffff50" />
              <YAxis stroke="#ffffff50" />
              <Tooltip 
                contentStyle={{ backgroundColor: '#1a1a1a', border: '1px solid #ffffff20', color: '#fff' }}
                itemStyle={{ color: '#fff' }}
              />
              <Area 
                type="monotone" 
                dataKey="revenue" 
                stroke="#3b82f6" 
                fillOpacity={1} 
                fill="url(#colorRev)" 
                name="الإيرادات"
              />
              <Area 
                type="monotone" 
                dataKey="expense" 
                stroke="#ef4444" 
                fillOpacity={1} 
                fill="url(#colorExp)" 
                name="المصروفات"
              />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </Card>
    </div>
  );
}
