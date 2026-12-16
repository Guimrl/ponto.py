import re
from datetime import datetime, timedelta

# Aceita h:mm, hh:mm, h:mm:ss e hh:mm:ss sem pegar pedaços de números maiores.
TIME_PATTERN = re.compile(r"(?<![\d:])(\d{1,2}:\d{2}(?::\d{2})?)(?![\d:])")


def parse_time(time_text: str) -> datetime:
    fmt = "%H:%M:%S" if time_text.count(":") == 2 else "%H:%M"
    return datetime.strptime(time_text, fmt)


def parse_duration(text: str) -> int | None:
    """Converte uma duração hh:mm ou hh:mm:ss em segundos."""
    parts = text.strip().split(":")
    if len(parts) not in (2, 3) or not all(p.isdigit() for p in parts):
        return None
    values = [int(p) for p in parts] + [0]
    return values[0] * 3600 + values[1] * 60 + values[2]


def now_time() -> datetime:
    """Horário atual na mesma base de data usada por parse_time."""
    return parse_time(datetime.now().strftime("%H:%M:%S"))


def extract_times(text: str) -> list[str]:
    """Extrai os horários válidos do texto, na ordem em que aparecem."""
    times = []
    for match in TIME_PATTERN.findall(text):
        try:
            parse_time(match)
        except ValueError:
            continue  # ex.: 25:00 ou 12:75
        times.append(match)
    return times


def period_seconds(start_str: str, end_str: str) -> float:
    """Duração entre dois pontos; se a saída for menor que a entrada, cruzou a meia-noite."""
    start = parse_time(start_str)
    end = parse_time(end_str)
    if end < start:
        end += timedelta(days=1)
    return (end - start).total_seconds()


def elapsed_since(start_str: str) -> float:
    """Segundos desde o ponto em aberto até agora (0 se o ponto ainda está no futuro)."""
    now = now_time()
    start = parse_time(start_str)
    # Ponto até 12h à frente do horário atual ainda não aconteceu; mais que isso é turno que virou a noite.
    if now < start and (start - now) < timedelta(hours=12):
        return 0
    return period_seconds(start_str, now.strftime("%H:%M:%S"))


def build_periods(times: list[str]) -> tuple[list[tuple[str, str, float]], str | None]:
    """Agrupa os pontos em pares (entrada, saída). Retorna os períodos fechados e o ponto em aberto, se houver."""
    periods = []
    open_time = None
    for i in range(0, len(times), 2):
        if i + 1 < len(times):
            periods.append((times[i], times[i + 1], period_seconds(times[i], times[i + 1])))
        else:
            open_time = times[i]
    return periods, open_time


def format_duration(seconds: float) -> str:
    seconds = int(seconds)
    return f"{seconds // 3600:02d}:{(seconds % 3600) // 60:02d}:{seconds % 60:02d}"


def format_subtotal(seconds: float) -> str:
    seconds = int(seconds)
    return f"{seconds // 3600:02d}h {(seconds % 3600) // 60:02d}m"
