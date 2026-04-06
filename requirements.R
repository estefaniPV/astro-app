# ── AstroDashboard — R requirements ────────────────────────
# Run in the R console:
#   source("requirements.R")

packages <- c(
  "shiny",           # web framework
  "shinydashboard",  # dashboard layout
  "httr",            # HTTP calls to the API
  "jsonlite",        # JSON parsing
  "ggplot2",         # altitude chart
  "dplyr",           # data manipulation
  "leaflet",         # interactive map
  "lubridate"        # date and time handling
)

install_if_missing <- function(pkg) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    message(paste("Installing:", pkg))
    install.packages(pkg)
  } else {
    message(paste("Already installed:", pkg))
  }
}

invisible(lapply(packages, install_if_missing))
message("All packages are ready.")
