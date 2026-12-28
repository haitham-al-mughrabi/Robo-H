# Test Data Generator Libraries Reference

Reference for the recently added Python test-data libraries under `Libraries/Utilities/`. Every library:

- Uses only the Python standard library plus `robot.api.deco`.
- Declares `ROBOT_LIBRARY_SCOPE = 'GLOBAL'` and `ROBOT_LIBRARY_VERSION = '1.0.0'`.
- Is byte-identical in the Browser (`templates/new_project`) and Selenium (`templates/new_project_selenium`) templates.
- Returns Python dictionaries/lists that can be stored in Robot variables, asserted on, or passed into the next generator to keep IDs and relationships consistent.

## Usage

Import each library you need:

```robot
*** Settings ***
Library    Libraries/Utilities/FishingDataGenerator.py
Library    Libraries/Utilities/CoworkingDataGenerator.py
```

All parameters are optional unless stated otherwise. When you omit a domain value, the generator picks a realistic random value; when you pass an existing record, related fields are reused.

### End-to-end example

```robot
*** Settings ***
Library    Libraries/Utilities/CoworkingDataGenerator.py

*** Test Cases ***
Create Booking From Generated Data
    ${space}=    Generate Coworking Space    city=Riyadh
    ${member}=    Generate Coworking Member    plan=Hot Desk Monthly
    ${booking}=    Generate Meeting Room Booking    member=${member}    space=${space}    duration_hours=2
    Should Not Be Empty    ${booking}[booking_reference]
    Should Be Equal    ${booking}[member_id]    ${member}[member_id]
```

Another common pattern is chaining generator outputs:

```robot
*** Settings ***
Library    Libraries/Utilities/BloodBankDataGenerator.py

*** Test Cases ***
Chain Generated Records
    ${donor}=    Generate Blood Donor    blood_type=O-
    ${donation}=    Generate Blood Donation    donor=${donor}
    ${unit}=    Generate Blood Unit    donation=${donation}
    Should Be Equal    ${unit}[donor_id]    ${donor}[donor_id]
```

## Libraries

### 1. Fishing & Fisheries — `FishingDataGenerator`

Commercial and recreational fishing: vessels, licenses and quota tracking, trips, catches, landings and violations.

**Import:** `Library    Libraries/Utilities/FishingDataGenerator.py`

**Example:**

```robot
    ${vessel}=    Generate Fishing Vessel    vessel_type=Trawler
    ${trip}=    Generate Fishing Trip    vessel=${vessel}
    ${catch}=    Generate Fish Catch    trip=${trip}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fishing Vessel Types** | — | Returns supported fishing vessel types. |
| **Get Fish Species** | — | Returns supported commercial fish/shellfish species. |
| **Generate Fishing Vessel** | `name=None, vessel_type=None, port=None, owner_name=None, status=None` | Generates a fishing vessel with registration, capacity, gear, crew and status. |
| **Generate Fishing License** | `holder_name=None, vessel=None, species=None, status=None` | Generates a fishing license/permit with species quota, area, gear and validity. |
| **Generate Fishing Trip** | `vessel=None, days_from_now=None, duration_days=None, crew_size=None, status=None` | Generates a fishing trip with dates, crew, fuel, catch target, cost and status. |
| **Generate Fish Catch** | `trip=None, vessel=None, species=None, weight_kg=None, catch_date=None` | Generates a fish catch record with species, weight, grade, price and revenue. |
| **Generate Quota Usage** | `license=None, vessel=None, species=None, quota_kg=None, period=None` | Generates species quota usage with caught weight, remaining quota, compliance and status. |
| **Generate Fish Landing** | `vessel=None, trip=None, port=None, landing_date=None, status=None` | Generates a fish landing record at port with species lots, weight, auction and value. |
| **Generate Fishing Violation** | `vessel=None, violation_type=None, fine=None, status=None` | Generates a fisheries violation record with type, location, fine, evidence and status. |

### 2. Cinema & Movie Theaters — `MovieTheaterDataGenerator`

Cinemas, screens, movies, showtimes, tickets, bookings, concession orders and reviews.

**Import:** `Library    Libraries/Utilities/MovieTheaterDataGenerator.py`

**Example:**

```robot
    ${cinema}=    Generate Cinema    city=Riyadh
    ${movie}=    Generate Movie    genre=Action
    ${showtime}=    Generate Showtime    movie=${movie}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Movie Genres** | — | Returns supported movie genres. |
| **Get Cinema Formats** | — | Returns supported cinema screening formats. |
| **Generate Cinema** | `name=None, brand=None, city=None, screens_count=None, status=None` | Generates a cinema with location, screens, seats, facilities, pricing and status. |
| **Generate Screen** | `cinema=None, screen_type=None, number=None, seats_count=None, status=None` | Generates a cinema screen with seats, sound, projection, layout and status. |
| **Generate Movie** | `title=None, genre=None, language=None, format=None, release_days_from_now=None, status=None` | Generates a movie with metadata, runtime, cast, ratings, formats and release status. |
| **Generate Showtime** | `cinema=None, screen=None, movie=None, days_from_now=None, time=None, status=None` | Generates a movie showtime with screen, date/time, format, pricing and seat availability. |
| **Generate Movie Ticket** | `showtime=None, booking=None, customer_name=None, seat_type=None, quantity=None, status=None` | Generates a movie ticket with seats, pricing, fees, VAT, QR and status. |
| **Generate Cinema Booking** | `customer_name=None, showtime=None, seats_count=None, food_items_count=None, status=None` | Generates a cinema booking with tickets, concession items, fees, VAT and total. |
| **Generate Concession Order** | `booking=None, customer_name=None, items_count=None, status=None` | Generates a cinema concessions order with items, VAT, pickup and status. |
| **Generate Movie Review** | `movie=None, customer_name=None, rating=None` | Generates a movie review with rating, comment, spoiler flag and recommendation. |

### 3. Recycling & Waste Recovery — `RecyclingDataGenerator`

Recycling centers, collection bins, pickup requests, material batches, contamination inspections, processing runs, commodity sales and reports.

**Import:** `Library    Libraries/Utilities/RecyclingDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Recycling Center    city=Riyadh
    ${bin}=    Generate Collection Bin    material=Plastic
    ${batch}=    Generate Material Batch    material=Aluminum
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Recycling Materials** | — | Returns supported recyclable material categories. |
| **Get Recycling Center Types** | — | Returns supported recycling facility types. |
| **Generate Recycling Center** | `name=None, center_type=None, city=None, capacity_tons_day=None, status=None` | Generates a recycling facility with capacity, accepted materials, equipment and status. |
| **Generate Collection Bin** | `bin_code=None, material=None, location_type=None, city=None, capacity_liters=None, status=None` | Generates a recycling collection bin with fill level, material, location and pickup status. |
| **Generate Pickup Request** | `customer_name=None, material=None, weight_kg=None, city=None, pickup_days_from_now=None, status=None` | Generates a recycling pickup request with material, weight, address, schedule and status. |
| **Generate Material Batch** | `center=None, material=None, weight_kg=None, status=None` | Generates a received recyclable material batch with weight, contamination, value and status. |
| **Generate Contamination Inspection** | `batch=None, inspector_name=None, status=None` | Generates a material contamination inspection with categories, score and decision. |
| **Generate Processing Run** | `center=None, batch=None, output_material=None, status=None` | Generates a recycling processing run with input/output weights, yield, energy and cost. |
| **Generate Commodity Sale** | `center=None, product=None, weight_tons=None, buyer=None, status=None` | Generates a sale of recycled commodities with price, transport, VAT and revenue. |
| **Generate Recycling Report** | `center=None, period_days=None, report_date=None` | Generates a recycling performance report with intake, output, diversion rate and revenue. |

### 4. Solar & PV — `SolarPowerDataGenerator`

Solar panels, inverters, installations, production readings, maintenance visits, permits and savings reports.

**Import:** `Library    Libraries/Utilities/SolarPowerDataGenerator.py`

**Example:**

```robot
    ${panel}=    Generate Solar Panel    technology=Monocrystalline
    ${system}=    Generate Solar Installation    capacity_kw=50
    ${reading}=    Generate Solar Production Reading    system=${system}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Solar Technologies** | — | Returns supported solar PV cell technologies. |
| **Get Solar System Types** | — | Returns supported solar installation types. |
| **Generate Solar Panel** | `model=None, technology=None, brand=None, wattage=None, price=None` | Generates a solar panel product with wattage, efficiency, dimensions, warranty and price. |
| **Generate Solar Inverter** | `brand=None, inverter_type=None, capacity_kw=None, phase=None` | Generates a solar inverter with capacity, MPPT, efficiency, protections and price. |
| **Generate Solar Installation** | `project_name=None, system_type=None, customer_name=None, capacity_kw=None, city=None, status=None` | Generates a solar installation with capacity, panels, inverters, mounting, cost and status. |
| **Generate Solar Production Reading** | `system=None, reading_date=None, status=None` | Generates a solar production reading with generation, irradiance, PR, temperature and alerts. |
| **Generate Solar Maintenance** | `system=None, maintenance_type=None, days_from_now=None, status=None` | Generates a solar maintenance visit with tasks, findings, production loss and cost. |
| **Generate Solar Permit** | `system=None, authority=None, days_from_now=None, status=None` | Generates a solar permit/application with authority, capacity, inspection and approval. |
| **Generate Solar Savings Report** | `system=None, period_days=None, report_date=None` | Generates a solar savings/performance report with production, savings, payback and CO2. |

### 5. Tattoo Studio — `TattooStudioDataGenerator`

Artists, designs, clients, consultations, appointments, consent forms, aftercare follow-ups and reviews.

**Import:** `Library    Libraries/Utilities/TattooStudioDataGenerator.py`

**Example:**

```robot
    ${artist}=    Generate Tattoo Artist    style=Fine Line
    ${design}=    Generate Tattoo Design    style=Minimalist
    ${appointment}=    Generate Tattoo Appointment    design=${design}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Tattoo Styles** | — | Returns supported tattoo styles. |
| **Get Tattoo Placements** | — | Returns supported body placement areas. |
| **Generate Tattoo Artist** | `name=None, style=None, experience_years=None, city=None, status=None` | Generates a tattoo artist with styles, portfolio, hygiene certs, rates and availability. |
| **Generate Tattoo Design** | `artist=None, client=None, style=None, placement=None, size=None, status=None` | Generates a tattoo design with style, placement, size, description, quote and approval. |
| **Generate Tattoo Client** | `name=None, age=None, city=None, status=None` | Generates a tattoo client profile with skin tone, medical flags, preferences and consent. |
| **Generate Tattoo Consultation** | `client=None, artist=None, design=None, days_from_now=None, status=None` | Generates a tattoo consultation with date, duration, brief, deposit and outcome. |
| **Generate Tattoo Appointment** | `client=None, artist=None, design=None, days_from_now=None, status=None` | Generates a tattoo appointment with schedule, duration, price, deposit, seat and status. |
| **Generate Tattoo Consent Form** | `client=None, artist=None, appointment=None, signed=None, status=None` | Generates a tattoo consent form with declarations, medical answers and signature status. |
| **Generate Aftercare Follow-Up** | `appointment=None, client=None, issue=None, days_after=None, status=None` | Generates a tattoo aftercare follow-up with healing assessment, issue and advice. |
| **Generate Tattoo Review** | `artist=None, appointment=None, client_name=None, rating=None` | Generates a tattoo studio review with ratings, comment and recommendation. |

### 6. Coworking & Flex Workspaces — `CoworkingDataGenerator`

Coworking spaces, members and plans, desks, private offices, meeting room bookings, day passes, invoices and tour bookings.

**Import:** `Library    Libraries/Utilities/CoworkingDataGenerator.py`

**Example:**

```robot
    ${location}=    Generate Coworking Space    city=Riyadh
    ${desk}=    Generate Desk    space=${location}
    ${member}=    Generate Coworking Member    plan=Hot Desk
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Coworking Plans** | — | Returns supported membership plans with pricing and inclusions. |
| **Get Coworking Amenities** | — | Returns supported workspace amenities. |
| **Generate Coworking Space** | `name=None, location_name=None, city=None, area_sqm=None, status=None` | Generates a coworking location with floors, desks, offices, rooms, amenities and pricing. |
| **Generate Coworking Member** | `name=None, company_name=None, plan=None, start_days_ago=None, city=None, status=None` | Generates a coworking member with plan, seats, price, billing, dates and status. |
| **Generate Desk** | `space=None, desk_type=None, zone=None, number=None, status=None` | Generates a desk workspace with location, type, equipment, availability and assignment. |
| **Generate Private Office** | `space=None, office_type=None, capacity=None, monthly_price=None, status=None` | Generates a private office/suite with capacity, rooms, equipment and pricing. |
| **Generate Meeting Room Booking** | `member=None, space=None, room=None, days_from_now=None, start_time=None, duration_hours=None, status=None` | Generates a meeting room booking with date, time, attendees, AV, cost and status. |
| **Generate Coworking Day Pass** | `visitor_name=None, space=None, visit_date=None, addons_count=None, status=None` | Generates a day pass with date, desk, add-ons, total, QR and status. |
| **Generate Coworking Invoice** | `member=None, plan=None, period_start=None, plan_days='monthly', discount_percent=None, status=None` | Generates a coworking invoice with plan fee, add-ons, discounts, VAT and payment. |
| **Generate Coworking Tour Booking** | `visitor_name=None, space=None, tour_days_from_now=None, tour_type=None, status=None` | Generates a workspace tour booking with date/time, host, attendees and follow-up. |

### 7. Driving School — `DrivingSchoolDataGenerator`

Instructors, training vehicles, learner drivers, lesson bookings, driving tests and invoices.

**Import:** `Library    Libraries/Utilities/DrivingSchoolDataGenerator.py`

**Example:**

```robot
    ${learner}=    Generate Learner Driver    package=10 Lessons
    ${instructor}=    Generate Driving Instructor    ${lesson}=
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Driving Lesson Packages** | — | Returns supported lesson packages with lesson count and price. |
| **Get Driving License Categories** | — | Returns supported driving license categories. |
| **Generate Driving Instructor** | `name=None, license_category=None, experience_years=None, transmission=None, city=None, status=None` | Generates a driving instructor with license, specialties, ratings, rates and status. |
| **Generate Training Vehicle** | `make=None, model=None, category=None, transmission=None, year=None, status=None` | Generates a driving-school training vehicle with plate, dual controls, inspections and status. |
| **Generate Learner Driver** | `name=None, age=None, license_category=None, transmission=None, package=None, city=None, status=None` | Generates a learner driver profile with package, lessons, progress, test readiness and status. |
| **Generate Driving Lesson** | `learner=None, instructor=None, vehicle=None, days_from_now=None, duration_minutes=None, status=None, focus=None` | Generates a driving lesson booking with date/time, instructor, vehicle, focus and status. |
| **Generate Driving Test** | `learner=None, days_from_now=None, test_type=None, status=None, result_passed=None` | Generates a driving test booking with test type, examiner, vehicle, result and retake. |
| **Generate Driving School Invoice** | `learner=None, package=None, discount_percent=None, status=None` | Generates a driving-school invoice with package, extra lessons, discount, VAT and payment. |

### 8. Moving Company — `MovingCompanyDataGenerator`

Moving quotes, jobs, crews, packing inventories, moving storage units and damage claims.

**Import:** `Library    Libraries/Utilities/MovingCompanyDataGenerator.py`

**Example:**

```robot
    ${quote}=    Generate Moving Quote    move_type=House Move
    ${job}=    Generate Moving Job    quote=${quote}
    ${inventory}=    Generate Packing Inventory    job=${job}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Moving Types** | — | Returns supported move types. |
| **Get Moving Service Levels** | — | Returns supported moving service levels. |
| **Generate Moving Quote** | `customer_name=None, move_type=None, origin_city=None, destination_city=None, move_days_from_now=None, status=None` | Generates a moving quote with route, rooms, volume, packing, price and validity. |
| **Generate Moving Job** | `quote=None, customer_name=None, move_type=None, origin_city=None, destination_city=None, days_from_now=None, status=None` | Generates a moving job with schedule, crew, truck, steps, payment and status. |
| **Generate Moving Crew** | `crew_lead=None, size=None, city=None, availability=None` | Generates a moving crew with roles, certifications, equipment and rating. |
| **Generate Packing Inventory** | `job=None, items_count=None, status=None` | Generates a packing inventory with item list, condition, boxes, value and fragile flags. |
| **Generate Moving Storage Unit** | `unit_size=None, city=None, member=None, status=None` | Generates a storage unit with size, climate control, access, price and occupancy. |
| **Generate Moving Damage Claim** | `job=None, customer_name=None, claim_type=None, amount=None, status=None` | Generates a moving damage claim with item, evidence, compensation, adjuster and status. |

### 9. Self Storage — `SelfStorageDataGenerator`

Storage facilities, units, tenants, rentals, access logs, inventory records, invoices and lien/auction notices.

**Import:** `Library    Libraries/Utilities/SelfStorageDataGenerator.py`

**Example:**

```robot
    ${facility}=    Generate Storage Facility    city=Riyadh
    ${unit}=    Generate Storage Unit    size=10x10 ft
    ${rental}=    Generate Storage Rental    unit=${unit}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Storage Unit Sizes** | — | Returns supported storage unit sizes. |
| **Get Storage Unit Types** | — | Returns supported storage unit types. |
| **Generate Storage Facility** | `name=None, facility_type=None, city=None, status=None` | Generates a storage facility with units, occupancy, security, access and revenue. |
| **Generate Storage Unit** | `facility=None, size=None, unit_type=None, status=None` | Generates a storage unit with size, type, features, pricing and occupancy status. |
| **Generate Storage Tenant** | `name=None, tenant_type=None, city=None, status=None` | Generates a storage tenant profile with contact, ID, billing and status. |
| **Generate Storage Rental** | `tenant=None, unit=None, facility=None, start_days_ago=None, plan=None, status=None` | Generates a storage rental agreement with dates, plan, rent, deposit, payments and status. |
| **Generate Storage Access Log** | `rental=None, tenant=None, unit=None, access_days_ago=None, access_type=None, status=None` | Generates a storage facility access log entry with gate/unit events and validation. |
| **Generate Storage Inventory Record** | `rental=None, items_count=None, inspection_date=None, status=None` | Generates a storage unit contents inventory record with categories, value and condition. |
| **Generate Storage Invoice** | `rental=None, tenant=None, period_start=None, discount_percent=None, status=None` | Generates a storage invoice with rent, fees, late charges, discount, VAT and payment. |
| **Generate Unit Auction Notice** | `rental=None, unit=None, auction_date_days_from_now=None, status=None` | Generates a lien/unit auction notice with outstanding balance, key date and status. |

### 10. Pest Control — `PestControlDataGenerator`

Pest profiles, technicians, clients, inspections, treatments, service plans, follow-ups and invoices.

**Import:** `Library    Libraries/Utilities/PestControlDataGenerator.py`

**Example:**

```robot
    ${pest}=    Generate Pest Profile    pest_type=Termite
    ${inspection}=    Generate Pest Inspection    ${treatment}=
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pest Types** | — | Returns supported pest types. |
| **Get Pest Treatment Types** | — | Returns supported pest treatment types. |
| **Generate Pest Profile** | `pest_type=None, infestation_level=None, habitat=None` | Generates a pest profile with description, signs, risks, breeding and recommended treatments. |
| **Generate Pest Technician** | `name=None, specialty=None, experience_years=None, city=None, status=None` | Generates a pest-control technician with licenses, certifications, specialties and availability. |
| **Generate Pest Client** | `name=None, property_type=None, city=None, status=None` | Generates a pest-control client with property, contact, service plan and preferences. |
| **Generate Pest Inspection** | `client=None, technician=None, inspection_date_days_from_now=None, status=None` | Generates a pest inspection with findings, affected areas, severity and recommended actions. |
| **Generate Pest Treatment** | `client=None, technician=None, inspection=None, pest=None, treatment_type=None, treatment_days_from_now=None, status=None` | Generates a pest treatment with chemicals, areas, safety instructions, cost and status. |
| **Generate Pest Service Plan** | `client=None, plan=None, start_days_ago=None, status=None` | Generates a pest-control service contract with plan, visits, pricing, warranty and status. |
| **Generate Treatment Follow-Up** | `treatment=None, client=None, days_after_treatment=None, status=None` | Generates a treatment follow-up with effectiveness, pest activity and retreatment decision. |
| **Generate Pest Control Invoice** | `client=None, treatment=None, plan=None, discount_percent=None, status=None` | Generates a pest-control invoice with service lines, discount, VAT and payment. |

### 11. Pool Maintenance — `PoolMaintenanceDataGenerator`

Swimming pools, equipment, chemical readings, service visits, repair orders, service plans and water treatments.

**Import:** `Library    Libraries/Utilities/PoolMaintenanceDataGenerator.py`

**Example:**

```robot
    ${pool}=    Generate Swimming Pool    pool_type=Residential
    ${reading}=    Generate Pool Chemical Reading    pool=${pool}
    ${visit}=    Generate Pool Service Visit    pool=${pool}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pool Types** | — | Returns supported pool types. |
| **Get Pool Sanitization Types** | — | Returns supported pool sanitization systems. |
| **Generate Swimming Pool** | `name=None, pool_type=None, customer_name=None, city=None, volume_liters=None, status=None` | Generates a swimming pool with dimensions, volume, equipment, sanitation and status. |
| **Generate Pool Equipment** | `pool=None, equipment_type=None, install_year=None, status=None` | Generates a pool equipment record with model, serial, warranty, runtime and status. |
| **Generate Pool Chemical Reading** | `pool=None, reading_time=None, status=None` | Generates a pool chemical reading with pH, chlorine, alkalinity, stabilizer and alerts. |
| **Generate Pool Service Visit** | `pool=None, technician_name=None, service_type=None, days_from_now=None, status=None` | Generates a pool service visit with tasks, readings, work performed, cost and status. |
| **Generate Pool Repair Order** | `pool=None, equipment=None, issue=None, days_from_now=None, status=None` | Generates a pool repair order with diagnosis, parts, labor, VAT and completion. |
| **Generate Pool Service Plan** | `pool=None, customer_name=None, plan_type=None, start_days_ago=None, status=None` | Generates a recurring pool service plan with visits, pricing, start/end and status. |
| **Generate Pool Water Treatment** | `pool=None, reading=None, treatment_type=None, status=None` | Generates a pool water treatment with chemicals, quantities, dosage, cost and result. |

### 12. Blood Bank — `BloodBankDataGenerator`

Donors, donations, blood units, transfusion requests, inventory summaries, allocations, transfusion records and donation appointments.

**Import:** `Library    Libraries/Utilities/BloodBankDataGenerator.py`

**Example:**

```robot
    ${donor}=    Generate Blood Donor    blood_type=O-
    ${donation}=    Generate Blood Donation    donor=${donor}
    ${unit}=    Generate Blood Unit    donation=${donation}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Blood Types** | — | Returns supported ABO/Rh blood types. |
| **Get Blood Components** | — | Returns supported blood component types. |
| **Generate Blood Donor** | `name=None, blood_type=None, gender=None, age=None, city=None, status=None` | Generates a blood donor profile with blood type, eligibility, history, contact and status. |
| **Generate Blood Donation** | `donor=None, donation_date=None, component=None, volume_ml=None, status=None` | Generates a blood donation record with screening, vitals, bag, volume and status. |
| **Generate Blood Unit** | `donation=None, component=None, blood_type=None, status=None, storage_days_ago=None` | Generates a blood unit with barcode, component, storage, expiry, tests and status. |
| **Generate Transfusion Request** | `patient_name=None, blood_type=None, component=None, units_required=None, urgency=None, status=None` | Generates a blood transfusion request with patient, indication, units, urgency and status. |
| **Generate Blood Inventory Summary** | `center=None, report_date=None` | Generates a blood-bank inventory summary with stock by blood type, components and expiry risk. |
| **Generate Blood Request Allocation** | `request=None, unit=None, status=None` | Generates a unit allocation for a transfusion request with crossmatch and issue data. |
| **Generate Transfusion Record** | `request=None, allocation=None, patient_name=None, status=None, reaction=None` | Generates a transfusion record with unit, start/end, vitals, reaction and outcome. |
| **Generate Blood Donation Appointment** | `donor=None, donation_center=None, days_from_now=None, donation_type=None, status=None` | Generates a donation appointment with center, date/time, type, screening and status. |

## Return value conventions

- Generator keywords return a `dict`; list/getter keywords return a `list` or scalar metadata.
- Most generated dictionaries include an ID and a human-readable code/reference (for example `vessel_id`, `registration_number`, `quote_number`, `booking_reference`).
- Monetary amounts use `SAR` and include `currency`; totals include VAT where applicable.
- Dates are ISO-8601 strings (`YYYY-MM-DD`) and timestamps are UTC ISO-8601 strings ending in `Z`.
- `Get *` keywords return the supported domain values (types, categories, packages, plans) so tests can loop over valid options.
