'use client';

import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { 
  Plus, 
  Search, 
  Filter,
  MoreVertical,
  Eye,
  Edit,
  Trash2,
} from 'lucide-react';
import { 
  Table, 
  TableHeader,
  TableColumn,
  TableBody,
  TableRow,
  TableCell,
  Input, 
  Button, 
  DropdownTrigger, 
  Dropdown, 
  DropdownMenu, 
  DropdownItem, 
  Chip, 
  Avatar,
  Pagination,
  Card,
  CardContent
} from '@heroui/react';
import { motion } from 'framer-motion';
import apiClient from '@/lib/api';
import { Player } from '@/types';

const statusColorMap: Record<string, "success" | "warning" | "danger" | "primary" | "secondary" | "default"> = {
  active: 'success',
  inactive: 'warning',
  suspended: 'danger',
};

const fetchPlayers = async (): Promise<Player[]> => {
  const { data } = await apiClient.get('/players/');
  return data;
};

export default function PlayersPage() {
  const { data: players = [], isLoading } = useQuery({
    queryKey: ['players'],
    queryFn: fetchPlayers,
  });

  const [filterValue, setFilterValue] = React.useState('');
  const [rowsPerPage] = React.useState(10);
  const [page, setPage] = React.useState(1);

  const hasSearchFilter = Boolean(filterValue);

  const filteredItems = React.useMemo(() => {
    let filteredPlayers = [...players];

    if (hasSearchFilter) {
      filteredPlayers = filteredPlayers.filter((player) =>
        player.full_name.toLowerCase().includes(filterValue.toLowerCase()),
      );
    }

    return filteredPlayers;
  }, [players, filterValue, hasSearchFilter]);

  const pages = Math.ceil(filteredItems.length / rowsPerPage);

  const items = React.useMemo(() => {
    const start = (page - 1) * rowsPerPage;
    const end = start + rowsPerPage;

    return filteredItems.slice(start, end);
  }, [page, filteredItems, rowsPerPage]);

  const renderCell = (player: Player, columnKey: React.Key) => {
    switch (columnKey) {
      case 'name':
        return (
          <div className="flex items-center gap-3">
            <Avatar src={player.photo || undefined} />
            <div className="flex flex-col">
              <span className="text-small font-medium">{player.full_name}</span>
              <span className="text-tiny text-default-400">{player.group_name || 'بدون مجموعة'}</span>
            </div>
          </div>
        );
      case 'contact':
        return (
          <div className="flex flex-col">
            <p className="text-bold text-small capitalize">{player.phone}</p>
            <p className="text-bold text-tiny capitalize text-default-400">{player.parent_phone}</p>
          </div>
        );
      case 'status':
        return (
          <Chip className="capitalize" color={statusColorMap[player.status]} size="sm" variant="soft">
            {player.status === 'active' ? 'نشط' : player.status === 'inactive' ? 'غير نشط' : 'موقوف'}
          </Chip>
        );
      case 'actions':
        return (
          <div className="relative flex justify-end items-center gap-2">
            <Dropdown>
              <DropdownTrigger>
                <Button isIconOnly size="sm" variant="ghost">
                  <MoreVertical className="text-default-300" />
                </Button>
              </DropdownTrigger>
              <DropdownMenu aria-label="Player actions">
                <DropdownItem>
                  <div className="flex items-center gap-2">
                    <Eye size={16}/> <span>عرض التفاصيل</span>
                  </div>
                </DropdownItem>
                <DropdownItem>
                  <div className="flex items-center gap-2">
                    <Edit size={16}/> <span>تعديل</span>
                  </div>
                </DropdownItem>
                <DropdownItem color="danger">
                  <div className="flex items-center gap-2">
                    <Trash2 size={16}/> <span>حذف</span>
                  </div>
                </DropdownItem>
              </DropdownMenu>
            </Dropdown>
          </div>
        );
      default:
        return (player as any)[columnKey];
    }
  };

  return (
    <div className="p-8 space-y-6">
      <header className="flex justify-between items-center">
        <div>
          <motion.h2 
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            className="text-3xl font-bold text-white"
          >
            إدارة اللاعبين
          </motion.h2>
          <p className="text-white/50 mt-1">إجمالي {players.length} لاعب مسجل في النظام.</p>
        </div>
        <Button 
          variant="primary"
          className="bg-blue-600 hover:bg-blue-500 shadow-lg shadow-blue-600/20"
        >
          <Plus /> إضافة لاعب جديد
        </Button>
      </header>

      <Card className="bg-black/40 backdrop-blur-md border border-white/10 p-4">
        <CardContent>
          <div className="flex flex-col gap-4">
            <div className="flex justify-between gap-3 items-end">
              <Input
                className="w-full sm:max-w-[44%]"
                placeholder="البحث بالاسم..."
                value={filterValue}
                onValueChange={setFilterValue}
                variant="primary"
              />
              <div className="flex gap-3">
                <Button variant="ghost">
                  <Filter size={18}/> تصفية
                </Button>
              </div>
            </div>

            <Table aria-label="Players table">
              <TableHeader>
                <TableColumn key="name">اللاعب</TableColumn>
                <TableColumn key="contact">معلومات التواصل</TableColumn>
                <TableColumn key="status">الحالة</TableColumn>
                <TableColumn key="actions">إجراءات</TableColumn>
              </TableHeader>
              <TableBody>
                {items.map((item) => (
                  <TableRow key={item.id}>
                    {(columnKey) => <TableCell>{renderCell(item, columnKey)}</TableCell>}
                  </TableRow>
                ))}
              </TableBody>
            </Table>

            <div className="flex w-full justify-center mt-4">
              <Pagination
                color="primary"
                page={page}
                total={pages}
                onChange={(p) => setPage(p)}
              />
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
