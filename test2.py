from collections import defaultdict, deque

EPSILON = 'ε'


class NFA:
    def __init__(self):
        self.transitions = defaultdict(lambda: defaultdict(set))
        self.start_state = None
        self.accept_states = set()
        self.states = set()
        self.alphabet = set()


class DFA:
    def __init__(self):
        self.transitions = {}
        self.start_state = None
        self.accept_states = set()
        self.states = set()


# ---------- Helper Functions ----------

def epsilon_closure(nfa, states):
    """Compute epsilon-closure of given set of states"""
    stack = list(states)
    closure = set(states)

    while stack:
        state = stack.pop()
        for next_state in nfa.transitions[state][EPSILON]:
            if next_state not in closure:
                closure.add(next_state)
                stack.append(next_state)

    return closure


def move(nfa, states, symbol):
    """Move from a set of states on a symbol"""
    result = set()
    for state in states:
        result.update(nfa.transitions[state][symbol])
    return result


# ---------- Subset Construction ----------

def nfa_to_dfa(nfa):
    dfa = DFA()

    start_closure = frozenset(epsilon_closure(nfa, {nfa.start_state}))
    dfa.start_state = start_closure

    queue = deque([start_closure])
    dfa.states.add(start_closure)

    while queue:
        current = queue.popleft()

        for symbol in nfa.alphabet:
            if symbol == EPSILON:
                continue

            next_states = move(nfa, current, symbol)
            next_closure = frozenset(epsilon_closure(nfa, next_states))

            if not next_closure:
                continue

            if next_closure not in dfa.states:
                dfa.states.add(next_closure)
                queue.append(next_closure)

            dfa.transitions.setdefault(current, {})[symbol] = next_closure

    # Mark accept states
    for state in dfa.states:
        if any(s in nfa.accept_states for s in state):
            dfa.accept_states.add(state)

    return dfa


# ---------- Example Usage ----------

if __name__ == "__main__":
    nfa = NFA()

    # Define NFA states
    nfa.states = {0, 1, 2}
    nfa.start_state = 0
    nfa.accept_states = {2}
    nfa.alphabet = {'a', 'b', EPSILON}

    # Transitions
    nfa.transitions[0]['a'].add(0)
    nfa.transitions[0][EPSILON].add(1)
    nfa.transitions[1]['b'].add(2)

    dfa = nfa_to_dfa(nfa)

    print("DFA States:")
    for state in dfa.states:
        print(state)

    print("\nDFA Accept States:")
    for state in dfa.accept_states:
        print(state)

    print("\nDFA Transitions:")
    for state, trans in dfa.transitions.items():
        for symbol, target in trans.items():
            print(f"{state} --{symbol}--> {target}")
