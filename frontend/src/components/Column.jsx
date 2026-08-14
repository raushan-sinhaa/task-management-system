import TaskCard from "./TaskCard";
export default function Column({column,columns,filter,onEdit,onDelete,onMove}) {
    const tasks=filter==="All"?column.tasks:column.tasks.filter(t=>t.priority===filter);
    return <section className="column">
        <div className="column-title"><h2>{column.name}</h2><span>{tasks.length}</span></div>
        {tasks.length===0?<p className="empty">No tasks here.</p>:tasks.map(task=><TaskCard key={task.id} task={task} columns={columns} onEdit={onEdit} onDelete={onDelete} onMove={onMove}/>)}
    </section>;
}
