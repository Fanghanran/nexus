"""Nexus CLI 入口"""

from __future__ import annotations

import sys

import typer
from rich.console import Console

app = typer.Typer(
    name="nexus",
    help="Nexus — AI Agent Hub: a universal intelligent assistant framework",
    no_args_is_help=True,
)
console = Console()


@app.command()
def version() -> None:
    """显示版本号"""
    from nexus import __version__

    console.print(f"[bold green]Nexus[/bold green] v{__version__}")


@app.command()
def chat(
    config: str = typer.Option("configs/nexus.yaml", "--config", "-c", help="配置文件路径"),
    mode: str = typer.Option("auto", "--mode", "-m", help="模式：auto/professional/general"),
) -> None:
    """交互式聊天"""
    console.print("[bold green]Nexus[/bold green] — AI Agent Hub")
    console.print("输入 /help 查看帮助，/quit 退出\n")
    console.print("[yellow]⚠ 尚未实现[/yellow]")


@app.command()
def serve(
    config: str = typer.Option("configs/nexus.yaml", "--config", "-c", help="配置文件路径"),
    port: int = typer.Option(8081, "--port", "-p", help="服务端口"),
) -> None:
    """启动 Web 服务（REST API + Web Chat）"""
    console.print(f"[bold green]Nexus[/bold green] starting on port {port}...")
    console.print("[yellow]⚠ 尚未实现[/yellow]")


@app.command()
def patrol(
    config: str = typer.Option("configs/nexus.yaml", "--config", "-c", help="配置文件路径"),
) -> None:
    """执行一次巡检"""
    console.print("[bold green]Nexus[/bold green] — 执行巡检...")
    console.print("[yellow]⚠ 尚未实现[/yellow]")


def main() -> int:
    """主入口"""
    try:
        app()
        return 0
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
