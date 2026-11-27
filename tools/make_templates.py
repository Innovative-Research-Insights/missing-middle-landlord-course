"""Builds the six Excel templates for the Small-Scale Landlord Course.
Run:  python make_templates.py <output_dir>
"""
import sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

OUT = sys.argv[1]
F = "Arial"
INK = "1F2A44"
BLUE = Font(name=F, size=10, color="0000FF")
BLACK = Font(name=F, size=10)
BOLD = Font(name=F, size=10, bold=True)
NOTE = Font(name=F, size=9, italic=True, color="595959")
TITLE = Font(name=F, size=14, bold=True, color=INK)
HDR = Font(name=F, size=10, bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor=INK)
SEC = PatternFill("solid", fgColor="D9E1F2")
INP = PatternFill("solid", fgColor="FFF2CC")
RES = PatternFill("solid", fgColor="E2EFDA")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
USD = '$#,##0;($#,##0);"-"'
USD2 = '$#,##0.00;($#,##0.00);"-"'
PCT = '0.0%'
PCT2 = '0.00%'
DATE = 'mm/dd/yyyy'
WRAP = Alignment(wrap_text=True, vertical="top")


def base(ws, widths, landscape=True):
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.gridLines = False
    ws.sheet_view.showGridLines = False


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = TITLE
    if sub:
        ws["A2"] = sub
        ws["A2"].font = NOTE


def header(ws, row, labels):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=i + 1, value=l)
        c.font = HDR; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    ws.row_dimensions[row].height = 32


def section(ws, row, text, ncols=4):
    for c in range(1, ncols + 1):
        ws.cell(row=row, column=c).fill = SEC
    ws.cell(row=row, column=1, value=text).font = BOLD


def inp(ws, ref, value, fmt=None):
    c = ws[ref]; c.value = value; c.font = BLUE; c.fill = INP; c.border = BOX
    if fmt: c.number_format = fmt
    return c


def calc(ws, ref, formula, fmt=None, bold=False, result=False):
    c = ws[ref]; c.value = formula; c.font = BOLD if bold else BLACK; c.border = BOX
    if fmt: c.number_format = fmt
    if result: c.fill = RES
    return c


def label(ws, ref, text, bold=False, note=False):
    c = ws[ref]; c.value = text
    c.font = NOTE if note else (BOLD if bold else BLACK)
    c.alignment = WRAP
    return c


def start_here(wb, name, purpose, steps, cautions):
    ws = wb.active; ws.title = "Start Here"
    base(ws, [110], landscape=False)
    ws["A1"] = name; ws["A1"].font = TITLE
    ws["A2"] = "Small-Scale Landlord Course template. Educational tool only; not financial, tax, or legal advice."
    ws["A2"].font = NOTE
    r = 4
    ws.cell(row=r, column=1, value="Purpose").font = BOLD; r += 1
    ws.cell(row=r, column=1, value=purpose).alignment = WRAP; ws.cell(row=r, column=1).font = BLACK
    ws.row_dimensions[r].height = 45; r += 2
    ws.cell(row=r, column=1, value="Color key").font = BOLD; r += 1
    c = ws.cell(row=r, column=1, value="Yellow cells with blue text are inputs. Type over them with your own figures."); c.font = BLUE; c.fill = INP; r += 1
    c = ws.cell(row=r, column=1, value="White cells with black text are formulas. Do not type in them."); c.font = BLACK; r += 1
    c = ws.cell(row=r, column=1, value="Green cells are key results."); c.font = BLACK; c.fill = RES; r += 2
    ws.cell(row=r, column=1, value="How to use").font = BOLD; r += 1
    for i, s in enumerate(steps, 1):
        c = ws.cell(row=r, column=1, value=f"{i}. {s}"); c.font = BLACK; c.alignment = WRAP
        ws.row_dimensions[r].height = 30; r += 1
    r += 1
    ws.cell(row=r, column=1, value="Cautions").font = BOLD; r += 1
    for s in cautions:
        c = ws.cell(row=r, column=1, value="- " + s); c.font = BLACK; c.alignment = WRAP
        ws.row_dimensions[r].height = 30; r += 1
    r += 1
    ws.cell(row=r, column=1, value="The example figures are illustrative only. They do not describe a real property or a market estimate.").font = NOTE
    return ws


# ---------------------------------------------------------------- 1. PRO FORMA
def pro_forma():
    wb = Workbook()
    start_here(wb, "Owner-Occupant Pro Forma (2 to 4 Units)",
        "Estimate what a two-to-four unit property will cost you to own while you live in one unit, and how it performs as an investment. Used in Week 5 and refined in Week 6. The example is Case A (Tasha's duplex) from the course case studies.",
        ["Go to the Inputs sheet. Replace every yellow cell with figures for your property: price, loan terms from a lender, market rent for each unit, any actual rent on an existing lease, and operating assumptions.",
         "Mark the unit you will live in with Y in the 'Owner lives here' column. Leave unused unit rows at 0.",
         "Read the Pro Forma sheet. It reports three separate measures: (1) household affordability, (2) actual rental cash flow with you living in one unit, and (3) stabilized investment performance with every unit rented at market rent.",
         "Complete the Cash to Close sheet from your Loan Estimate.",
         "The 5-Year Projection sheet shows how rents, costs, loan balance, and equity may change. Adjust the growth rates on the Inputs sheet."],
        ["Terminology: net operating income (NOI) is income after vacancy and operating expenses, BEFORE capital reserve deposits and BEFORE debt service. Cap rate and DSCR use that figure. Reserves are subtracted afterward. Some lenders subtract a replacement reserve before NOI; ask which definition they use.",
         "Loan limits, mortgage insurance rates, and qualifying rules change. Confirm every loan figure with a loan officer.",
         "The lender ratios and the FHA self-sufficiency test shown here are simplified for learning. Your lender's calculation controls.",
         "Mortgage insurance is modeled as a level annual percentage of the base loan. Actual FHA and private mortgage insurance decline or drop off under rules this tool does not model.",
         "The tool does not calculate income taxes or depreciation."])

    ws = wb.create_sheet("Inputs")
    base(ws, [46, 18, 16, 18, 62, 4], landscape=False)
    title(ws, "Inputs", "Type over the yellow cells. Percentages are entered as percentages (for example 3.5%).")
    section(ws, 3, "PURCHASE", 5)
    rows = [
        (4, "Purchase price", 245000, USD, "Case A example."),
        (5, "Number of units (2, 3, or 4)", 2, "0", "Used for the FHA self-sufficiency test."),
        (6, "Closing costs and prepaid items (% of price)", 0.03, PCT, "Quick estimate. Itemize on the Cash to Close sheet from your Loan Estimate."),
        (7, "Initial repairs and move-in costs", 3500, USD, "From your inspection and the rehab budget estimator."),
        (8, "Seller credits and down payment assistance", 3000, USD, "Subtracted from cash needed."),
    ]
    section(ws, 9, "FINANCING", 5)
    rows += [
        (10, "Loan program (label only)", "FHA 203(b)", None, "For your reference. Does not change the math."),
        (11, "Down payment (% of price)", 0.035, PCT, "FHA minimum 3.5%; conventional owner-occupied 2 to 4 unit minimum 5% (2026). Confirm with lender."),
        (12, "Interest rate (annual)", 0.0675, PCT2, "From a lender quote."),
        (13, "Loan term (years)", 30, "0", ""),
        (14, "Upfront mortgage insurance financed (% of base loan)", 0.0175, PCT2, "FHA charges 1.75% upfront, usually added to the loan. Enter 0% for conventional."),
        (15, "Annual mortgage insurance (% of base loan)", 0.0055, PCT2, "Varies by program, down payment, and credit. Ask your lender. Enter 0% if none."),
    ]
    for r, l, v, fmt, n in rows:
        label(ws, f"A{r}", l); inp(ws, f"B{r}", v, fmt); label(ws, f"E{r}", n, note=True)

    section(ws, 17, "RENTS: enter every unit, including yours", 5)
    for i, h in enumerate(["Unit", "Market rent / month", "Owner lives here? (Y/N)", "Actual rent now (if a lease sets a different rent)", "Note"]):
        c = ws.cell(row=18, column=i + 1, value=h); c.font = HDR; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[18].height = 44
    dv = DataValidation(type="list", formula1='"Y,N"', allow_blank=False)
    ws.add_data_validation(dv)
    units = [("Unit A", 1250, "Y", None), ("Unit B", 1250, "N", 1050), ("Unit C", 0, "N", None), ("Unit D", 0, "N", None)]
    for i, (u, rent, occ, act) in enumerate(units):
        r = 19 + i
        label(ws, f"A{r}", u); inp(ws, f"B{r}", rent, USD); inp(ws, f"C{r}", occ); dv.add(f"C{r}"); inp(ws, f"D{r}", act, USD)
        ws[f"C{r}"].alignment = Alignment(horizontal="center")
        # helper: rent counted this year for the owner-occupied view
        c = ws[f"F{r}"]; c.value = f'=IF(C{r}="Y",0,IF(D{r}="",B{r},D{r}))'; c.font = Font(name=F, size=8, color="FFFFFF"); c.number_format = "0"
    label(ws, "E19", "Enter the rent your own unit would bring if rented. Mark exactly one unit Y.", note=True)
    label(ws, "E20", "Case A: an inherited lease at $1,050 while market rent is $1,250.", note=True)
    label(ws, "E21", "Leave at 0 if the building has fewer units.", note=True)
    label(ws, "A23", "Other monthly income (laundry, parking, storage)"); inp(ws, "B23", 0, USD)

    section(ws, 25, "OPERATING ASSUMPTIONS", 5)
    ops = [
        (26, "Vacancy and collection loss (% of rent)", 0.06, PCT, "Commonly 5% to 8% in a stable market. One empty month is 8.3% for that unit."),
        (27, "Property tax (annual)", 2650, USD, "County tax bill. Expect a change at the next reappraisal."),
        (28, "Insurance (annual)", 1750, USD, "From an agent's quote for your occupancy and unit count."),
        (29, "Repairs and routine maintenance (% of all-unit market rent)", 0.06, PCT, "Often 5% to 10%; more for older buildings."),
        (30, "Capital reserve deposit (monthly)", 350, USD, "From the CapEx Reserve Planner. NOT an operating expense: subtracted after NOI."),
        (31, "Owner-paid utilities (monthly)", 70, USD, "Water, sewer, trash, common-area electric that you pay."),
        (32, "Lawn, snow, and pest service (monthly)", 45, USD, ""),
        (33, "Management fee (% of collected rent)", 0.0, PCT, "0% if self-managed. Licensed managers commonly charge about 8% to 12%."),
        (34, "Other annual costs (software, legal, accounting, licenses)", 300, USD, ""),
    ]
    for r, l, v, fmt, n in ops:
        label(ws, f"A{r}", l); inp(ws, f"B{r}", v, fmt); label(ws, f"E{r}", n, note=True)

    section(ws, 36, "YOUR HOUSEHOLD AND THE LENDER", 5)
    hh = [(37, "Gross monthly household income (before rent)", 5333, USD, "Before taxes."),
          (38, "Other monthly debt payments", 520, USD, "Car, student loans, card minimums."),
          (39, "Share of rent lenders count (%)", 0.75, PCT, "75% is the common convention for qualifying income and the FHA self-sufficiency test."),
          (40, "What you pay for housing now (monthly)", 1275, USD, "Current rent or mortgage plus utilities you would no longer pay."),
          (41, "Your total savings today", 27000, USD, "Used to show what is left after closing.")]
    for r, l, v, fmt, n in hh:
        label(ws, f"A{r}", l); inp(ws, f"B{r}", v, fmt); label(ws, f"E{r}", n, note=True)

    section(ws, 43, "FIVE-YEAR PROJECTION ASSUMPTIONS", 5)
    for r, l, v in [(44, "Annual rent growth", 0.03), (45, "Annual expense growth", 0.03), (46, "Annual property appreciation", 0.03)]:
        label(ws, f"A{r}", l); inp(ws, f"B{r}", v, PCT)
    label(ws, "E44", "Assumptions, not forecasts. Test lower figures, including 0%.", note=True)
    for r in range(4, 47):
        if r != 18: ws.row_dimensions[r].height = 26 if ws[f"E{r}"].value and len(str(ws[f"E{r}"].value)) > 55 else 15

    # ---- Pro Forma sheet
    pf = wb.create_sheet("Pro Forma")
    base(pf, [56, 22, 22, 62], landscape=True)
    title(pf, "Pro Forma: Year 1", "All figures flow from the Inputs sheet. NOI is stated before capital reserves and before debt service.")
    I = "Inputs!"
    section(pf, 3, "LOAN AND CASH NEEDED")
    L = [
        (4, "Down payment", f"={I}B4*{I}B11", USD, ""),
        (5, "Base loan amount", f"={I}B4-B4", USD, ""),
        (6, "Upfront mortgage insurance financed", f"=B5*{I}B14", USD, ""),
        (7, "Total loan amount", "=B5+B6", USD, "Compare with the current loan limit for your county and unit count."),
        (8, "Monthly principal and interest", f"=-PMT({I}B12/12,{I}B13*12,B7)", USD2, ""),
        (9, "Monthly mortgage insurance", f"=B5*{I}B15/12", USD2, ""),
        (10, "Monthly property tax", f"={I}B27/12", USD2, ""),
        (11, "Monthly insurance", f"={I}B28/12", USD2, ""),
        (12, "Total monthly mortgage payment (PITI + MI)", "=SUM(B8:B11)", USD2, "What the lender collects each month."),
        (13, "Closing costs and prepaid items (estimate)", f"={I}B4*{I}B6", USD, "See the Cash to Close sheet for an itemized figure."),
        (14, "Total cash needed to close and move in", f"=B4+B13+{I}B7-{I}B8", USD, "Down payment + closing costs + initial repairs - credits."),
        (15, "Savings left after closing", f"={I}B41-B14", USD, ""),
        (16, "Months of the full payment left in savings", "=IF(B12>0,B15/B12,0)", "0.0", "Course recommendation: at least 3, plus an opening capital reserve."),
    ]
    for r, l, f, fmt, n in L:
        b = r in (12, 14, 16)
        label(pf, f"A{r}", l, bold=b); calc(pf, f"B{r}", f, fmt, bold=b, result=b); label(pf, f"D{r}", n, note=True)

    header(pf, 18, ["ANNUAL OPERATING STATEMENT", "You live in one unit (actual rents)", "All units rented at market (stabilized)", "Notes"])
    allrent = f"SUM({I}B19:{I}B22)"
    rented = f"SUM({I}F19:{I}F22)"
    S = [
        (19, "Gross potential rent", f"=({rented}+{I}B23)*12", f"=({allrent}+{I}B23)*12", "Left: rented units at their actual rent. Right: every unit at market rent."),
        (20, "Less: vacancy and collection loss", f"=-B19*{I}B26", f"=-C19*{I}B26", ""),
        (21, "Effective gross income", "=B19+B20", "=C19+C20", ""),
        (22, "Property tax", f"={I}B27", f"={I}B27", ""),
        (23, "Insurance", f"={I}B28", f"={I}B28", ""),
        (24, "Repairs and routine maintenance", f"={allrent}*12*{I}B29", f"={allrent}*12*{I}B29", "Based on all units, since you maintain the whole building."),
        (25, "Owner-paid utilities", f"={I}B31*12", f"={I}B31*12", ""),
        (26, "Lawn, snow, and pest service", f"={I}B32*12", f"={I}B32*12", ""),
        (27, "Management fee", f"=B21*{I}B33", f"=C21*{I}B33", ""),
        (28, "Other annual costs", f"={I}B34", f"={I}B34", ""),
        (29, "Total operating expenses", "=SUM(B22:B28)", "=SUM(C22:C28)", "Excludes capital reserves and mortgage payments."),
        (30, "Net operating income (NOI), before reserves", "=B21-B29", "=C21-C29", "Conventional NOI. Used for cap rate and DSCR."),
        (31, "Less: capital reserve deposits", f"=-{I}B30*12", f"=-{I}B30*12", "Savings for roof, HVAC, and other replacements."),
        (32, "Less: debt service (principal, interest, mortgage insurance)", "=-(B8+B9)*12", "=-(B8+B9)*12", ""),
        (33, "Cash flow after reserves and debt service", "=B30+B31+B32", "=C30+C31+C32", "Left column is usually negative for an owner-occupant: it is your cost of housing."),
    ]
    for r, l, fb, fc, n in S:
        b = r in (21, 29, 30, 33)
        label(pf, f"A{r}", l, bold=b); calc(pf, f"B{r}", fb, USD, bold=b); calc(pf, f"C{r}", fc, USD, bold=b, result=r == 30)
        label(pf, f"D{r}", n, note=True)

    section(pf, 35, "MEASURE 1. HOUSEHOLD AFFORDABILITY: what does my household pay to live here?")
    H = [
        (36, "Net monthly housing cost to you", "=-B33/12", USD, "Mortgage payment + operating costs + reserve deposit - rent collected.", True),
        (37, "What you pay for housing now", f"={I}B40", USD, "", False),
        (38, "Monthly difference (positive = you save)", "=B37-B36", USD, "", True),
        (39, "Net housing cost as a share of your gross income", f"=IF({I}B37>0,B36/{I}B37,0)", PCT, "", False),
        (40, "Housing cost in a month with no rent at all", "=(B29-B27-B31-B32)/12", USD, "Could your household carry this for three months?", False),
    ]
    for r, l, f, fmt, n, res in H:
        label(pf, f"A{r}", l, bold=res); calc(pf, f"B{r}", f, fmt, bold=res, result=res); label(pf, f"D{r}", n, note=True)

    section(pf, 42, "MEASURE 2. ACTUAL RENTAL CASH FLOW: what does the building earn this year, with me in one unit?")
    A2 = [(43, "NOI at actual rents, before reserves", "=B30", USD, ""), (44, "Cash flow after reserves and debt service", "=B33", USD, "The shortfall is what you pay as housing cost.")]
    for r, l, f, fmt, n in A2:
        label(pf, f"A{r}", l); calc(pf, f"B{r}", f, fmt, result=True); label(pf, f"D{r}", n, note=True)

    section(pf, 46, "MEASURE 3. STABILIZED INVESTMENT PERFORMANCE: every unit rented at market")
    M = [
        (47, "Net operating income (NOI), before reserves", "=C30", USD, ""),
        (48, "Capitalization rate", f"=IF({I}B4>0,C30/{I}B4,0)", PCT2, "NOI divided by price."),
        (49, "Debt service coverage ratio (DSCR)", "=IF(C32<>0,C30/-C32,0)", '0.00"x"', "NOI divided by annual debt service. Below 1.00x, the building does not cover its loan."),
        (50, "Cash flow after reserves and debt service", "=C33", USD, ""),
        (51, "Cash-on-cash return", "=IF(B14>0,C33/B14,0)", PCT2, "Cash flow after reserves and debt, divided by cash invested."),
        (52, "Gross rent multiplier", f"=IF({allrent}>0,{I}B4/({allrent}*12),0)", '0.0"x"', "Price divided by annual gross rent. Screening tool only."),
        (53, "Break-even occupancy", "=IF(C19>0,(C29-C31-C32)/C19,0)", PCT, "Share of potential rent needed to cover expenses, reserves, and debt."),
        (54, "Operating expense ratio", "=IF(C21>0,C29/C21,0)", PCT, "Operating expenses divided by effective gross income."),
    ]
    for r, l, f, fmt, n in M:
        label(pf, f"A{r}", l); calc(pf, f"B{r}", f, fmt, result=True); label(pf, f"D{r}", n, note=True)

    section(pf, 56, "THE LENDER'S VIEW (simplified): qualifying is not the same as affording")
    T = [
        (57, "Rental income a lender may count (monthly)", f"={rented}*{I}B39", USD, "Ask each lender how they treat it."),
        (58, "Qualifying income", f"={I}B37+B57", USD, ""),
        (59, "Housing ratio (payment / qualifying income)", "=IF(B58>0,B12/B58,0)", PCT, "Limits vary by program and credit profile."),
        (60, "Total debt-to-income ratio", f"=IF(B58>0,(B12+{I}B38)/B58,0)", PCT, "The lender's formula leaves out your repairs and reserves."),
        (61, "FHA self-sufficiency: counted rent from ALL units (monthly)", f"={allrent}*{I}B39", USD, "Applies to 3 and 4 unit FHA purchases only."),
        (62, "FHA self-sufficiency: payment to cover (PITI + MI)", "=B12", USD, ""),
        (63, "FHA self-sufficiency result", f"=IF({I}B5<3,\"Not required (2 units)\",IF(B61>=B62,\"PASS\",\"FAIL\"))", None, "Conventional loans have no comparable test."),
    ]
    for r, l, f, fmt, n in T:
        label(pf, f"A{r}", l); calc(pf, f"B{r}", f, fmt, result=r == 63); label(pf, f"D{r}", n, note=True)
    pf["B63"].alignment = Alignment(horizontal="right")

    section(pf, 65, "STRESS TESTS: net monthly housing cost to you")
    P = [
        (66, "Base case", "=B36", ""),
        (67, "Interest rate 1 point higher", f"=B36+(-PMT(({I}B12+0.01)/12,{I}B13*12,B7)-B8)", "Payment recalculated at the higher rate."),
        (68, "Interest rate 1 point lower", f"=B36+(-PMT(({I}B12-0.01)/12,{I}B13*12,B7)-B8)", ""),
        (69, "Largest rental unit vacant 3 extra months (averaged over the year)", f"=B36+MAX({I}F19:{I}F22)*3/12", ""),
        (70, "Property tax and insurance each rise 20%", f"=B36+({I}B27+{I}B28)*0.2/12", ""),
    ]
    for r, l, f, n in P:
        label(pf, f"A{r}", l); calc(pf, f"B{r}", f, USD); label(pf, f"D{r}", n, note=True)
    for r in range(4, 71):
        if pf[f"D{r}"].value and len(str(pf[f"D{r}"].value)) > 60: pf.row_dimensions[r].height = 26
    pf.freeze_panes = "B4"

    # ---- Cash to close
    cc = wb.create_sheet("Cash to Close")
    base(cc, [58, 18, 60], landscape=False)
    title(cc, "Cash to Close (itemized)", "Enter figures from your Loan Estimate. The example is Case A.")
    section(cc, 3, "WHAT YOU BRING TO CLOSING", 3)
    items = [(4, "Down payment", "='Pro Forma'!B4", None, "From the Pro Forma sheet."),
             (5, "Lender fees: origination, underwriting, points", 1450, "in", "Loan Estimate, section A."),
             (6, "Appraisal and credit report", 700, "in", "Loan Estimate, section B."),
             (7, "Attorney fee, title search, title insurance, recording", 1650, "in", "Loan Estimate, sections B, C, and E."),
             (8, "Prepaid interest to month end", 650, "in", "Loan Estimate, section F."),
             (9, "First-year hazard insurance premium", 1750, "in", "Loan Estimate, section F."),
             (10, "Escrow deposits for taxes and insurance", 1150, "in", "Loan Estimate, section G."),
             (11, "Closing costs and prepaid items", "=SUM(B5:B10)", None, "Compare with the estimate on the Pro Forma sheet."),
             (12, "Less: due diligence fee and earnest money already paid", 2000, "in", "Credited to you at closing."),
             (13, "Less: seller credits", 3000, "in", ""),
             (14, "Less: down payment assistance", 0, "in", ""),
             (15, "Less: tenant deposits and prorated rent credited to you", 900, "in", "Deposits are the tenants' money. Move them to the trust account at once."),
             (16, "Cash due at closing", "=B4+B11-B12-B13-B14-B15", None, "")]
    for r, l, v, kind, n in items:
        label(cc, f"A{r}", l, bold=r in (11, 16))
        if kind == "in": inp(cc, f"B{r}", v, USD)
        else: calc(cc, f"B{r}", v, USD, bold=r in (11, 16), result=r == 16)
        label(cc, f"C{r}", n, note=True)
    section(cc, 18, "TOTAL CASH THE PURCHASE REQUIRES", 3)
    t2 = [(19, "Cash due at closing", "=B16", None, ""), (20, "Paid before closing: due diligence fee and earnest money", "=B12", None, ""),
          (21, "Inspections and survey paid before closing", 0, "in", "Case A includes these in the repairs and move-in line."),
          (22, "Repairs and move-in costs in the first month", "=Inputs!B7", None, "From the Inputs sheet."),
          (23, "Tenant deposits to place in the trust account", "=B15", None, ""),
          (24, "Total cash required", "=SUM(B19:B23)", None, ""),
          (25, "Savings today", "=Inputs!B41", None, ""), (26, "Savings after closing", "=B25-B24", None, ""),
          (27, "Months of the full payment in savings", "=IF('Pro Forma'!B12>0,B26/'Pro Forma'!B12,0)", "x", "Course recommendation: at least 3."),
          (28, "Months you could carry an empty building", "=IF('Pro Forma'!B40>0,B26/'Pro Forma'!B40,0)", "x", "")]
    for r, l, v, kind, n in t2:
        res = r in (24, 26, 27, 28)
        label(cc, f"A{r}", l, bold=res)
        if kind == "in": inp(cc, f"B{r}", v, USD)
        else: calc(cc, f"B{r}", v, "0.0" if kind == "x" else USD, bold=res, result=res)
        label(cc, f"C{r}", n, note=True)

    # ---- 5-year projection
    pj = wb.create_sheet("5-Year Projection")
    base(pj, [48, 16, 16, 16, 16, 16])
    title(pj, "Five-Year Projection (you live in one unit)", "Uses the growth assumptions on the Inputs sheet. A projection is not a forecast.")
    header(pj, 3, ["", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5"])
    cols = "BCDEF"
    rows = ["Year number", "Effective gross income (rented units)", "Operating expenses", "Net operating income, before reserves", "Capital reserve deposits",
            "Debt service", "Cash flow after reserves and debt service", "Net monthly housing cost to you", "Estimated property value (end of year)",
            "Loan balance (end of year)", "Estimated equity (end of year)"]
    for i, l in enumerate(rows):
        label(pj, f"A{4+i}", l, bold=i in (3, 7, 10))
    for k, c in enumerate(cols):
        calc(pj, f"{c}4", k + 1, "0")
        g_r = f"(1+Inputs!$B$44)^({c}$4-1)"; g_e = f"(1+Inputs!$B$45)^({c}$4-1)"
        calc(pj, f"{c}5", f"='Pro Forma'!$B$21*{g_r}", USD)
        calc(pj, f"{c}6", f"='Pro Forma'!$B$29*{g_e}", USD)
        calc(pj, f"{c}7", f"={c}5-{c}6", USD, bold=True)
        calc(pj, f"{c}8", f"=-'Pro Forma'!$B$31*{g_e}", USD)
        calc(pj, f"{c}9", "=-'Pro Forma'!$B$32", USD)
        calc(pj, f"{c}10", f"={c}7-{c}8-{c}9", USD)
        calc(pj, f"{c}11", f"=-{c}10/12", USD, bold=True, result=True)
        calc(pj, f"{c}12", f"=Inputs!$B$4*(1+Inputs!$B$46)^{c}$4", USD)
        calc(pj, f"{c}13", f"=-FV(Inputs!$B$12/12,{c}$4*12,-'Pro Forma'!$B$8,'Pro Forma'!$B$7)", USD)
        calc(pj, f"{c}14", f"={c}12-{c}13", USD, bold=True, result=True)
    label(pj, "A16", "Year 1 uses actual rents on existing leases. Later years apply rent growth to that starting point; adjust if a below-market lease will reset. Property tax and insurance may rise faster or slower than other costs, and mortgage insurance may fall or end.", note=True)
    pj.merge_cells("A16:F16"); pj.row_dimensions[16].height = 40
    wb.save(f"{OUT}/owner-occupant-pro-forma.xlsx")


# ---------------------------------------------------------------- 2. CAPEX
def capex():
    wb = Workbook()
    start_here(wb, "CapEx Reserve Planner",
        "Work out how much to save each month so that major replacements (roof, heating and cooling, water heaters, and so on) are paid from reserves. Used in Week 6.",
        ["On the Planner sheet, list each major component of your building. Add or delete rows inside the table as needed.",
         "Enter today's replacement cost from a contractor quote or your inspector, the typical useful life, and the component's current age.",
         "Enter your current reserve balance and an inflation assumption at the top.",
         "Carry 'Monthly reserve deposit needed' into the pro forma Inputs sheet."],
        ["Replacement costs and useful lives in the example are placeholders. Costs vary widely by building, region, and year. Replace every one with a local estimate.",
         "A component already past its expected life is treated as due within one year."])
    ws = wb.create_sheet("Planner")
    base(ws, [34, 14, 16, 12, 12, 12, 16, 16, 16, 34])
    title(ws, "Capital Reserve Planner", "Yellow cells are inputs.")
    label(ws, "A3", "Number of units"); inp(ws, "B3", 2, "0")
    label(ws, "A4", "Cost inflation per year"); inp(ws, "B4", 0.03, PCT)
    label(ws, "A5", "Current reserve balance"); inp(ws, "B5", 3000, USD)
    header(ws, 7, ["Component", "Quantity", "Replacement cost each (today)", "Useful life (years)", "Current age (years)",
                   "Years remaining", "Future cost at replacement", "Annual reserve needed", "Monthly reserve needed", "Source of estimate / notes"])
    items = [("Roof (shingle)", 1, 12000, 22, 6), ("Heat pump / HVAC system", 2, 7500, 15, 4), ("Water heater", 2, 1600, 12, 3),
             ("Refrigerator", 2, 1100, 13, 3), ("Range / oven", 2, 800, 15, 3), ("Washer and dryer", 1, 1500, 11, 2),
             ("Exterior paint or siding repair", 1, 4500, 10, 2), ("Flooring (per unit)", 2, 2500, 12, 2),
             ("Windows", 1, 9000, 30, 10), ("Plumbing: sewer line / repipe allowance", 1, 6000, 40, 15),
             ("Driveway, walks, steps, railings", 1, 4000, 25, 8),
             ("Gutters and downspouts", 1, 1800, 20, 6), ("Smoke and CO alarms (10-year sealed)", 6, 35, 10, 2)]
    r0 = 8
    for i, (n, q, c, life, age) in enumerate(items):
        r = r0 + i
        inp(ws, f"A{r}", n); inp(ws, f"B{r}", q, "0"); inp(ws, f"C{r}", c, USD); inp(ws, f"D{r}", life, "0"); inp(ws, f"E{r}", age, "0")
        calc(ws, f"F{r}", f"=IF(A{r}=\"\",\"\",MAX(D{r}-E{r},1))", "0")
        calc(ws, f"G{r}", f"=IF(A{r}=\"\",\"\",B{r}*C{r}*(1+$B$4)^F{r})", USD)
        calc(ws, f"H{r}", f"=IF(A{r}=\"\",\"\",G{r}/F{r})", USD)
        calc(ws, f"I{r}", f"=IF(A{r}=\"\",\"\",H{r}/12)", USD)
        inp(ws, f"J{r}", "Example placeholder: replace with local quote")
        ws[f"J{r}"].font = Font(name=F, size=9, color="0000FF")
    for r in range(r0 + len(items), r0 + len(items) + 5):   # blank rows
        for col in "ABCDE":
            inp(ws, f"{col}{r}", None, USD if col == "C" else None)
        calc(ws, f"F{r}", f"=IF(A{r}=\"\",\"\",MAX(D{r}-E{r},1))", "0")
        calc(ws, f"G{r}", f"=IF(A{r}=\"\",\"\",B{r}*C{r}*(1+$B$4)^F{r})", USD)
        calc(ws, f"H{r}", f"=IF(A{r}=\"\",\"\",G{r}/F{r})", USD)
        calc(ws, f"I{r}", f"=IF(A{r}=\"\",\"\",H{r}/12)", USD)
        inp(ws, f"J{r}", None)
    last = r0 + len(items) + 4
    t = last + 2
    label(ws, f"A{t}", "Total annual reserve needed", bold=True); calc(ws, f"H{t}", f"=SUM(H{r0}:H{last})", USD, bold=True)
    label(ws, f"A{t+1}", "Monthly reserve deposit needed", bold=True); calc(ws, f"I{t+1}", f"=SUM(I{r0}:I{last})", USD, bold=True, result=True)
    label(ws, f"A{t+2}", "Monthly reserve per unit"); calc(ws, f"I{t+2}", f"=IF($B$3>0,I{t+1}/$B$3,0)", USD)
    label(ws, f"A{t+3}", "Cost of items due within 3 years"); calc(ws, f"G{t+3}", f"=SUMIF(F{r0}:F{last},\"<=3\",G{r0}:G{last})", USD)
    label(ws, f"A{t+4}", "Shortfall against current reserve balance (items due within 3 years)", bold=True)
    calc(ws, f"G{t+4}", f"=MAX(G{t+3}-$B$5,0)", USD, bold=True, result=True)
    label(ws, f"A{t+6}", "If the shortfall is large, negotiate the price, plan the replacement into your purchase financing, or build the reserve faster in the first years.", note=True)
    ws.freeze_panes = "B8"
    wb.save(f"{OUT}/capex-reserve-planner.xlsx")


# ---------------------------------------------------------------- 3. LEDGER
def ledger():
    wb = Workbook()
    start_here(wb, "Rental Income and Expense Ledger",
        "Keep one record of every dollar in and out of the property, track rent by tenant, and track security deposit deadlines. Used from Week 6 onward.",
        ["On the Transactions sheet, enter each transaction on its own row with a category from the drop-down list. Delete the three example rows first.",
         "For expenses that serve the whole building (roof, insurance, property tax, mortgage interest), enter the rental share, such as 50% for a duplex where you live in one of two equal units. For expenses that belong only to a rental unit, enter 100%.",
         "Enter the tax year on the Annual Summary sheet to see totals by category. Give this page to your tax preparer.",
         "Use the Rent Roll sheet to record rent received each month and the Deposits sheet to track North Carolina deposit limits and deadlines."],
        ["Categories follow the general layout of IRS Schedule E but this is not a tax form. A preparer should decide how items are reported.",
         "Security deposits are held in trust for the tenant. They are not income when received. Keep them in a separate trust account.",
         "Capital improvements are generally depreciated over time and are listed separately from deductible expenses.",
         "The Deposits sheet applies the general caps in G.S. 42-51 and the 30 and 60 day accounting periods in G.S. 42-52. Confirm current law."])
    cats_inc = ["Rent received", "Late fees and other tenant charges", "Other income"]
    cats_exp = ["Advertising", "Auto and travel", "Cleaning and maintenance", "Insurance", "Legal and professional fees", "Management fees",
                "Mortgage interest", "Repairs", "Supplies", "Taxes (property)", "Utilities", "Pest control and lawn", "Other expense"]
    cats_oth = ["Capital improvement (depreciate)", "Security deposit received (liability)", "Security deposit refunded", "Mortgage principal", "Owner contribution or draw"]
    cs = wb.create_sheet("Categories")
    base(cs, [44, 60], landscape=False)
    title(cs, "Categories", "The drop-down list on the Transactions sheet reads from column A. Add your own at the bottom of the list if needed.")
    header(cs, 3, ["Category", "Type"])
    r = 4
    for grp, typ in [(cats_inc, "Income"), (cats_exp, "Expense (generally deductible for the rental share)"), (cats_oth, "Not income or expense: track separately")]:
        for c in grp:
            cs.cell(row=r, column=1, value=c).font = BLACK; cs.cell(row=r, column=2, value=typ).font = NOTE; r += 1
    ncat = r - 1

    ws = wb.create_sheet("Transactions")
    base(ws, [12, 12, 36, 26, 34, 14, 14, 12, 16, 14])
    title(ws, "Transactions", "One row per transaction. Enter either an income amount or an expense amount.")
    header(ws, 3, ["Date", "Unit (or 'Building')", "Category", "Paid to / received from", "Description", "Income", "Expense",
                   "Rental share of expense", "Rental portion of expense", "Receipt or check no."])
    dv = DataValidation(type="list", formula1=f"=Categories!$A$4:$A${ncat+10}", allow_blank=True)
    ws.add_data_validation(dv)
    ex = [(dt.date(2027, 1, 1), "B", "Rent received", "Example Tenant", "January rent (example row: delete)", 1350, None, None),
          (dt.date(2027, 1, 12), "B", "Repairs", "Example Plumbing Co.", "Replace kitchen faucet (example row: delete)", None, 240, 1.0),
          (dt.date(2027, 1, 20), "Building", "Insurance", "Example Insurance Co.", "Annual premium (example row: delete)", None, 1900, 0.5)]
    N = 400
    for i in range(N):
        r = 4 + i
        vals = ex[i] if i < len(ex) else (None,) * 8
        inp(ws, f"A{r}", vals[0], DATE); inp(ws, f"B{r}", vals[1]); inp(ws, f"C{r}", vals[2]); dv.add(f"C{r}")
        inp(ws, f"D{r}", vals[3]); inp(ws, f"E{r}", vals[4]); inp(ws, f"F{r}", vals[5], USD2); inp(ws, f"G{r}", vals[6], USD2)
        inp(ws, f"H{r}", vals[7], '0%'); calc(ws, f"I{r}", f"=IF(G{r}=\"\",\"\",G{r}*IF(H{r}=\"\",1,H{r}))", USD2); inp(ws, f"J{r}", None)
    ws.freeze_panes = "A4"

    sm = wb.create_sheet("Annual Summary")
    base(sm, [44, 18, 18, 50], landscape=False)
    title(sm, "Annual Summary", "Totals for the tax year entered below.")
    label(sm, "A3", "Tax year", bold=True); inp(sm, "B3", 2027, "0")
    T = "Transactions!"
    rng = lambda col: f"{T}${col}$4:${col}${3+N}"
    crit = f"{rng('A')},\">=\"&DATE($B$3,1,1),{rng('A')},\"<=\"&DATE($B$3,12,31)"
    header(sm, 5, ["INCOME", "Total", "", "Note"])
    r = 6
    for c in cats_inc:
        label(sm, f"A{r}", c); calc(sm, f"B{r}", f"=SUMIFS({rng('F')},{rng('C')},A{r},{crit})", USD2); r += 1
    label(sm, f"A{r}", "Total income", bold=True); calc(sm, f"B{r}", f"=SUM(B6:B{r-1})", USD2, bold=True, result=True); ti = r; r += 2
    header(sm, r, ["EXPENSES", "Total paid", "Rental portion", "Note"]); r += 1; e0 = r
    for c in cats_exp:
        label(sm, f"A{r}", c); calc(sm, f"B{r}", f"=SUMIFS({rng('G')},{rng('C')},A{r},{crit})", USD2)
        calc(sm, f"C{r}", f"=SUMIFS({rng('I')},{rng('C')},A{r},{crit})", USD2); r += 1
    label(sm, f"A{r}", "Total expenses", bold=True); calc(sm, f"B{r}", f"=SUM(B{e0}:B{r-1})", USD2, bold=True)
    calc(sm, f"C{r}", f"=SUM(C{e0}:C{r-1})", USD2, bold=True, result=True); te = r; r += 2
    label(sm, f"A{r}", "Net rental income before depreciation (income minus rental portion of expenses)", bold=True)
    calc(sm, f"C{r}", f"=B{ti}-C{te}", USD2, bold=True, result=True); sm.row_dimensions[r].height = 28; r += 2
    header(sm, r, ["TRACKED SEPARATELY", "Money in", "Money out", "Note"]); r += 1
    notes = {"Capital improvement (depreciate)": "Give receipts to your preparer for the depreciation schedule.",
             "Security deposit received (liability)": "Held in trust. Not income.", "Security deposit refunded": "",
             "Mortgage principal": "Not deductible. Builds equity.", "Owner contribution or draw": ""}
    for c in cats_oth:
        label(sm, f"A{r}", c); calc(sm, f"B{r}", f"=SUMIFS({rng('F')},{rng('C')},A{r},{crit})", USD2)
        calc(sm, f"C{r}", f"=SUMIFS({rng('G')},{rng('C')},A{r},{crit})", USD2); label(sm, f"D{r}", notes[c], note=True); r += 1

    rr = wb.create_sheet("Rent Roll")
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    base(rr, [22, 8, 12, 12] + [10] * 12 + [13, 13])
    for i, w in enumerate([22, 8, 12, 12] + [10] * 12 + [13, 13]):
        from openpyxl.utils import get_column_letter
        rr.column_dimensions[get_column_letter(i + 1)].width = w
    title(rr, "Rent Roll", "Enter rent actually received each month. Months occupied sets what was expected.")
    header(rr, 3, ["Tenant", "Unit", "Monthly rent", "Months occupied this year"] + months + ["Total received", "Balance owed"])
    from openpyxl.utils import get_column_letter as gl
    for i in range(6):
        r = 4 + i
        inp(rr, f"A{r}", "Example Tenant (delete)" if i == 0 else None); inp(rr, f"B{r}", "B" if i == 0 else None)
        inp(rr, f"C{r}", 1350 if i == 0 else None, USD); inp(rr, f"D{r}", 3 if i == 0 else None, "0")
        for m in range(12):
            inp(rr, f"{gl(5+m)}{r}", (1350 if m < 2 else (900 if m == 2 else None)) if i == 0 else None, USD)
        calc(rr, f"Q{r}", f"=SUM(E{r}:P{r})", USD)
        calc(rr, f"R{r}", f"=IF(C{r}=\"\",\"\",C{r}*D{r}-Q{r})", USD, result=True)
    label(rr, "A11", "Total", bold=True); calc(rr, "Q11", "=SUM(Q4:Q9)", USD, bold=True); calc(rr, "R11", "=SUM(R4:R9)", USD, bold=True)
    rr.freeze_panes = "C4"

    dp = wb.create_sheet("Deposits")
    base(dp, [22, 8, 13, 14, 13, 14, 12, 24, 14, 15, 14, 15, 15, 15])
    for i, w in enumerate([22, 8, 13, 14, 13, 14, 12, 24, 14, 15, 14, 15, 15, 15]):
        dp.column_dimensions[gl(i + 1)].width = w
    title(dp, "Security Deposit Tracker (North Carolina)", "Caps: G.S. 42-51. Bank notice within 30 days: G.S. 42-50. Accounting at 30 and 60 days: G.S. 42-52. Confirm current law.")
    header(dp, 3, ["Tenant", "Unit", "Lease start", "Lease type", "Monthly rent", "Deposit collected", "Legal maximum", "Within cap?",
                   "Bank notice due by", "Bank notice sent on", "Tenancy ended on", "Accounting (or interim) due by", "Final accounting due by", "Statement sent on"])
    dv2 = DataValidation(type="list", formula1='"Month-to-month,Fixed term over one month,Week-to-week"', allow_blank=True)
    dp.add_data_validation(dv2)
    for i in range(8):
        r = 4 + i
        inp(dp, f"A{r}", "Example Tenant (delete)" if i == 0 else None); inp(dp, f"B{r}", "B" if i == 0 else None)
        inp(dp, f"C{r}", dt.date(2027, 1, 1) if i == 0 else None, DATE)
        inp(dp, f"D{r}", "Fixed term over one month" if i == 0 else None); dv2.add(f"D{r}")
        inp(dp, f"E{r}", 1350 if i == 0 else None, USD); inp(dp, f"F{r}", 1350 if i == 0 else None, USD)
        calc(dp, f"G{r}", f"=IF(OR(D{r}=\"\",E{r}=\"\"),\"\",IF(D{r}=\"Month-to-month\",1.5*E{r},IF(D{r}=\"Week-to-week\",E{r}*12/52*2,2*E{r})))", USD)
        calc(dp, f"H{r}", f"=IF(OR(F{r}=\"\",G{r}=\"\"),\"\",IF(F{r}<=G{r},\"Yes\",\"OVER CAP: refund excess\"))")
        calc(dp, f"I{r}", f"=IF(C{r}=\"\",\"\",C{r}+30)", DATE)
        inp(dp, f"J{r}", dt.date(2027, 1, 10) if i == 0 else None, DATE)
        inp(dp, f"K{r}", None, DATE)
        calc(dp, f"L{r}", f"=IF(K{r}=\"\",\"\",K{r}+30)", DATE)
        calc(dp, f"M{r}", f"=IF(K{r}=\"\",\"\",K{r}+60)", DATE)
        inp(dp, f"N{r}", None, DATE)
    label(dp, "A13", "Week-to-week maximum is two weeks' rent; the formula converts a monthly rent figure to an approximate two-week amount.", note=True)
    dp.freeze_panes = "C4"
    wb.save(f"{OUT}/income-expense-ledger.xlsx")


# ---------------------------------------------------------------- 4. MAINTENANCE
def maintenance():
    from openpyxl.utils import get_column_letter as gl
    wb = Workbook()
    start_here(wb, "Maintenance Log and Preventive Schedule",
        "Schedule recurring upkeep, see what is overdue, and keep a dated record of every repair request and response. Used in Week 10.",
        ["On the Preventive Schedule sheet, edit the task list for your building and enter the date each task was last done. 'Next due' and 'Status' update automatically each time the file is opened.",
         "On the Work Orders sheet, log every repair request the day it arrives, including the date you acknowledged it and the date completed.",
         "Keep your contractor list current on the Contractors sheet, including license and insurance checks."],
        ["Suggested frequencies are general practice, not requirements. Follow manufacturer instructions and local code.",
         "Written repair requests and your documented response times are important evidence that you met your duties under G.S. 42-42."])
    ws = wb.create_sheet("Preventive Schedule")
    w = [40, 16, 14, 14, 14, 13, 18, 36]
    base(ws, w)
    title(ws, "Preventive Maintenance Schedule", "Status compares 'Next due' with today's date.")
    header(ws, 3, ["Task", "Area or unit", "Every (months)", "Last done", "Next due", "Status", "Who does it", "Notes"])
    tasks = [("Replace HVAC filters", "Each unit", 3), ("Service heating system", "Each unit", 12), ("Service air conditioning", "Each unit", 12),
             ("Test smoke and carbon monoxide alarms", "Each unit", 6), ("Clean gutters and downspouts", "Exterior", 6),
             ("Inspect roof, flashing, and attic for leaks", "Exterior", 12), ("Flush water heater; check relief valve", "Each unit", 12),
             ("Check under sinks, toilets, and water heater for leaks", "Each unit", 6), ("Clean dryer vent and duct", "Laundry", 12),
             ("Inspect crawl space or basement for moisture and pests", "Building", 6), ("Pest control treatment", "Building", 3),
             ("Inspect caulk and grout in kitchens and baths", "Each unit", 12), ("Check exterior paint, siding, and trim", "Exterior", 12),
             ("Inspect steps, railings, walkways, and exterior lighting", "Exterior", 6), ("Trim trees and shrubs away from building", "Exterior", 12),
             ("Check fire extinguishers", "Each unit", 12), ("Routine interior inspection (with written notice)", "Each unit", 6),
             ("Review insurance coverage and photograph property", "Building", 12)]
    d0 = dt.date(2026, 9, 1)
    for i in range(len(tasks) + 8):
        r = 4 + i
        t = tasks[i] if i < len(tasks) else (None, None, None)
        inp(ws, f"A{r}", t[0]); inp(ws, f"B{r}", t[1]); inp(ws, f"C{r}", t[2], "0")
        inp(ws, f"D{r}", d0 if t[0] else None, DATE)
        calc(ws, f"E{r}", f"=IF(OR(C{r}=\"\",D{r}=\"\"),\"\",EDATE(D{r},C{r}))", DATE)
        calc(ws, f"F{r}", f"=IF(E{r}=\"\",\"\",IF(E{r}<TODAY(),\"OVERDUE\",IF(E{r}<=TODAY()+30,\"Due soon\",\"OK\")))")
        inp(ws, f"G{r}", None); inp(ws, f"H{r}", "Example date: replace" if t[0] else None)
    last = 3 + len(tasks) + 8
    ws.conditional_formatting.add(f"F4:F{last}", CellIsRule(operator="equal", formula=['"OVERDUE"'], fill=PatternFill("solid", bgColor="F8CBAD")))
    ws.conditional_formatting.add(f"F4:F{last}", CellIsRule(operator="equal", formula=['"Due soon"'], fill=PatternFill("solid", bgColor="FFE699")))
    ws.freeze_panes = "B4"

    wo = wb.create_sheet("Work Orders")
    w = [8, 13, 8, 36, 12, 14, 13, 12, 12, 22, 12, 18, 30]
    base(wo, w)
    for i, x in enumerate(w): wo.column_dimensions[gl(i + 1)].width = x
    title(wo, "Work Order Log", "Log every request. Response times are calculated for you.")
    header(wo, 3, ["No.", "Date received", "Unit", "Problem reported", "Priority", "Acknowledged on", "Completed on", "Days to acknowledge",
                   "Days to complete", "Done by", "Cost", "Cause", "Notes"])
    dvp = DataValidation(type="list", formula1='"Emergency,Urgent,Routine,Planned"', allow_blank=True)
    dvc = DataValidation(type="list", formula1='"Normal wear,System failure,Tenant damage,Weather,Other"', allow_blank=True)
    wo.add_data_validation(dvp); wo.add_data_validation(dvc)
    for i in range(150):
        r = 4 + i; e = i == 0
        calc(wo, f"A{r}", f"=IF(B{r}=\"\",\"\",ROW()-3)", "0")
        inp(wo, f"B{r}", dt.date(2027, 2, 3) if e else None, DATE); inp(wo, f"C{r}", "B" if e else None)
        inp(wo, f"D{r}", "No hot water (example row: delete)" if e else None); inp(wo, f"E{r}", "Urgent" if e else None); dvp.add(f"E{r}")
        inp(wo, f"F{r}", dt.date(2027, 2, 3) if e else None, DATE); inp(wo, f"G{r}", dt.date(2027, 2, 4) if e else None, DATE)
        calc(wo, f"H{r}", f"=IF(OR(B{r}=\"\",F{r}=\"\"),\"\",F{r}-B{r})", "0")
        calc(wo, f"I{r}", f"=IF(OR(B{r}=\"\",G{r}=\"\"),\"\",G{r}-B{r})", "0")
        inp(wo, f"J{r}", "Example Plumbing Co." if e else None); inp(wo, f"K{r}", 310 if e else None, USD2)
        inp(wo, f"L{r}", "System failure" if e else None); dvc.add(f"L{r}"); inp(wo, f"M{r}", None)
    wo.freeze_panes = "D4"
    label(wo, "O3", "Summary", bold=True)
    wo.column_dimensions["O"].width = 30; wo.column_dimensions["P"].width = 14
    for k, (l, f, fmt) in enumerate([("Requests logged", "=COUNT(B4:B153)", "0"), ("Open (not completed)", "=COUNT(B4:B153)-COUNT(G4:G153)", "0"),
                                     ("Average days to acknowledge", "=IF(COUNT(H4:H153)=0,0,AVERAGE(H4:H153))", "0.0"),
                                     ("Average days to complete", "=IF(COUNT(I4:I153)=0,0,AVERAGE(I4:I153))", "0.0"), ("Total repair cost", "=SUM(K4:K153)", USD)]):
        label(wo, f"O{4+k}", l); calc(wo, f"P{4+k}", f, fmt, result=True)

    ct = wb.create_sheet("Contractors")
    w = [18, 28, 18, 26, 20, 18, 18, 30]
    base(ct, w)
    title(ct, "Contractor List", "Verify licenses with the relevant NC licensing board and collect insurance certificates before work begins.")
    header(ct, 3, ["Trade", "Company", "Phone", "Email", "License no.", "License checked on", "Insurance certificate expires", "Notes"])
    for i, tr in enumerate(["Plumber", "Electrician", "HVAC", "Roofer", "General contractor", "Handyperson", "Pest control", "Locksmith", "Water damage restoration", "Tree service", "", ""]):
        r = 4 + i
        inp(ct, f"A{r}", tr or None)
        for col in "BCDEH": inp(ct, f"{col}{r}", None)
        inp(ct, f"F{r}", None, DATE); inp(ct, f"G{r}", None, DATE)
    wb.save(f"{OUT}/maintenance-log-schedule.xlsx")


# ---------------------------------------------------------------- 5. SCREENING LOG
def screening():
    from openpyxl.utils import get_column_letter as gl
    wb = Workbook()
    start_here(wb, "Applicant Screening Log",
        "Record every application in the order received and apply the same written criteria to each one. Used in Week 8.",
        ["On the Criteria sheet, enter the unit's rent and the standards from your written tenant selection criteria.",
         "On the Applicants sheet, add each complete application on the next row, with the date and time it became complete. Delete the example row first.",
         "Enter Y or N for each criterion after verifying it. The log shows whether all criteria were met.",
         "Offer the unit to the first applicant, in order of completion, who meets all criteria. Record the decision and any notice sent."],
        ["Apply identical criteria to every applicant. Do not record race, religion, national origin, disability, family composition beyond the number of occupants, or other protected characteristics.",
         "For households with rental assistance, enter the tenant's share of rent so the income standard is applied to that share.",
         "If a consumer report played any part in a denial or conditional approval, send an adverse action notice (see the course forms).",
         "This file contains personal information. Password-protect it and limit access."])
    cr = wb.create_sheet("Criteria")
    base(cr, [46, 18, 60], landscape=False)
    title(cr, "Criteria for This Vacancy", "Copy from your written, dated tenant selection criteria.")
    for r, l, v, fmt, n in [(3, "Property and unit", "Example St., Unit B", None, ""), (4, "Monthly rent", 1350, USD, ""),
                            (5, "Required income multiple (times rent)", 3, '0.0"x"', "Applied to the tenant's share of rent for assisted households."),
                            (6, "Criteria effective date", dt.date(2027, 1, 1), DATE, ""), (7, "Maximum occupants", 4, "0", "Based on the local housing code.")]:
        label(cr, f"A{r}", l); inp(cr, f"B{r}", v, fmt); label(cr, f"C{r}", n, note=True)
    ws = wb.create_sheet("Applicants")
    w = [6, 18, 24, 15, 15, 14, 12, 12, 12, 12, 12, 20, 18, 13, 15, 30]
    base(ws, w)
    for i, x in enumerate(w): ws.column_dimensions[gl(i + 1)].width = x
    title(ws, "Applicants (in order of completed application)", "Y = meets the written criterion; N = does not. Leave blank until verified.")
    header(ws, 3, ["Order", "Date and time complete", "Applicant", "Gross monthly household income", "Tenant share of rent (assisted only)",
                   "Income required", "Income met?", "Rental history met? (Y/N)", "Credit met? (Y/N)", "Criminal history review passed? (Y/N)",
                   "Occupancy within limit? (Y/N)", "All criteria", "Decision", "Decision date", "Adverse action notice sent", "Notes"])
    ws.row_dimensions[3].height = 48
    dvy = DataValidation(type="list", formula1='"Y,N"', allow_blank=True)
    dvd = DataValidation(type="list", formula1='"Approved,Approved with conditions,Denied,Withdrawn,Unit already leased"', allow_blank=True)
    ws.add_data_validation(dvy); ws.add_data_validation(dvd)
    for i in range(40):
        r = 4 + i; e = i == 0
        calc(ws, f"A{r}", f"=IF(B{r}=\"\",\"\",ROW()-3)", "0")
        inp(ws, f"B{r}", dt.datetime(2027, 1, 5, 14, 30) if e else None, 'mm/dd/yyyy h:mm AM/PM')
        inp(ws, f"C{r}", "Example Applicant (delete)" if e else None); inp(ws, f"D{r}", 4300 if e else None, USD); inp(ws, f"E{r}", None, USD)
        calc(ws, f"F{r}", f"=IF(D{r}=\"\",\"\",IF(E{r}=\"\",Criteria!$B$4,E{r})*Criteria!$B$5)", USD)
        calc(ws, f"G{r}", f"=IF(D{r}=\"\",\"\",IF(D{r}>=F{r},\"Y\",\"N\"))")
        for col, v in zip("HIJK", ["Y", "Y", "Y", "Y"]):
            inp(ws, f"{col}{r}", v if e else None); dvy.add(f"{col}{r}")
        calc(ws, f"L{r}", f"=IF(D{r}=\"\",\"\",IF(COUNTBLANK(H{r}:K{r})>0,\"Verification pending\",IF(AND(G{r}=\"Y\",H{r}=\"Y\",I{r}=\"Y\",J{r}=\"Y\",K{r}=\"Y\"),\"Meets all criteria\",\"Does not meet: review\")))", result=True)
        inp(ws, f"M{r}", "Approved" if e else None); dvd.add(f"M{r}")
        inp(ws, f"N{r}", dt.date(2027, 1, 7) if e else None, DATE); inp(ws, f"O{r}", None, DATE); inp(ws, f"P{r}", None)
        for col in "GHIJK": ws[f"{col}{r}"].alignment = Alignment(horizontal="center")
    ws.freeze_panes = "D4"
    wb.save(f"{OUT}/applicant-screening-log.xlsx")


# ---------------------------------------------------------------- 6. REHAB
def rehab():
    wb = Workbook()
    start_here(wb, "Rehab Budget Estimator",
        "Build a line-item renovation budget, add contingency, and compare the total with what you can finance. Used in Week 4.",
        ["On the Budget sheet, enter each work item with a quantity and unit cost from a contractor bid or supplier quote. Add items in the blank rows.",
         "Set the contingency percentage. For older buildings, 15% to 20% is prudent.",
         "Compare 'Total project cost' with your available funds, and carry the figure into the pro forma as initial repairs."],
        ["All example costs are placeholders that show the format only. They are not estimates for any real project.",
         "Work in housing built before 1978 that disturbs paint must follow EPA lead-safe renovation rules.",
         "Most structural, electrical, plumbing, and HVAC work requires permits and licensed contractors in North Carolina. Confirm with your local inspections department."])
    ws = wb.create_sheet("Budget")
    base(ws, [24, 40, 10, 10, 14, 15, 24, 30])
    title(ws, "Rehab Budget", "Yellow cells are inputs.")
    label(ws, "A3", "Funds available for rehab"); inp(ws, "B3", 30000, USD)
    label(ws, "A4", "Contingency (%)"); inp(ws, "B4", 0.15, PCT)
    label(ws, "A5", "Number of units"); inp(ws, "B5", 2, "0")
    header(ws, 7, ["Category", "Work item", "Quantity", "Unit", "Unit cost", "Line total", "Bid or quote source", "Notes"])
    items = [("Health and safety", "Smoke and CO alarms, GFCI outlets", 1, "lot", 600), ("Health and safety", "Handrails, steps, exterior lighting", 1, "lot", 900),
             ("Roof and exterior", "Roof repair", 1, "lot", 2500), ("Roof and exterior", "Gutters, downspouts, grading", 1, "lot", 1200),
             ("Systems", "HVAC service or replacement", 1, "unit", 7500), ("Systems", "Electrical repairs", 1, "lot", 1800), ("Systems", "Plumbing repairs", 1, "lot", 1500),
             ("Interior", "Paint", 2, "unit", 1800), ("Interior", "Flooring", 900, "sq ft", 4.5), ("Kitchen and bath", "Fixtures and repairs", 2, "unit", 1200),
             ("Appliances", "Range and refrigerator", 1, "set", 1900), ("Permits and fees", "Building, trade permits, dumpster", 1, "lot", 900)]
    for i in range(len(items) + 12):
        r = 8 + i
        it = items[i] if i < len(items) else (None,) * 5
        inp(ws, f"A{r}", it[0]); inp(ws, f"B{r}", it[1]); inp(ws, f"C{r}", it[2], '#,##0.##'); inp(ws, f"D{r}", it[3]); inp(ws, f"E{r}", it[4], USD2)
        calc(ws, f"F{r}", f"=IF(OR(C{r}=\"\",E{r}=\"\"),\"\",C{r}*E{r})", USD)
        inp(ws, f"G{r}", "Example placeholder" if it[0] else None); inp(ws, f"H{r}", None)
    last = 7 + len(items) + 12; t = last + 2
    rows = [("Subtotal", f"=SUM(F8:F{last})", False), ("Contingency", f"=F{t}*$B$4", False), ("Total project cost", f"=F{t}+F{t+1}", True),
            ("Cost per unit", f"=IF($B$5>0,F{t+2}/$B$5,0)", False), ("Funds available less total cost (negative = shortfall)", f"=$B$3-F{t+2}", True)]
    for k, (l, f, res) in enumerate(rows):
        label(ws, f"B{t+k}", l, bold=res); calc(ws, f"F{t+k}", f, USD, bold=res, result=res)
    ws.freeze_panes = "A8"
    wb.save(f"{OUT}/rehab-budget-estimator.xlsx")


for fn in (pro_forma, capex, ledger, maintenance, screening, rehab):
    fn()
print("built")
