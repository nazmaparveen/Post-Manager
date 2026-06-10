import PostCard from "./PostCard";

export default function PostList({
  posts,
  deletePost,
}) {
  return (
    <div>
      {posts.map((post) => (
        <PostCard
          key={post.id}
          post={post}
          deletePost={deletePost}
        />
      ))}
    </div>
  );
}