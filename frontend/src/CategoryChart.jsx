import { useEffect, useState } from "react";
import {
  Chart as ChartJS,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend
} from "chart.js";
import { Bar } from "react-chartjs-2";

ChartJS.register(
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend
);

function CategoryChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/categories")
      .then((res) => res.json())
      .then((data) => setData(data))
      .catch((err) => console.error(err));
  }, []);

  const chartData = {
    labels: data.map((d) => d.category),
    datasets: [
      {
        label: "Revenue by Category",
        data: data.map((d) => d.total_revenue),
        backgroundColor: [
          "#3b82f6",
          "#10b981",
          "#f59e0b"
        ]
      }
    ]
  };

  const options = {
    responsive: true,
    plugins: {
      legend: {
        labels: {
          color: "#ffffff"
        }
      }
    },
    scales: {
      x: {
        ticks: {
          color: "#ffffff"
        },
        grid: {
          color: "#444"
        }
      },
      y: {
        ticks: {
          color: "#ffffff"
        },
        grid: {
          color: "#444"
        }
      }
    }
  };

  if (data.length === 0) {
    return <p>Loading category data...</p>;
  }

  return <Bar data={chartData} options={options} />;
}

export default CategoryChart;