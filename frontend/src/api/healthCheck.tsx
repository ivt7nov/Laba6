export const healthCheck = async (): Promise<boolean> => {
  const url = import.meta.env.VITE_API_URL;
  try {
    const res = await fetch(`${url}/api/health_check`, {
      method: "GET",
      headers: { "Content-Type": "application/json" },
    });
    if (!res.ok) {
      throw new Error("Помилка запиту");
    }
    const data = await res.json().catch(() => ({}));
    console.log(data);
    return true;
  } catch {
    return false;
  }
};
