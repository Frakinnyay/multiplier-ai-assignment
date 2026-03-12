import { useEffect, useState } from "react";

function TopCustomersTable() {
  const [customers, setCustomers] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/top-customers")
      .then((res) => res.json())
      .then((data) => setCustomers(data));
  }, []);

  return (
    <table border="1" cellPadding="10">
      <thead>
        <tr>
          <th>Name</th>
          <th>Region</th>
          <th>Total Spend</th>
        </tr>
      </thead>
      <tbody>
        {customers.map((c, index) => (
          <tr key={index}>
            <td>{c.name}</td>
            <td>{c.region}</td>
            <td>{c.total_spend}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default TopCustomersTable;