import random

Elements = ['Hydrogen', 'Helium', 'Lithium', 'Beryllium', 'Boron', 'Carbon', 'Nitrogen', 'Oxygen', 'Fluorine', 'Neon', 'Sodium', 'Magnesium', 'Aluminum', 'Silicon', 'Phosphorous', 'Sulfur', 'Chlorine', 'Argon', 'Potassium', 'Calcium', 'Scndium', 'Titatnium', 'Vanadium', 'Chromium', 'Manganese', 'Iron', 'Cobalt', 'Nickel', 'Copper', 'Zinc', 'Gallium', 'Germanium', 'Arsenic', 'Selenium', 'Bromine', 'Krypton', 'Rubidium', 'Strontium', 'Yttrium', 'Zirconium', 'Niobium', 'Molybdenum', 'Technetium', 'Ruthenium', 'Rhodium', 'Palladium', 'Sliver', 'Cadmium', 'Indium', 'Tin', 'Antimony', 'Tellurium', 'Iodine', 'Xenon', 'Cesium', 'Barium', 'Lanthanum', 'Cerium', 'Praseodymium', 'Neodymium', 'Promethium', 'Samarium', 'Europium', 'Gadolinium', 'Terbium', 'Dysprosium', 'Holmium', 'Erbium', 'Thulium', 'Ytterbium', 'Lutetium', 'Hafnium', 'Tantalum', 'Tungsten', 'Rhenium', 'Osmium', 'Iridium', 'Platinum', 'Gold', 'Mercury', 'Thallium', 'Lead', 'Bismuth', 'Polonium', 'Astatine', 'Radon', 'Francium', 'Radium', 'Actinium', 'Thorium', 'Proctactinium', 'Uranium', 'Neptunium', 'Plutonium', 'Americium', 'Curium', 'Berkelium', 'Californium', 'Einssteinium', 'Fermium', 'Mendelevium', 'Nobelium', 'Lawrencium', 'Rutherfordium', 'Dubnium', 'Seaborgium', 'Bohrium', 'Hassium', 'Meitnerium', 'Darmstadtium', 'Roentgenium', 'Copernicium', 'Nihonium', 'Flerovium', 'Moscovium', 'Livermorium', 'Tennessine', 'Oganesson']

AtomicMass = [1.01, 4.00, 6.94, 9.01, 10.81, 12.01, 14.01, 16.00, 19.00, 20.18, 22.99, 24.31, 26.98, 28.09, 30.97, 32.07, 35.45, 39.95, 39.10, 40.08, 44.96, 47.87, 50.94, 52.00, 54.94, 55.84, 58.93, 58.69, 63.55, 65.38, 69.72, 72.63, 74.92, 78.96, 79.90, 83.80, 85.47, 87.62, 88.91, 91.22, 92.91, 95.95, 98.00, 101.07, 102.91, 106.42, 107.87, 112.41, 114.82, 118.71, 121.76, 127.60, 126.90, 131.29, 132.91, 137.33, 138.91, 140.12, 140.91, 144.24, 145.00, 150.36, 151.96, 157.25, 158.93, 162.50, 164.93, 167.26, 168.93, 173.00, 175.00, 178.00, 180.00, 183.00, 186.00, 190.00, 192.00, 195.00, 197.00, 201.00, 204.00, 207.00, 208.00, 209.00, 210.00, 222.00, 223.00, 226.00, 227.00, 232.00, 231.00, 238.00, 237.00, 244.00, 243.00, 247.00, 247.00, 251.00, 252.00, 257.00, 258.00, 259.00, 262.00, 267.00, 270.00, 271.00, 270.00]

UserMasses = []

UserElements = []

def PrintPeriodicTable():
    print("""
______________________________________________________________________________________________________________________________________
|\033[34m\033[4mAlkali Metals:\033[0m               |  \033[34m\033[4mAlkaline Earth Metals:\033[0m       |   \033[34m\033[4mTransition Metals:\033[0m                                                 |
|- Lithium: Li [3]            |  - Berylium: Be [4]           |       - Scandium: Sc [21]     - Palladium: Pd [46]                   |
|- Sodium: Na [11]            |  - Magnesium: Mg [12]         |       - Titanium: Ti [22]     - Silver: Ag [47]                      |
|- Potassium: K [19]          |  - Calcium: Ca [20]           |       - Vanadium: V [23]      - Cadmium: Cd [48]                     |
|- Rubidium: Rb [37]          |  - Strontium: Sr [38]         |       - Chromium: Cr [24]     - Hafnium: Hf [72]                     |
|- Cesium: Cs [55]            |  - Barium: Ba [56]            |       - Manganese: Mn [25]    - Tantalum: Ta [73]                    |
|- Francium: Fr [87]          |  - Radiumn: Ra [88]           |       - Iron: Fe [26]         - Tungsten: W [74]                     |
|_____________________________|_______________________________|       - Cobalt: Co [27]       - Rhenium: Re [75]                     |
|                             |                               |       - Nickel: Ni [28]       - Osmium: Os [76]                      |
|\033[34m\033[4mPost-Transition Metals:\033[0m      |   \033[34m\033[4mMetalloids:\033[0m                 |       - Copper: Cu [29]       - Iridium: Ir [77]                     |
|- Aluminum: Al [13]          |  - Boron: B [5]               |       - Zinc: Zn [30]         - Platinum: Pt [78]                    |
|- Gallium: Ga [31]           |  - Silicon: Si [14]           |       - Yttrium: Y [39]       - Gold: Au [79]                        |
|- Indium: In [49]            |  - Germanium: Ge [32]         |       - Zirconium: Zr [40]    - Mercury: Hg [80]                     |  
|- Tin: Sn [50]               |  - Arsenic: As [33]           |       - Niobium: Nb [41]      - Rutherfordium: Rf [104]              |
|- Thallium: Tl [81]          |  - Antimony: Sb [51]          |       - Molybdenum: Mo [42]   - Dubnium: Db [105]                    |
|- Lead: Pb [82]              |  - Tellurium: Te [52]         |       - Technetium: Tc [43]   - Seaborgium: Sg [106]                 |
|- Bismuth: Bi [83]           |_______________________________|       - Ruthenium: Ru [44]    - Bohrium: Bh [107]                    |
|- Polonium: Po [84]          |                               |       - Rhodium: Rh [45]      - Hassium: Hs [108]                    |
|- Astatine: At [85]          |   \033[34m\033[4mNoble Gases:\033[0m                |______________________________________________________________________|
|_____________________________|       - Helium: He [2]        |                                  |                                   |
|                             |       - Neon: Ne [10]         |   \033[34m\033[4mLanthanides:\033[0m                   |   \033[34m\033[4mActinides:\033[0m                      |
|\033[34m\033[4mReactive Non-Metals:\033[0m         |       - Argon: Ar [18]        |       - Lanthanum: La [57]       |       - Actinium: Ac [89]         |
|- Hydrogen: H [1]            |       - Krypton: Kr [36]      |       - Cerium: Ce [58]          |       - Thorium: Th [90]          |
|- Carbon: C [6]              |       - Xenon: Xe [54]        |       - Praseodymium: Pr [59]    |       - Protactinium: Pa [91]     |
|- Nitrogen: N [7]            |       - Radon: Rn [86]        |       - Neodymium: Nd [60]       |       - Uranium: U [92]           |   
|- Oxygen: O [8]              |_______________________________|       - Promethium: Pm [61]      |       - Neptunium: Np [93]        |
|- Fluorine: F [9]            |                               |       - Samarium: Sm [62]        |       - Plutonium: Pu [94]        |   
|- Phosphourous: P [15]       |   \033[34m\033[4mUnknown Properties:\033[0m         |       - Europium: Eu [63]        |       - Americium: Am [95]        |
|- Sulfur: S [16]             |       - Meitnerium: Mt [109]  |       - Gadolinium: Gd [64]      |       - Curium: Cm [96]           |
|- Chlorine: Cl [17]          |       - Darmstadtium: Ds [110]|       - Terbium: Tb [65]         |       - Berkelium: Bk [97]        |
|- Selenium: Se [34]          |       - Roentgenium: Rg [111] |       - Dysprosium: Dy [66]      |       - Californium: Cf [98]      |
|- Bromine: Br [35]           |       - Copernicium: Cn [112] |       - Holmium: Ho [67]         |       - Einsteinium: Es [99]      |
|- Iodine: I [53]             |       - Nihonium: Nh [113]    |       - Erbium: Er [68]          |       - Fermium: Fm [100]         |
|                             |       - Flerovium: Fl [114]   |       - Thulium: Tm [69]         |       - Mendelevium: Md [101]     |
|                             |       - Moscovium: Mc [115]   |       - Ytterbium: Yb [70]       |       - Nobelium: No [102]        |
|                             |       - Livermorium: Lv [116] |       - Lutenium: Lu [71]        |       - Lawrencium: Lr [103]      |
|                             |       - Tennessine: Ts [117]  |                                  |                                   |
|                             |       - Oganesson: Og [118]   |                                  |                                   |
|_____________________________|_______________________________|__________________________________|___________________________________|

""")

def MolesCalculation(GramsOfSubstance, UserMassTotal):
    return round((GramsOfSubstance / UserMassTotal), 6)

def MassCalculation(MolesOfSubstance, UserMassTotal):
    return round((MolesOfSubstance * UserMassTotal), 6)

print("Hello user! This is program is designed to help you understand Chemistry concepts!")

UserChoice = input("Would you like to begin ('y' or 'n')?: ").lower()

Started = True

Valid = True

def OptionOne():
    GramsOfSubstance = float(input("\033[4mHow many grams of your initial substance do you have (number)?:\033[0m "))
    while Valid:
        if GramsOfSubstance > 0:
            break
        else:
            GramsOfSubstance = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
    Iterations = int(input("\033[4mHow many elements would you like to add (Pay attention to subscripts as well, input a number, scroll up for more elements)?:\033[0m "))
    for i in range(Iterations):
        while Valid:
            PrintPeriodicTable()
            ElementsToAdd = int(input(("\nWhich element would you like to add (Enter atomic number of element, as seen on Periodic Table above, one at a time...): "))) - 1
            if 0 <= ElementsToAdd < len(AtomicMass):
                break
            else:
                print("Incorrect. Enter values 1 - 118")
        UserMasses.append(AtomicMass[ElementsToAdd])
        UserElements.append(Elements[ElementsToAdd])
        UserMassTotal = float(sum(UserMasses))
    print(f"\n\nYou have \033[31m{GramsOfSubstance}\033[0m grams of \033[31m{UserElements}\033[0m. This, converted to moles, is:\n\033[4m\033[31m{MolesCalculation(GramsOfSubstance, UserMassTotal)}\033[0m\033[0m moles")
    UserChoice = input("Would you like to go again ('y' or 'n')?: ").lower()
    while Valid:
        if UserChoice == "y":
            UserMasses.clear()
            UserElements.clear()
            break
        elif UserChoice == "n":
            print("Okay. Thanks!")
            exit()
        else:
            UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()

def OptionTwo():
    MolesOfSubstance = float(input("\033[4mHow many moles of your initial substance do you have?: \033[0m "))
    while Valid:
        if MolesOfSubstance > 0:
            break
        else:
            MolesOfSubstance = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
    print("\033[4mNow, let's calculate the molar mass of your substance...\033[0m")
    Iterations = int(input("\033[4mHow many elements would you like to add?:\033[0m "))
    for i in range(Iterations):
        while Valid:
            PrintPeriodicTable()
            ElementsToAdd = int(input(("\nWhich element would you like to add (Enter atomic number of element, as seen on Periodic Table above...): "))) - 1
            if 0 <= ElementsToAdd < len(AtomicMass):
                break
            else:
                print("Incorrect. Enter values 1 - 118")
        UserMasses.append(AtomicMass[ElementsToAdd])
        UserElements.append(Elements[ElementsToAdd])
        UserMassTotal = float(sum(UserMasses))
    print(f"\n\nYou have \033[31m{MolesOfSubstance}\033[0m moles of \033[31m{UserElements}\033[0m at a Molar Mass of \033[31m{UserMassTotal}\033[0m. This, converted to grams, is:\n\033[4m\033[31m{MassCalculation(MolesOfSubstance, UserMassTotal)}\033[0m\033[0m grams")
    UserChoice = input("Would you like to go again ('y' or 'n')?: ").lower()
    while Valid:
        if UserChoice == "y":
            UserMasses.clear()
            UserElements.clear()
            break
        elif UserChoice == "n":
            print("Okay. Thanks!")
            exit()
        else:
            UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()

def OptionThree():
    def MoleCalculation(MoleReactant, CoefProduct, CoefReactant):
        return MoleReactant * (CoefProduct / CoefReactant)
    while Valid:
        MoleReactant = float(input("\033[4mHow many moles of reactant do you have?: \033[0m "))
        while Valid:
            if MoleReactant > 0:
                break
            else:
                MoleReactant = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        CoefReactant = float(input("\033[4mWhat is the coefficient of the reactant?: \033[0m "))
        while Valid:
            if CoefReactant > 0:
                break
            else:
                CoefReactant = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        CoefProduct = float(input("\033[4mWhat is the coefficient of the product?: \033[0m "))
        while Valid:
            if CoefProduct > 0:
                break
            else:
                CoefProduct = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        MoleProduct = MoleCalculation(MoleReactant, CoefProduct, CoefReactant)
        print(f"\n\nYou have \033[31m{MoleReactant}\033[0m moles of reactant with coefficient \033[31m{CoefReactant}\033[0m.")
        print(f"The product has coefficient \033[31m{CoefProduct}\033[0m.")
        print(f"This produces:\n\033[4m\033[31m{MoleProduct}\033[0m\033[0m moles of product")
        UserChoice = input("Would you like to go again ('y' or 'n')?: ").lower()
        while Valid:
            if UserChoice == "y":
                UserMasses.clear()
                UserElements.clear()
                break
            elif UserChoice == "n":
                print("Okay. Thanks!")
                exit()
            else:
                UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()

def OptionFour():
    def YieldCalculation(YieldActual, YieldTheory):
        return (YieldActual / YieldTheory) * 100
    while Valid:
        print("\n\033[4mPercent Yield Calculator\033[0m")
        YieldTheory = float(input("\033[4mWhat is the theoretical yield (grams)?: \033[0m "))
        while Valid:
            if YieldTheory > 0:
                break
            else:
                YieldTheory = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        YieldActual = float(input("\033[4mWhat is the actual yield (grams)?: \033[0m "))
        while Valid:
            if YieldActual > 0:
                break
            else:
                YieldActual = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        PercentYield = YieldCalculation(YieldActual, YieldTheory)
        print(f"\n\nTheoretical Yield: \033[31m{YieldTheory}\033[0m")
        print(f"Actual Yield: \033[31m{YieldActual}\033[0m")
        print(f"Percent Yield: \033[4m\033[31m{PercentYield:.2f}%\033[0m\033[0m")
        if PercentYield > 100:
            print("\n\033[33m!!! Significance: Experimentation Error - Percent yield above 100% indicates experimental error !!!\033[0m")
        elif PercentYield < 100:
            print("\n\033[33m!!! Significance: Sample Lost - Percent yield below 100% indicates some sample was lost during the process !!!\033[0m")
        else:
            print("\n\033[32mPerfect yield achieved!\033[0m")
        UserChoice = input("Would you like to go again ('y' or 'n')?: ").lower()
        while Valid:
            if UserChoice == "y":
                UserMasses.clear()
                UserElements.clear()
                break
            elif UserChoice == "n":
                print("Okay. Thanks!")
                exit()
            else:
                UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()

def OptionFive():
    Physical = [
        {
            "Name": "Melting Ice",
            "Description": "Ice melts into water",
            "Equation": "H₂O(s) → H₂O(l)"
        },
        {
            "Name": "Boiling Water",
            "Description": "Water turns into steam",
            "Equation": "H₂O(l) → H₂O(g)"
        },
        {
            "Name": "Dissolving Salt",
            "Description": "Salt dissolves in water",
            "Equation": "NaCl(s) → Na⁺(aq) + Cl⁻(aq)"
        },
        {
            "Name": "Freezing Water",
            "Description": "Water freezes into ice",
            "Equation": "H₂O(l) → H₂O(s)"
        },
        {
            "Name": "Condensation",
            "Description": "Water vapor condenses into liquid water",
            "Equation": "H₂O(g) → H₂O(l)"
        }
    ]
    Chemical = [
        {
            "Name": "Combustion of Methane",
            "Description": "Methane burns in oxygen to produce carbon dioxide and water",
            "Equation": "CH₄ + 2O₂ → CO₂ + 2H₂O"
        },
        {
            "Name": "Rusting of Iron",
            "Description": "Iron reacts with oxygen to form iron oxide (rust)",
            "Equation": "4Fe + 3O₂ → 2Fe₂O₃"
        },
        {
            "Name": "Photosynthesis",
            "Description": "Plants convert carbon dioxide and water into glucose and oxygen",
            "Equation": "6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂"
        },
        {
            "Name": "Neutralization",
            "Description": "Acid reacts with base to form salt and water",
            "Equation": "HCl + NaOH → NaCl + H₂O"
        },
        {
            "Name": "Decomposition of Hydrogen Peroxide",
            "Description": "Hydrogen peroxide breaks down into water and oxygen",
            "Equation": "2H₂O₂ → 2H₂O + O₂"
        }
    ] 
    while Valid:
        print("\n\033[4mPhysical and Chemical Change Example Finder\033[0m")
        print("Would you like to see an example of a Physical or Chemical change?")
        ChangeType = input("Enter 'Physical' or 'Chemical': ").lower()
        while Valid:
            if ChangeType in ['physical', 'chemical']:
                break
            else:
                ChangeType = input("\033[31mInvalid input. Enter 'Physical' or 'Chemical':\033[0m ").lower()
        if ChangeType == 'physical':
            Example = random.choice(Physical)
            print(f"\n\033[32m--- Physical Change Example ---\033[0m")
        else:
            Example = random.choice(Chemical)
            print(f"\n\033[32m--- Chemical Change Example ---\033[0m")
        print(f"\033[4mName:\033[0m \033[31m{Example['Name']}\033[0m")
        print(f"\033[4mDescription:\033[0m {Example['Description']}")
        print(f"\033[4mEquation:\033[0m \033[31m{Example['Equation']}\033[0m")
        UserChoice = input("Would you like to go again ('y' or 'n')?: ").lower()
        while Valid:
            if UserChoice == "y":
                UserMasses.clear()
                UserElements.clear()
                break
            elif UserChoice == "n":
                print("Okay. Thanks!")
                exit()
            else:
                UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()

def OptionSix():
    def ProductCalculation(ReactantMoles, ProductCoef, ReactantCoef):
        return ReactantMoles * (ProductCoef / ReactantCoef)
    while Valid:
        print("\n\033[4mLimiting Reactant Finder\033[0m")
        print("\n\033[32mReactant 1\033[0m")
        React1Name = input("\033[4mWhat is the name of Reactant 1?: \033[0m ")
        React1Moles = float(input(f"\033[4mHow many moles of {React1Name} do you have?: \033[0m "))
        while Valid:
            if React1Moles > 0:
                break
            else:
                React1Moles = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        React1Coef = float(input(f"\033[4mWhat is the coefficient of {React1Name} in the equation?: \033[0m "))
        while Valid:
            if React1Coef > 0:
                break
            else:
                React1Coef = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        print("\n\033[32mReactant 2\033[0m")
        React2Name = input("\033[4mWhat is the name of Reactant 2?: \033[0m ")
        React2Moles = float(input(f"\033[4mHow many moles of {React2Name} do you have?: \033[0m "))
        while Valid:
            if React2Moles > 0:
                break
            else:
                React2Moles = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        React2Coef = float(input(f"\033[4mWhat is the coefficient of {React2Name} in the equation?: \033[0m "))
        while Valid:
            if React2Coef > 0:
                break
            else:
                React2Coef = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        print("\n\033[32mProduct\033[0m")
        ProductCoef = float(input("\033[4mWhat is the coefficient of the product in the equation?: \033[0m "))
        while Valid:
            if ProductCoef > 0:
                break
            else:
                ProductCoef = float(input("\033[4mInvalid. Number must be greater than 0: \033[0m "))
        Product1 = ProductCalculation(React1Moles, ProductCoef, React1Coef)
        Product2 = ProductCalculation(React2Moles, ProductCoef, React2Coef)
        print("\n\n\033[4mProof\033[0m")
        print(f"\nFrom \033[31m{React1Name}\033[0m:")
        print(f" {React1Moles} moles × ({ProductCoef}/{React1Coef}) = \033[31m{Product1:.4f}\033[0m moles of product")
        print(f"\nFrom \033[31m{React2Name}\033[0m:")
        print(f" {React2Moles} moles × ({ProductCoef}/{React2Coef}) = \033[31m{Product2:.4f}\033[0m moles of product")
        print("\n\033[4mLimiting Reactant:\033[0m")
        if Product1 < Product2:
            print(f"\n\033[33m{React1Name} is the LIMITING REACTANT\033[0m")
            print(f"It produces less product (\033[31m{Product1:.4f}\033[0m moles) compared to {React2Name} (\033[31m{Product2:.4f}\033[0m moles)")
        elif Product2 < Product1:
            print(f"\n\033[33m {React2Name} is the LIMITING REACTANT\033[0m")
            print(f"It produces less product (\033[31m{Product2:.4f}\033[0m moles) compared to {React1Name} (\033[31m{Product1:.4f}\033[0m moles)")
        else:
            print(f"\n\033[32mBoth reactants produce the same amount of product!\033[0m")
            print(f"No limiting reactant - both produce \033[31m{Product1:.4f}\033[0m moles of product")
        UserChoice = input("Would you like to go again ('y' or 'n')?: ").lower()
        while Valid:
            if UserChoice == "y":
                UserMasses.clear()
                UserElements.clear()
                break
            elif UserChoice == "n":
                print("Okay. Thanks!")
                exit()
            else:
                UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()


def ConversionAndOutput(UserChoice, Started):
    while Started:
        if UserChoice == "y":
            TypeOfConversion = int(input("""Which topic would you like to explore?:\n[1] Mass --> Moles\n[2] Moles --> Mass\n[3] Mole Ratio\n[4] Percent Yield\n[5] Physical v. Chemical Changes\n[6] Limiting Reactant\nChoice: """))
            if TypeOfConversion == 1:
                OptionOne()
            elif TypeOfConversion == 2:
                OptionTwo()
            elif TypeOfConversion == 3:
                OptionThree()
            elif TypeOfConversion == 4:
                OptionFour()
            elif TypeOfConversion == 5:
                OptionFive()
            elif TypeOfConversion == 6:
                OptionSix()
            else:
                print("\nInvalid Response. Enter a Valid Option.")
        elif UserChoice == "n":
            print("Ok. Come back later when you need assistance!")
            break
        else:
            UserChoice = input("Invalid Input. Please enter 'y' or 'n':  ").lower()

ConversionAndOutput(UserChoice, Started)