from lexer import lexer as lex

with open("program.bmstu", "r") as f:
    pr = f.read()
    cur_lex = lex(pr)
    cur_lex.ch_symbol
    # print(cur_lex.ch_symbol(), cur_lex.cur_symbol, cur_lex.cur_string, cur_lex.cur_column)
