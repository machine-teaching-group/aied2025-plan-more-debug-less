def names():
    import re
    simple_string = """Amy is 5 years old, and her sister Mary is 2 years old. 
    Ruth and Peter, their parents, have 3 kids."""

    ### FIX CODE BELOW  
    pattern = r'[A-Z][a-z]{1,100}'
    match = re.findall(pattern, simple_string)
    ### FIX CODE ABOVE  
        
    return match