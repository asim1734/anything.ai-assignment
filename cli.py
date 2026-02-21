import typer
from rich.console import Console
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order
from bot.validators import validate_side, validate_positive_float

app = typer.Typer(help="Binance Futures Testnet Trading Bot")
console = Console()

def print_success(response: dict):
    """Helper to format and print order responses consistently."""
    console.print("[green]Order Successful![/green]")
    console.print(f"[cyan]Order ID:[/cyan] {response.get('orderId') or response.get('algoId')}")
    console.print(f"[cyan]Status:[/cyan] {response.get('status') or response.get('algoStatus')}")
    console.print(f"[cyan]Executed Qty:[/cyan] {response.get('executedQty', '0.0')}")
    console.print(f"[cyan]Avg Price:[/cyan] {response.get('avgPrice', '0.0')}")

@app.command()
def market(symbol: str, side: str, quantity: float):
    """Place a MARKET order."""
    try:
        side = validate_side(side)
        quantity = validate_positive_float(quantity, "quantity")
        
        console.print(f"[yellow]Placing MARKET {side} order for {quantity} {symbol}...[/yellow]")
        response = place_market_order(symbol, side, quantity)
        print_success(response)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@app.command()
def limit(symbol: str, side: str, quantity: float, price: float):
    """Place a LIMIT order."""
    try:
        side = validate_side(side)
        quantity = validate_positive_float(quantity, "quantity")
        price = validate_positive_float(price, "price")
        
        console.print(f"[yellow]Placing LIMIT {side} order for {quantity} {symbol} at {price}...[/yellow]")
        response = place_limit_order(symbol, side, quantity, price)
        print_success(response)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@app.command()
def stop_limit(symbol: str, side: str, quantity: float, price: float, stop_price: float):
    """Place a STOP-LIMIT order."""
    try:
        side = validate_side(side)
        quantity = validate_positive_float(quantity, "quantity")
        price = validate_positive_float(price, "price")
        stop_price = validate_positive_float(stop_price, "stop_price")
        
        console.print(f"[yellow]Placing STOP-LIMIT {side} order for {quantity} {symbol} at {price} (Trigger: {stop_price})...[/yellow]")
        response = place_stop_limit_order(symbol, side, quantity, price, stop_price)
        print_success(response)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

if __name__ == "__main__":
    app()