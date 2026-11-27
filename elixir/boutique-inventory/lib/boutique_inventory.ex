defmodule BoutiqueInventory do
  def sort_by_price(inventory), do: Enum.sort(inventory, &(&1.price <= &2.price ))
  
  def with_missing_price(inventory) do
    Enum.filter(inventory, &(is_nil(&1.price)))
  end

  def update_names([], _, _), do: []
  def update_names(inventory, old_word, new_word) do
    inventory |> Enum.map(fn 
      {:name, value} -> {:name, String.replace(value, old_word, new_word)}
      other_pair -> other_pair
    end) |>
    Map.new()
  end

  def increase_quantity(item, count) do
    # Please implement the increase_quantity/2 function
  end

  def total_quantity(item) do
    # Please implement the total_quantity/1 function
  end
end
