export interface Player {
  id: number;
  full_name: string;
  birth_date: string;
  phone: string;
  parent_phone: string;
  address: string;
  group: number | null;
  group_name: string;
  photo: string | null;
  status: 'active' | 'inactive' | 'suspended';
  notes: string;
  join_date: string;
  age: number;
  subscription_status: 'paid' | 'overdue';
  attendance_rate: number;
}

export interface DashboardStats {
  players_count: number;
  groups_count: number;
  today_attendance: number;
  monthly_revenue: number;
  chart_labels: string[];
  revenue_data: number[];
  expense_data: number[];
}
