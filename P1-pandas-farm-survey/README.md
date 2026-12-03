# Part 1: Understanding Maji Ndogo's agriculture with Pandas

The aim was to work out which crops grow best under which conditions, so automated farming could be planned for each field.

## What I did

- Joined the four database tables (geography, weather, soil and crop, farm management) into one DataFrame with SQLAlchemy.
- Found and fixed three problems in the data: the `Crop_type` and `Annual_yield` column names were swapped, some crop names were misspelled (`wheatn`, `teaa`, `cassaval`), and some elevations were negative.
- Wrote functions to find the crop distribution, average soil fertility, how climate and geography differ by crop, the best fields by conditions, and the conditions where a crop does well.

## Files

- `farm_survey_analysis.ipynb`: the notebook
- `Maji_Ndogo_farm_survey_small.db`: the survey database
