import { useEffect, useState } from "react";
import API from "./api/postApi";
import PostForm from "./components/PostForm";
import PostList from "./components/PostList";

function App() {
  const [posts, setPosts] = useState([]);

  const fetchPosts = async () => {
    const res = await API.get("/posts");
    setPosts(res.data);
  };

  const createPost = async (data) => {
    await API.post("/posts", data);
    fetchPosts();
  };

  const deletePost = async (id) => {
    await API.delete(`/posts/${id}`);
    fetchPosts();
  };

  useEffect(() => {
    fetchPosts();
  }, []);

  return (
    <div className="container">
      <h1>Post Manager</h1>

      <PostForm createPost={createPost} />

      <PostList
        posts={posts}
        deletePost={deletePost}
      />
    </div>
  );
}

export default App;