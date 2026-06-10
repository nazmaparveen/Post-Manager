export default function PostCard({
  post,
  deletePost,
}) {
  return (
    <div className="card">
      <h3>{post.title}</h3>

      <p>{post.body}</p>

      <button
        onClick={() => deletePost(post.id)}
      >
        Delete
      </button>
    </div>
  );
}