from compare import print_table


def test_print_table_marks_best_metric_values(capsys):
    results = {
        "FCFS": {
            "metrics": {
                "avg_waiting": 2.0,
                "avg_turnaround": 5.0,
                "avg_response": 1.0,
                "cpu_utilization": 0.75,
                "context_switches": 3,
            }
        },
        "RR": {
            "metrics": {
                "avg_waiting": 1.0,
                "avg_turnaround": 4.0,
                "avg_response": 0.0,
                "cpu_utilization": 0.9,
                "context_switches": 4,
            }
        },
    }

    print_table(results)

    output = capsys.readouterr().out
    assert "Algorithm" in output
    assert "1.00*" in output
    assert "4.00*" in output
    assert "0.00*" in output
    assert "90.0%*" in output
    assert "3*" in output
    assert "* Best value in each metric column" in output
