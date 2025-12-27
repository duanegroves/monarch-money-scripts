<a id="readme-top"></a>



<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/duanegroves/monarch-money-scripts">
    <img src="logo.png" alt="Logo" width="80" height="80" style="object-fit: cover; object-position: center; border-radius: 12px;">
  </a>

  <h3 align="center">Monarch Money Scripts</h3>

  <p align="center">
    A collection of scripts to integrate financial accounts that are currently unsupported by Monarch Money
    <br />
    <a href="https://github.com/duanegroves/monarch-money-scripts"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="https://github.com/duanegroves/monarch-money-scripts">View Demo</a>
    &middot;
    <a href="https://github.com/duanegroves/monarch-money-scripts/issues/new?labels=bug&template=bug-report---.md">Report Bug</a>
    &middot;
    <a href="https://github.com/duanegroves/monarch-money-scripts/issues/new?labels=enhancement&template=feature-request---.md">Request Feature</a>
  </p>
</div>



<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
        <li><a href="#project-structure">Project Structure</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#supported-institutions">Supported Institutions</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
  </ol>
</details>



<!-- ABOUT THE PROJECT -->
## About The Project

This project started as a way for me to bridge the gap between several of my financial accounts and Monarch Money, a money management platform I personally use. While Monarch integrates with many institutions via providers like Plaid, MX, and Finicity, not all accounts are supported.

To work around this, these scripts generate Monarch-compatible CSV files containing balance history and transaction data, allowing the information to be manually imported. While the original motivation was personal, the scripts may also be useful for others looking to extract or normalize financial data for different tools or workflows.

Ideally, these accounts will eventually gain official integrations. Until then, writing a few lightweight scripts was a worthwhile tradeoff compared to losing a holistic view of my finances.

⚠️ **Important note:** These scripts rely on scraping or undocumented endpoints exposed by account providers. As a result, they are fragile by nature and may break without notice.

One concrete example is Voya: previously, their website included a balance history graph that pulled daily balances dating back to account creation. After a UI update, this was replaced with lower-fidelity, month-by-month data. To preserve daily balance resolution, I switched to leveraging a separate endpoint that calculates balance differences between two arbitrary dates.

Expect similar adjustments over time as providers change their sites or APIs.


<p align="right">(<a href="#readme-top">back to top</a>)</p>



### Built With

![uv](https://img.shields.io/badge/uv-%23DE5FE9.svg?style=for-the-badge&logo=uv&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



### Project Structure

This project is organized as a uv workspace with multiple packages:

```
monarch-money-scripts/
├── packages/              # Code packages
│   ├── monarch-aptia465-invest-balance/  # Aptia465 invest balance processor
│   ├── monarch-aptia465-invest-transaction/  # Aptia465 invest transaction processor
│   ├── monarch-common/    # Shared utilities for CSV generation
│   ├── monarch-voya-balance/  # Voya 401k balance scraper
│   └── monarch-voya-transaction/ # Voya transaction processor
├── pyproject.toml         # Workspace configuration
└── README.md
```

Each institution has its own package with dedicated documentation, while common CSV formatting and data processing utilities are shared across all scrapers.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- GETTING STARTED -->
## Getting Started

The project uses [uv](https://docs.astral.sh/uv/) for Python version management and dependency installation.

### Prerequisites

* uv - Install from [https://docs.astral.sh/uv/](https://docs.astral.sh/uv/)

### Installation

1. Clone the repo
   ```sh
   git clone https://github.com/duanegroves/monarch-money-scripts.git
   cd monarch-money-scripts
   ```

2. Install all dependencies
   ```sh
   uv sync
   ```
   This will:
   - Install the Python version specified in `pyproject.toml`
   - Create an isolated virtual environment (`.venv/`)
   - Install all workspace packages and their dependencies

3. Verify installation
   ```sh
   uv tree
   ```
   You should see `monarch-common`, `monarch-voya-balance`, `monarch-aptia465-invest-balance`, `monarch-voya-transaction`, and their dependencies listed.

<!-- SUPPORTED INSTITUTIONS -->
## Supported Institutions

| Institution | Type | Status | Features | Setup Instructions |
|------------|------|--------|----------|-------------------|
| **Aptia465 Invest Balance** | Benefits | ✅ Available | Balance history from JSON data | [Setup Guide](packages/monarch-aptia465-invest-balance/README.md#setup) |
| **Aptia465 Invest Transaction** | Benefits | ✅ Available | Transaction history from CSV data | [Setup Guide](packages/monarch-aptia465-invest-transaction/README.md#setup) |
| **Voya Balance** | 401k | ✅ Available | Daily balance history (2 years) | [Setup Guide](packages/monarch-voya-balance/README.md#setup) |
| **Voya Transactions** | 401k | ✅ Available | Transaction processing from JSON | [Setup Guide](packages/monarch-voya-transaction/README.md#setup) |

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- DEVELOPMENT -->
## Development

### Running Tests

```sh
uv run pytest
```

#### Linting and Formatting

```sh
# Check for issues
uv run ruff check .

# Auto-fix issues
uv run ruff check --fix .

# Format code
uv run ruff format .
```

#### Type Checking

```sh
uv run mypy packages/
```

### Adding a New Institution

1. Create a new package under `packages/monarch-{institution}/`
2. Follow the structure from `monarch-voya-balance`:
   ```
   packages/monarch-{institution}/
   ├── pyproject.toml
   └── src/
       └── monarch_{institution}/
           ├── __init__.py
           ├── __main__.py
   ```
3. Use `monarch-common` for CSV utilities
4. Add the package to workspace members in root `pyproject.toml`
5. Run `uv sync` to install

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- ROADMAP -->
## Roadmap

- [x] Voya 401k balance history scraper
- [x] Aptia365 balance history processor
- [x] Voya transaction processing
- [ ] Automated cookie refresh
- [ ] GitHub Actions for testing

See the [open issues](https://github.com/duanegroves/monarch-money-scripts/issues) for a full list of proposed features (and known issues).

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTRIBUTING -->
## Contributing

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".
Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow existing code structure and style
- Use `monarch-common` for shared CSV utilities
- Add type hints to all functions
- Write tests for new functionality
- Update documentation for new features
- Test your changes with `uv run pytest`

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- LICENSE -->
## License

Distributed under the Unlicense License. See `LICENSE.txt` for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTACT -->
## Contact

Project Link: [https://github.com/duanegroves/monarch-money-scripts](https://github.com/duanegroves/monarch-money-scripts)

For questions or issues, please [open an issue](https://github.com/duanegroves/monarch-money-scripts/issues) on GitHub.

<p align="right">(<a href="#readme-top">back to top</a>)</p>