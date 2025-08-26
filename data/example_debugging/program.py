def names():
    import re
    simple_string = """Amy is 5 years old, and her sister Mary is 2 years old. 
    Ruth and Peter, their parents, have 3 kids."""

    ### FIX CODE BELOW  
    pattern = r'\b[A-Z]\w*'
    match = re.finditer(pattern, simple_string)
    ### FIX CODE ABOVE  
    
    return match