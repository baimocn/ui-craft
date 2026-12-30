/**
 * 墨构 (ui-craft) 无障碍拖拽排序列表原语（配套 @dnd-kit/core + @dnd-kit/sortable）
 * 特性：6px 拖拽激活阈值防误触、键盘方向键排序、相邻卡片实时让位 + DragOverlay 平滑落位。
 */
import {
  DndContext,
  DragOverlay,
  KeyboardSensor,
  PointerSensor,
  closestCenter,
  type DragEndEvent,
  type DragStartEvent,
  useSensor,
  useSensors,
} from "@dnd-kit/core";
import {
  SortableContext,
  arrayMove,
  sortableKeyboardCoordinates,
  useSortable,
  verticalListSortingStrategy,
} from "@dnd-kit/sortable";
import { CSS } from "@dnd-kit/utilities";
import { useState, type ReactNode } from "react";

export interface SortableItemData {
  id: string;
}

interface SortableRowProps<T extends SortableItemData> {
  item: T;
  renderItem: (item: T, state: { isDragging: boolean }) => ReactNode;
}

function SortableRow<T extends SortableItemData>({ item, renderItem }: SortableRowProps<T>) {
  const { attributes, listeners, setNodeRef, transform, transition, isDragging } = useSortable({
    id: item.id,
  });

  const style = {
    transform: CSS.Transform.toString(transform),
    transition,
    opacity: isDragging ? 0.35 : 1,
  };

  return (
    <div ref={setNodeRef} style={style} {...attributes} {...listeners}>
      {renderItem(item, { isDragging })}
    </div>
  );
}

export interface SortableListProps<T extends SortableItemData> {
  items: readonly T[];
  onReorder: (nextItems: T[]) => void;
  renderItem: (item: T, state: { isDragging: boolean; isOverlay?: boolean }) => ReactNode;
  className?: string;
}

export function SortableList<T extends SortableItemData>({
  items,
  onReorder,
  renderItem,
  className = "flex flex-col gap-2",
}: SortableListProps<T>) {
  const [activeId, setActiveId] = useState<string | null>(null);

  const sensors = useSensors(
    useSensor(PointerSensor, { activationConstraint: { distance: 6 } }),
    useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates })
  );

  const activeItem = activeId ? items.find((it) => it.id === activeId) ?? null : null;

  function handleDragStart(event: DragStartEvent) {
    setActiveId(String(event.active.id));
  }

  function handleDragEnd(event: DragEndEvent) {
    const { active, over } = event;
    setActiveId(null);
    if (!over || active.id === over.id) return;
    const oldIndex = items.findIndex((it) => it.id === active.id);
    const newIndex = items.findIndex((it) => it.id === over.id);
    if (oldIndex !== -1 && newIndex !== -1) {
      onReorder(arrayMove([...items], oldIndex, newIndex));
    }
  }

  return (
    <DndContext
      sensors={sensors}
      collisionDetection={closestCenter}
      onDragStart={handleDragStart}
      onDragEnd={handleDragEnd}
      onDragCancel={() => setActiveId(null)}
    >
      <SortableContext items={items.map((it) => it.id)} strategy={verticalListSortingStrategy}>
        <div className={className}>
          {items.map((item) => (
            <SortableRow key={item.id} item={item} renderItem={renderItem} />
          ))}
        </div>
      </SortableContext>

      <DragOverlay>
        {activeItem ? (
          <div className="scale-[1.02] shadow-[var(--shadow-md)]">
            {renderItem(activeItem, { isDragging: true, isOverlay: true })}
          </div>
        ) : null}
      </DragOverlay>
    </DndContext>
  );
}
