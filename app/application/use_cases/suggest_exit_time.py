from datetime import timedelta

from app.shared.time_utils import (
    build_periods,
    extract_times,
    format_duration,
    format_subtotal,
    now_time,
    parse_duration,
    parse_time,
)

DEFAULT_TARGET = "08:24"


def suggest_exit_time() -> None:
    print("--- Sugestão de Horário de Saída ---")

    target_str = input(f"Meta de horas a cumprir (ex: 8:24) [padrão: {DEFAULT_TARGET}]: ").strip()
    if not target_str:
        target_str = DEFAULT_TARGET
    target_seconds = parse_duration(target_str)
    if target_seconds is None:
        print("Formato inválido. Use hh:mm ou hh:mm:ss.")
        return

    text = input("Insira os pontos já batidos hoje (ex: 08:00 12:00 13:00):\n> ")
    times = extract_times(text)

    if not times:
        print("Nenhum horário encontrado. Verifique o formato.")
        return

    periods, last_open = build_periods(times)
    worked_seconds = sum(seconds for _, _, seconds in periods)

    print("\nPeríodos já registrados:")
    for start_str, end_str, seconds in periods:
        print(f"  {start_str} -> {end_str} | Subtotal: {format_subtotal(seconds)}")
    if last_open:
        print(f"  {last_open} -> [em aberto]")

    remaining_seconds = target_seconds - worked_seconds

    print("-" * 40)
    print(f"Meta:             {target_str}")
    print(f"Já trabalhado:    {format_duration(worked_seconds)}")

    if remaining_seconds <= 0:
        print(f"Meta já atingida! Você trabalhou {format_subtotal(-remaining_seconds)} a mais.")
    else:
        print(f"Faltam:           {format_subtotal(remaining_seconds)}")

        if last_open:
            ref = parse_time(last_open)
        else:
            ref = now_time().replace(second=0)
            print(f"(Nenhum ponto em aberto. Usando horário atual: {ref.strftime('%H:%M')})")

        exit_time = ref + timedelta(seconds=remaining_seconds)
        print(f"Bata o ponto às: {exit_time.strftime('%H:%M:%S')}")

    print("-" * 40)
