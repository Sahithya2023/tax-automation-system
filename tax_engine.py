STANDARD_DEDUCTION = 75000


def slab_tax(
    income,
    slabs
):

    tax = 0
    previous = 0


    for limit, rate in slabs:

        if income > limit:

            tax += (
                limit
                -
                previous
            ) * rate

            previous = limit

        else:

            tax += (
                income
                -
                previous
            ) * rate

            break


    return max(
        0,
        round(tax)
    )




def add_cess(
    tax
):

    return round(
        tax
        *
        1.04
    )




def adjust_tds(
    tax,
    tds
):

    balance = round(
        tds
        -
        tax
    )


    if balance >= 0:

        return (
            "Refund",
            balance
        )


    return (

        "Pay Remaining",

        abs(balance)

    )




def calculate_old_regime(

    salary,

    d80c,

    d80d,

    tds

):


    d80c = min(
        d80c,
        150000
    )


    d80d = min(
        d80d,
        25000
    )


    deduction = (

        STANDARD_DEDUCTION

        +

        d80c

        +

        d80d

    )


    taxable = max(
        0,
        salary
        -
        deduction
    )


    slabs = [

        (250000, 0),

        (500000, 0.05),

        (1000000, 0.20),

        (float("inf"), 0.30)

    ]


    tax = add_cess(

        slab_tax(
            taxable,
            slabs
        )

    )


    status, amount = (

        adjust_tds(
            tax,
            tds
        )

    )


    return (

        taxable,

        tax,

        status,

        amount

    )




def calculate_new_regime(

    salary,

    tds

):


    taxable = max(

        0,

        salary

        -

        STANDARD_DEDUCTION

    )


    slabs = [

        (400000, 0),

        (800000, 0.05),

        (1200000, 0.10),

        (1600000, 0.15),

        (2000000, 0.20),

        (2400000, 0.25),

        (float("inf"), 0.30)

    ]


    tax = add_cess(

        slab_tax(
            taxable,
            slabs
        )

    )


    status, amount = (

        adjust_tds(
            tax,
            tds
        )

    )


    return (

        taxable,

        tax,

        status,

        amount

    )




def suggest_itr(
    salary
):


    if salary <= 5000000:

        return (
            "ITR-1"
        )


    return (
        "ITR-2"
    )