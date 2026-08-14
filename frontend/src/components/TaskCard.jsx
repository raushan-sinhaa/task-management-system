export default function TaskCard({task,columns,onEdit,onDelete,onMove}) {
    return <div className="task-card">
        <div className="priority-row"><span className={"priority "+task.priority.toLowerCase()}>{task.priority}</span></div>
        <h3>{task.title}</h3>
        {task.description && <p>{task.description}</p>}
        <select value={task.column} onChange={e=>onMove(task.id,Number(e.target.value))}>
            {columns.map(c=><option key={c.id} value={c.id}>Move to {c.name}</option>)}
        </select>
        <div className="task-actions"><button onClick={()=>onEdit(task)}>Edit</button><button className="delete" onClick={()=>onDelete(task.id)}>Delete</button></div>
    </div>;
}
