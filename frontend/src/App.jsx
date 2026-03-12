import RevenueChart from "./RevenueChart";
import TopCustomersTable from "./TopCustomersTable";
import CategoryChart from "./CategoryChart";

// function App() {
//   return (
//     <div style={{ padding: "40px", fontFamily: "Arial" }}>
//       <h1>Sales Analytics Dashboard</h1>

//       <div style={{ marginBottom: "40px" }}>
//         <h2>Monthly Revenue</h2>
//         <RevenueChart />
//       </div>

//       <div style={{ marginBottom: "40px" }}>
//         <h2>Top Customers</h2>
//         <TopCustomersTable />
//       </div>

//       <div style={{ marginBottom: "40px" }}>
//         <h2>Revenue by Category</h2>
//         <CategoryChart />
//       </div>
//     </div>
//   );
// }

function App() {
  return (
    <div
      style={{
        padding: "40px",
        fontFamily: "Arial",
        backgroundColor: "#ffffff",
        color: "#000000",
        minHeight: "100vh"
      }}
    >
      <h1>Sales Analytics Dashboard</h1>

      <div style={{ marginBottom: "40px" }}>
        <h2>Monthly Revenue</h2>
        <RevenueChart />
      </div>

      <div style={{ marginBottom: "40px" }}>
        <h2>Top Customers</h2>
        <TopCustomersTable />
      </div>

      <div style={{ marginBottom: "40px" }}>
        <h2>Revenue by Category</h2>
        <CategoryChart />
      </div>
    </div>
  );
}

export default App;