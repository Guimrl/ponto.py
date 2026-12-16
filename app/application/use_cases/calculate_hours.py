from app.shared.time_utils import (
    build_periods,
    elapsed_since,
    extract_times,
    format_duration,
    format_subtotal,
)


def calculate_hours() -> None:
    print("------ Calculadora de Horas Trabalhadas -------\n")
    text = input("Insira os dados do ponto aqui:\nex: hh:mm ou hh:mm:ss\n> ")

    times = extract_times(text)

    if not times:
        print("Nenhum horário encontrado. Verifique o formato.")
        return

    periods, open_time = build_periods(times)
    total_seconds = sum(seconds for _, _, seconds in periods)

    print("\nResumo do dia:")
    for start_str, end_str, seconds in periods:
        print(f"  {start_str} -> {end_str} | Subtotal: {format_subtotal(seconds)}")

    if open_time:
        open_seconds = elapsed_since(open_time)
        print(f"  {open_time} -> [em aberto] | Até agora: {format_subtotal(open_seconds)}")

    print("-" * 30)
    print(f"TOTAL TRABALHADO: {format_duration(total_seconds)}")
    if open_time:
        print(f"CONTANDO ATÉ AGORA: {format_duration(total_seconds + open_seconds)}")
    print("-" * 30)
