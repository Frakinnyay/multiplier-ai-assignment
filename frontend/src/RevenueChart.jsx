import { useEffect, useState } from "react";
import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Tooltip,
  Legend
} from "chart.js";
import { Line } from "react-chartjs-2";

ChartJS.register(
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Tooltip,
  Legend
);

function RevenueChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/revenue")
      .then((res) => res.json())
      .then((data) => setData(data))
      .catch((err) => console.error("API error:", err));
  }, []);

  const chartData = {
    labels: data.map((d) => d.order_year_month),
    datasets: [
      {
        label: "Revenue",
        data: data.map((d) => d.amount),
        borderColor: "#2563eb",
        backgroundColor: "#2563eb",
        tension: 0.3,
        pointRadius: 4
      }
    ]
  };

  const options = {
    responsive: true,
    plugins: {
      legend: {
        labels: {
          color: "#e5e7eb"
        }
      }
    },
    scales: {
      x: {
        ticks: {
          color: "#e5e7eb"
        },
        grid: {
          color: "#e5e7eb"
        }
      },
      y: {
        ticks: {
          color: "#e5e7eb"
        },
        grid: {
          color: "#e5e7eb"
        }
      }
    }
  };

  if (data.length === 0) {
    return <p>Loading revenue data...</p>;
  }

  return <Line data={chartData} options={options} />;
}

export default RevenueChart;