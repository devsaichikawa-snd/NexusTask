"use client";

import { useEffect, useState } from "react";
import { Task } from "@/lib/types";
import { fetchTasks, deleteTask, updateTask } from "@/lib/api";
import TaskForm from "./TaskForm";

export default function TaskContainer() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [editingTaskId, setEditingTaskId] = useState<number | null>(null);
  const [editTitle, setEditTitle] = useState("");

  const startEdit = (task: Task) => {
    setEditingTaskId(task.id);
    setEditTitle(task.title);
  };

  const loadTasks = async () => {
    const data = await fetchTasks();
    setTasks(data);
  };

  useEffect(() => {
    loadTasks().finally(() => setLoading(false));
  }, []);

  const handleUpdate = async (taskId: number) => {
    try {
      await updateTask(taskId, { title: editTitle });
      setEditingTaskId(null);
      loadTasks();
    } catch (err) {
      alert("更新に失敗しました");
    }
  };

  const handleDelete = async (taskId: number) => {
    if (!confirm("このタスクを削除しますか？")) return;

    try {
      await deleteTask(taskId);
      loadTasks();
    } catch (err) {
      alert("削除に失敗しました");
    }
  };

  return (
    <div className="space-y-6">
      <TaskForm onSuccess={loadTasks} />

      <h1>タスク一覧</h1>
      {loading ? (
        <p>Loading...</p>
      ) : (
        <ul className="space-y-2">
          {tasks.map((task) => (
            <li key={task.id} className="border p-2 space-x-2">
              {editingTaskId === task.id ? (
                <>
                  <input
                    value={editTitle}
                    onChange={(e) => setEditTitle(e.target.value)}
                    className="border p-1"
                  />
                  <button onClick={() => handleUpdate(task.id)}>保存</button>
                  <button onClick={() => setEditingTaskId(null)}>
                    キャンセル
                  </button>
                </>
              ) : (
                <>
                  <strong>{task.title}</strong> ({task.status})
                  <button onClick={() => startEdit(task)}>編集</button>
                  <button onClick={() => handleDelete(task.id)}>削除</button>
                </>
              )}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
