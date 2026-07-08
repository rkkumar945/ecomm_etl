
> # E-Commerce ETL Pipeline
> ## Project Objective
> Automated E-Commerce ETL (Extract, Transform, Load) pipeline jismein data generation se lekar SQL Server database mein loading aur transformation process ko automate kiya gaya hai.
> ## Tech Stack
>  * **Language**: Python
>  * **Libraries**: Pandas, SQLAlchemy, PyODBC
>  * **Database**: Microsoft SQL Server (16.0.1000)
> ## Workflow
>  1. **Extract**: data_gen.py dwara mock E-commerce data generate kiya gaya.
>  2. **Transform**: transform_data.py dwara data cleaning aur structure adjustment kiya gaya.
>  3. **Load**: load_data.py dwara data ko SQL Server database ECommerceDB mein load kiya gaya.
> ## Project Highlights
>  * Automated database connection handling.
>  * Error handling for Primary Key constraints using if_exists="replace".
 