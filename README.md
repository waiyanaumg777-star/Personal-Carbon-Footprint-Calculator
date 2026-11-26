# Personal Carbon Footprint Calculator

**Member 1 application handoff | SDG 13 Climate Action**

Run with Python 3.10 or newer. The application and tests use only the standard library.

    python carbon_footprint.py
    python -m unittest -v

Tested on Windows with Python 3.14.2. Use testing_results.txt for the executed test log. Each image in screenshots/ shows a stage of the live console session. working_demo.gif walks through those stages.

## Live demonstration

| Step | What to do | What to show |
| --- | --- | --- |
| 1 | Open the application and choose 2 | The program explains that no estimate is available yet. |
| 2 | Enter 9, choose 1, then choose grid 1 | Invalid menu choices are rejected and the grid selector opens. |
| 3 | At electricity, enter -10 and then 300. Enter 3 residents, 40 litres petrol and 10 litres diesel. | The invalid value is rejected. The estimate shows 194.80 kg CO2e and recommends reducing road-fuel use. |
| 4 | Choose 2, then 3 | The latest estimate can be reopened. The factors screen explains the assumptions and sources. |
| 5 | Choose 4 | The application exits cleanly. |

For the group presentation, run the script in a VS Code terminal. Explain one calculation aloud. The electricity bill shows 300 kWh, equal allocation gives 100 kWh per resident, and the Peninsular grid factor yields 74.00 kg CO2e. Then show how input validation returns control to the same prompt. If your group records its presentation, include every member with their face clearly visible.

## Inputs and calculation

Use the same month for all entries. Enter the whole household's electricity use and number of residents, then enter your share of road fuel. The program divides electricity equally and multiplies each activity by its factor before adding the three estimates. It compares electricity with petrol and diesel combined when choosing a recommendation. Totals use the unrounded values, so rounded rows can differ from the rounded total by 0.01.

## Computational thinking

| Concept | Evidence in the application |
| --- | --- |
| Decomposition | Menu, activity input, validation, calculation and reporting have separate functions. |
| Pattern recognition | Electricity and fuel use the same activity-times-factor calculation. Electricity and both fuel prompts share one validation function. |
| Abstraction | MonthlyActivity stores only inputs used in the model. Footprint stores the three estimates and derives the total. |
| Algorithmic thinking | Select an option, validate activity, allocate electricity, multiply by factors, sum, compare categories and display the result. |

The two data classes are MonthlyActivity and Footprint. The calculate_footprint function accepts MonthlyActivity and returns Footprint. The console menu keeps one result during the running session.

## Scope and references

This educational estimate covers household grid electricity and tailpipe CO2 from road petrol and diesel. CO2 from fuel contributes the same mass in CO2-equivalent terms. It omits other tailpipe greenhouse gases, upstream fuel emissions, food, flights and purchases. Regional grid factors are 2024 provisional averages and the fuel factors use US EPA conventions. The project supports climate awareness by showing which of the tracked activities contributes most, in line with the awareness focus of SDG target 13.3.

- [United Nations Sustainable Development Goal 13](https://www.un.org/sustainabledevelopment/climate-change-/)
- [Malaysia Energy Commission grid emission factors, 2022–2024 provisional](https://myenergystats.st.gov.my/documents/d/guest/grid-emission-factor-gef-in-malaysia-2022-2024-provisional-)
- [US EPA Greenhouse Gas Rating and fuel factors](https://www.epa.gov/greenvehicles/greenhouse-gas-rating)
