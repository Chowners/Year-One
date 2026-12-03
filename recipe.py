#Promps the input
units = input("Metric or Imperial units: ")
size = input("What size cookies do you want (Half),(Whole),(Double),(Triple): ")
#Code for Metric
if units == "Metric":
    if size == "Half":
        Butter = 275 * 0.5
        BrownSugar =  275 * 0.5
        GranSugar = 225 * 0.5
        Eggs = 2 * 0.5
        Ve = 1 * 0.5
        Flour = 475 * 0.5
        Bp = 2 * 0.5
        Choc = 300 * 0.5
    elif size == "Whole":
        Butter = 275
        BrownSugar =  275
        GranSugar = 225
        Eggs = 2
        Ve = 1
        Flour = 475
        Bp = 2
        Choc = 300
    elif size == "Double":
        Butter = 275 * 2
        BrownSugar =  275 * 2
        GranSugar = 225 * 2
        Eggs = 2 * 2
        Ve = 1 * 2
        Flour = 475 * 2
        Bp = 2 * 2
        Choc = 300 * 2
    elif size == "Triple":
        Butter = 275 * 3
        BrownSugar =  275 * 3
        GranSugar = 225 * 3
        Eggs = 2 * 3
        Ve = 1 * 3
        Flour = 475 * 3
        Bp = 2 * 3
        Choc = 300 * 3
    print(Butter,"grams of butter")
    print(BrownSugar,"grams of brown sugar")
    print(GranSugar,"grams of granulated sugar")
    print(Eggs,"eggs")
    print(Ve,"tablespoons of vanilla extract")
    print(Flour,"grams of flour")
    print(Bp,"baking powder")
    print(Choc,"grams of chocolate")
    print("")
    print("""
    To make the cookie dough, whisk together the flour, baking powder, bicarbonate of soda and salt in a large bowl. 
    Place the butter and sugars in a separate large bowl and, using an electric hand-held mixer, beat together for about 4–5 minutes until light. 
    Add the egg, beating until fully combined, then briefly mix in the vanilla.

    Add the flour mixture and mix just until a dough is formed. Add the chocolate and mix until evenly distributed.

    Chill the dough for 24–48 hours before baking. This process helps the flour to hydrate and makes for a better tasting cookie that is more likely to caramelise as it bakes. 
    You can skip this process but the dough will still need refrigerating for a few hours so that it can be rolled into balls and will bake without spreading too much.

    Preheat the oven to 180C/160C Fan/Gas 4 and line two baking trays with baking paper. 
    Use your hands or an ice cream scoop to form balls of dough (about 60–70g/2¼–2½oz per cookie). 
    Sprinkle with a little sea salt and place onto the prepared baking trays, leaving 2.5–5cm/1–2in between each cookie.

    Bake, in batches of six, for about 16–18 minutes or until golden around the edges but still slightly pale in the middle. 
    Leave to cool for a few minutes before transferring to a wire rack to cool completely. 
    Serve immediately or keep in a sealed container for up to 4 days.
    """)
#Code for Imperial
elif units == "Imperial":
    if size == "Half":
        Butter = 9.75 * 0.5
        BrownSugar =  9.75 * 0.5
        GranSugar = 8 * 0.5
        Eggs = 2 * 0.5
        Ve = 1 * 0.5
        Flour = 17 * 0.5
        Bp = 2 * 0.5
        Choc = 10.5 * 0.5
    elif size == "Whole":
        Butter = 9.75
        BrownSugar =  9.75
        GranSugar = 8
        Eggs = 2
        Ve = 1
        Flour = 17
        Bp = 2
        Choc = 10.5
    elif size == "Double":
        Butter = 9.75 * 2
        BrownSugar =  9.75 * 2
        GranSugar = 8 * 2
        Eggs = 2 * 2
        Ve = 1 * 2
        Flour = 17 * 2
        Bp = 2 * 2
        Choc = 10.5 * 2
    elif size == "Triple":
        Butter = 9.75 * 3
        BrownSugar =  9.75 * 3
        GranSugar = 8 * 3
        Eggs = 2 * 3
        Ve = 1 * 3
        Flour = 17 * 3
        Bp = 2 * 3
        Choc = 10.5 * 3
    print(Butter,"Oz of butter")
    print(BrownSugar,"Oz of brown sugar")
    print(GranSugar,"Oz of granulated sugar")
    print(Eggs,"eggs")
    print(Ve,"tablespoons of vanilla extract")
    print(Flour,"Oz of flour")
    print(Bp,"baking powder")
    print(Choc,"Oz of chocolate")
    print("")
    print("""
    To make the cookie dough, whisk together the flour, baking powder, bicarbonate of soda and salt in a large bowl. 
    Place the butter and sugars in a separate large bowl and, using an electric hand-held mixer, beat together for about 4–5 minutes until light. 
    Add the egg, beating until fully combined, then briefly mix in the vanilla.

    Add the flour mixture and mix just until a dough is formed. Add the chocolate and mix until evenly distributed.

    Chill the dough for 24–48 hours before baking. This process helps the flour to hydrate and makes for a better tasting cookie that is more likely to caramelise as it bakes. 
    You can skip this process but the dough will still need refrigerating for a few hours so that it can be rolled into balls and will bake without spreading too much.

    Preheat the oven to 180C/160C Fan/Gas 4 and line two baking trays with baking paper. 
    Use your hands or an ice cream scoop to form balls of dough (about 60–70g/2¼–2½oz per cookie). 
    Sprinkle with a little sea salt and place onto the prepared baking trays, leaving 2.5–5cm/1–2in between each cookie.

    Bake, in batches of six, for about 16–18 minutes or until golden around the edges but still slightly pale in the middle. 
    Leave to cool for a few minutes before transferring to a wire rack to cool completely. 
    Serve immediately or keep in a sealed container for up to 4 days.
    """)
else:
    print("Error")