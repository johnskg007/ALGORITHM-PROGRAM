import math

def master_theorem(a, b, k):
    """
    Solves recurrence of form:
    T(n) = aT(n/b) + n^k
    """

    log_value = math.log(a, b)

    result = ""
    result += "Recurrence: T(n) = {}T(n/{}) + n^{}\n\n".format(a, b, k)
    result += "Extracted Parameters:\n"
    result += "a = {}\n".format(a)
    result += "b = {}\n".format(b)
    result += "f(n) = n^{}\n\n".format(k)

    result += "n^(log_b a) = n^{:.4f}\n\n".format(log_value)

    # Compare k with log_b(a)
    if k < log_value:
        case = "Case 1"
        complexity = "O(n^{:.4f})".format(log_value)
    elif k == log_value:
        case = "Case 2"
        complexity = "O(n^{} log n)".format(k)
    else:
        case = "Case 3"
        complexity = "O(n^{})".format(k)

    result += "Master Theorem Case: {}\n".format(case)
    result += "Final Time Complexity: {}\n".format(complexity)

    return result


def main():
    # Given recurrence: T(n) = 3T(n/2) + n
    a = 3
    b = 2
    k = 1   # because f(n) = n^1

    output = master_theorem(a, b, k)

    print(output)

    with open("master_theorem_output.txt", "w") as f:
        f.write(output)

    print("Results saved to master_theorem_output.txt")


if __name__ == "__main__":
    main()
