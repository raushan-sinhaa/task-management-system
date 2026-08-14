import Column from "./Column";
export default function Board({board,filter,onEdit,onDelete,onMove}) {
    return <div className="board">{board.columns.map(c=><Column key={c.id} column={c} columns={board.columns} filter={filter} onEdit={onEdit} onDelete={onDelete} onMove={onMove}/>)}</div>;
}
