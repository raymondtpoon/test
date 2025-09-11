def write_name(given_name,
               family_name="Johnson"):
    print(f"hello {given_name} {family_name}")

write_name("John",family_name="Isaacson")

def get_extent_of_rectangle(top_left_x=0,top_left_y=0,width=0,height=0):
    return ((top_left_x,top_left_y),
            (top_left_x+width,top_left_y+height))

print(get_extent_of_rectangle(height=6,width=10))