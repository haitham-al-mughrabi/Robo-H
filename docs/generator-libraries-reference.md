# Test Data Generator Libraries Reference

Reference for the recently added Python test-data libraries under `Libraries/Utilities/DataGenerators/<Category>/`. Every library:

- Uses the Python standard library plus `robot.api.deco`; date helpers may use `python-dateutil`/`hijri-converter`, and `FileGenerator` uses `Pillow` and `python-docx`. Both template `requirements.txt` files include these dependencies.
- Declares `ROBOT_LIBRARY_SCOPE = 'GLOBAL'` and `ROBOT_LIBRARY_VERSION = '1.0.0'`.
- Is byte-identical in the Browser (`templates/new_project`) and Selenium (`templates/new_project_selenium`) templates.
- Returns Python dictionaries/lists that can be stored in Robot variables, asserted on, or passed into the next generator to keep IDs and relationships consistent.

## Usage

Import each library you need:

```robot
*** Settings ***
Library    Libraries/Utilities/DataGenerators/Agriculture/FishingDataGenerator.py
Library    Libraries/Utilities/DataGenerators/Business/CoworkingDataGenerator.py
```

All parameters are optional unless stated otherwise. When you omit a domain value, the generator picks a realistic random value; when you pass an existing record, related fields are reused.

### End-to-end example

```robot
*** Settings ***
Library    Libraries/Utilities/DataGenerators/Business/CoworkingDataGenerator.py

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
Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/BloodBankDataGenerator.py

*** Test Cases ***
Chain Generated Records
    ${donor}=    Generate Blood Donor    blood_type=O-
    ${donation}=    Generate Blood Donation    donor=${donor}
    ${unit}=    Generate Blood Unit    donation=${donation}
    Should Be Equal    ${unit}[donor_id]    ${donor}[donor_id]
```

## Categories

| Category | Folder | Libraries |
| --- | --- | --- |
| Agriculture & Fisheries | `Libraries/Utilities/DataGenerators/Agriculture/` | 8 |
| Animals | `Libraries/Utilities/DataGenerators/Animals/` | 6 |
| Arts & Media | `Libraries/Utilities/DataGenerators/ArtsAndMedia/` | 19 |
| Business | `Libraries/Utilities/DataGenerators/Business/` | 24 |
| Commerce | `Libraries/Utilities/DataGenerators/Commerce/` | 19 |
| Core & Shared | `Libraries/Utilities/DataGenerators/Core/` | 26 |
| Education | `Libraries/Utilities/DataGenerators/Education/` | 9 |
| Environment | `Libraries/Utilities/DataGenerators/Environment/` | 8 |
| Finance | `Libraries/Utilities/DataGenerators/Finance/` | 16 |
| Food & Beverage | `Libraries/Utilities/DataGenerators/FoodAndBeverage/` | 39 |
| Health & Beauty | `Libraries/Utilities/DataGenerators/HealthAndBeauty/` | 42 |
| Home Services | `Libraries/Utilities/DataGenerators/HomeServices/` | 45 |
| Industrial | `Libraries/Utilities/DataGenerators/Industrial/` | 8 |
| Leisure | `Libraries/Utilities/DataGenerators/Leisure/` | 49 |
| Public Services | `Libraries/Utilities/DataGenerators/PublicServices/` | 11 |
| Science | `Libraries/Utilities/DataGenerators/Science/` | 11 |
| Sports | `Libraries/Utilities/DataGenerators/Sports/` | 47 |
| Technology | `Libraries/Utilities/DataGenerators/Technology/` | 41 |
| Transport | `Libraries/Utilities/DataGenerators/Transport/` | 25 |
| Travel | `Libraries/Utilities/DataGenerators/Travel/` | 9 |

## Libraries

### 1. Fishing & Fisheries — `FishingDataGenerator`

Commercial and recreational fishing: vessels, licenses and quota tracking, trips, catches, landings and violations.

**Import:** `Library    Libraries/Utilities/DataGenerators/Agriculture/FishingDataGenerator.py`

**Example:**

```robot
    ${vessel}=    Generate Fishing Vessel    vessel_type="Trawler"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/MovieTheaterDataGenerator.py`

**Example:**

```robot
    ${cinema}=    Generate Cinema    city="Riyadh"
    ${movie}=    Generate Movie    genre="Action"
    ${showtime}=    Generate Showtime    movie=${movie}    screen=${screen}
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

**Import:** `Library    Libraries/Utilities/DataGenerators/Environment/RecyclingDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Recycling Center    city="Riyadh"
    ${bin}=    Generate Collection Bin    material="Plastic"
    ${batch}=    Generate Material Batch    material="Aluminum"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/Environment/SolarPowerDataGenerator.py`

**Example:**

```robot
    ${panel}=    Generate Solar Panel    technology="Monocrystalline"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/TattooStudioDataGenerator.py`

**Example:**

```robot
    ${artist}=    Generate Tattoo Artist    style="Fine Line"
    ${design}=    Generate Tattoo Design    style="Minimalist"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/Business/CoworkingDataGenerator.py`

**Example:**

```robot
    ${location}=    Generate Coworking Space    city="Riyadh"
    ${desk}=    Generate Desk    space=${location}
    ${member}=    Generate Coworking Member    plan="Hot Desk"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/DrivingSchoolDataGenerator.py`

**Example:**

```robot
    ${learner}=    Generate Learner Driver    package="10 Lessons"
    ${instructor}=    Generate Driving Instructor
    ${lesson}=    Generate Driving Lesson    learner=${learner}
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

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/MovingCompanyDataGenerator.py`

**Example:**

```robot
    ${quote}=    Generate Moving Quote    move_type="House Move"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/SelfStorageDataGenerator.py`

**Example:**

```robot
    ${facility}=    Generate Storage Facility    city="Riyadh"
    ${unit}=    Generate Storage Unit    size="10x10 ft"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/PestControlDataGenerator.py`

**Example:**

```robot
    ${pest}=    Generate Pest Profile    pest_type="Termite"
    ${inspection}=    Generate Pest Inspection
    ${treatment}=    Generate Pest Treatment    pest=${pest}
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

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/PoolMaintenanceDataGenerator.py`

**Example:**

```robot
    ${pool}=    Generate Swimming Pool    pool_type="Residential"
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

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/BloodBankDataGenerator.py`

**Example:**

```robot
    ${donor}=    Generate Blood Donor    blood_type="O-"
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

### 13. Cloud Kitchens & Delivery Brands — `CloudKitchenDataGenerator`

Cloud kitchens, virtual brands, menu items, delivery zones, orders, payouts and inspections.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/CloudKitchenDataGenerator.py`

**Example:**

```robot
    ${kitchen}=    Generate Cloud Kitchen    city=Riyadh
    ${brand}=    Generate Virtual Brand    kitchen=${kitchen}    cuisine=Burgers
    ${order}=    Generate Kitchen Order    kitchen=${kitchen}    brand=${brand}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Kitchen Cuisines** | — | Returns supported cloud-kitchen cuisines. |
| **Get Kitchen Order Statuses** | — | Returns supported kitchen order lifecycle statuses. |
| **Generate Cloud Kitchen** | `name=None, city=None, district=None, capacity_orders_day=None, status=None` | Generates a cloud kitchen facility with capacity, equipment, brands, licensing and status. |
| **Generate Virtual Brand** | `kitchen=None, cuisine=None, brand_name=None, status=None` | Generates a virtual delivery brand operating from a cloud kitchen. |
| **Generate Kitchen Menu Item** | `brand=None, category=None, item_name=None, price=None, status=None` | Generates a cloud-kitchen menu item with price, cost, margin, allergens and availability. |
| **Generate Delivery Zone** | `kitchen=None, city=None, radius_km=None, status=None` | Generates a kitchen delivery zone with districts, radii, fees, timing and status. |
| **Generate Kitchen Order** | `kitchen=None, brand=None, items_count=None, days_from_now=None, status=None` | Generates a delivery order with items, fees, VAT, timing, channel and status. |
| **Generate Kitchen Payout** | `kitchen=None, period_days=None, status=None` | Generates a cloud-kitchen settlement payout with gross sales, commission, fees and net amount. |
| **Generate Kitchen Inspection** | `kitchen=None, inspector_name=None, days_from_now=None, status=None` | Generates a food-safety inspection with scores, findings, actions and status. |

### 14. Home Inspections — `HomeInspectionDataGenerator`

Home inspectors, inspected properties, inspections, findings, reports, repair estimates and appointments.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/HomeInspectionDataGenerator.py`

**Example:**

```robot
    ${inspector}=    Generate Home Inspector    city=Riyadh
    ${property}=    Generate Inspected Property    property_type=Villa
    ${inspection}=    Generate Home Inspection    property=${property}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Inspection Systems** | — | Returns supported home systems that can be inspected. |
| **Get Finding Severities** | — | Returns supported inspection finding severity levels. |
| **Generate Home Inspector** | `name=None, license_type=None, city=None, status=None` | Generates a home inspector profile with license, certifications, coverage and ratings. |
| **Generate Inspected Property** | `property_type=None, city=None, district=None, year_built=None, status=None` | Generates an inspected property with type, size, rooms, age, occupancy and owner contact. |
| **Generate Home Inspection** | `property=None, inspector=None, inspection_type=None, days_from_now=None, status=None` | Generates a home inspection with schedule, duration, systems inspected and summary. |
| **Generate Home Inspection Finding** | `inspection=None, system=None, severity=None, status=None` | Generates an inspection finding with system, severity, location, recommendation and cost range. |
| **Generate Home Inspection Report** | `inspection=None, findings_count=None, status=None` | Generates an inspection report with findings summary, delivery, score and attachments. |
| **Generate Home Repair Estimate** | `finding=None, contractor_name=None, status=None` | Generates a repair estimate for an inspection finding with scope, materials, labor and total. |
| **Generate Home Inspection Appointment** | `inspector=None, property=None, days_from_now=None, status=None` | Generates a scheduled home-inspection appointment with slot, confirmation and reminders. |

### 15. Signage & Fabrication — `SignageDataGenerator`

Signage clients, projects, orders, fabrication jobs, installation jobs, permits, site surveys and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Industrial/SignageDataGenerator.py`

**Example:**

```robot
    ${client}=    Generate Signage Client    city=Riyadh
    ${project}=    Generate Signage Project    client=${client}    sign_type=Monument Sign
    ${order}=    Generate Sign Order    project=${project}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Sign Types** | — | Returns supported signage product types. |
| **Get Signage Materials** | — | Returns supported signage fabrication materials. |
| **Generate Signage Client** | `name=None, company_name=None, company_type=None, city=None, status=None` | Generates a signage client with contact, company type, projects and payment terms. |
| **Generate Signage Project** | `client=None, sign_type=None, city=None, status=None` | Generates a signage project with site, sign specs, quote, timeline and status. |
| **Generate Sign Order** | `project=None, quantity=None, price=None, status=None` | Generates a sign production order with quantities, pricing, deposit and status. |
| **Generate Sign Fabrication Job** | `order=None, days_from_now=None, status=None` | Generates a sign fabrication job with schedule, machines, operator, QA and status. |
| **Generate Sign Installation Job** | `order=None, days_from_now=None, team_size=None, status=None` | Generates a sign installation job with schedule, crew, equipment, access method and safety. |
| **Generate Signage Permit** | `project=None, authority=None, days_from_now=None, status=None` | Generates a signage permit application with documents, fees, timeline and status. |
| **Generate Signage Site Survey** | `project=None, days_from_now=None, status=None` | Generates a site survey with measurements, mounting surface, power, access and hazards. |
| **Generate Signage Invoice** | `project=None, discount_percent=None, status=None` | Generates a signage invoice with production lines, deposit, balance, VAT and payment. |

### 16. Forensic Labs — `ForensicLabDataGenerator`

Forensic labs, examiners, cases, evidence, test requests, results, chain-of-custody transfers and reports.

**Import:** `Library    Libraries/Utilities/DataGenerators/Science/ForensicLabDataGenerator.py`

**Example:**

```robot
    ${lab}=    Generate Forensic Lab    lab_type=DNA
    ${case}=    Generate Forensic Case    case_type=Homicide
    ${evidence}=    Generate Evidence Item    case=${case}    evidence_type=DNA Swab
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Forensic Disciplines** | — | Returns supported forensic laboratory disciplines. |
| **Get Evidence Types** | — | Returns supported forensic evidence item types. |
| **Generate Forensic Lab** | `name=None, lab_type=None, city=None, status=None` | Generates a forensic laboratory with accreditation, disciplines, capacity and security. |
| **Generate Forensic Examiner** | `name=None, discipline=None, lab=None, status=None` | Generates a forensic examiner with discipline, certifications, caseload and court experience. |
| **Generate Forensic Case** | `case_type=None, priority=None, agency=None, status=None` | Generates a forensic case with agency, offense details, exhibits, priority and status. |
| **Generate Evidence Item** | `case=None, evidence_type=None, status=None` | Generates an evidence item with barcode, collection details, storage and custody status. |
| **Generate Forensic Test Request** | `case=None, discipline=None, lab=None, priority=None, status=None` | Generates a forensic test request with sample, techniques, lab, due date and status. |
| **Generate Forensic Test Result** | `case=None, evidence=None, conclusion=None, status=None` | Generates a laboratory test result with findings, measurements, interpretation and peer review. |
| **Generate Chain Of Custody Transfer** | `evidence=None, from_person=None, to_person=None, status=None` | Generates a chain-of-custody transfer record with condition checks, seals and signatures. |
| **Generate Forensic Report** | `case=None, author=None, days_from_now=None, status=None` | Generates a forensic report with findings summary, exhibits, conclusions and distribution. |

### 17. Ferry & Water Transport — `FerryDataGenerator`

Ferry operators, vessels, routes, schedules, crossings, tickets, bookings and boarding passes.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/FerryDataGenerator.py`

**Example:**

```robot
    ${operator}=    Generate Ferry Operator    country=Saudi Arabia
    ${route}=    Generate Ferry Route    origin_port=Jeddah    destination_port=Yanbu
    ${schedule}=    Generate Ferry Schedule    route=${route}    vessel=${vessel}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ferry Vessel Types** | — | Returns supported ferry vessel types. |
| **Get Ferry Ticket Classes** | — | Returns supported ferry ticket classes. |
| **Generate Ferry Operator** | `name=None, country=None, status=None` | Generates a ferry operator with license, fleet size, services, contact and status. |
| **Generate Ferry Vessel** | `operator=None, vessel_type=None, capacity_passengers=None, status=None` | Generates a ferry vessel with capacity, vehicle deck, speed, crew, safety and status. |
| **Generate Ferry Route** | `origin_port=None, destination_port=None, distance_nm=None, status=None` | Generates a ferry route with ports, distance, crossing duration, terminals and status. |
| **Generate Ferry Schedule** | `route=None, vessel=None, days_from_now=None, status=None` | Generates a ferry schedule with date, departure/arrival times, availability and status. |
| **Generate Ferry Crossing** | `route=None, vessel=None, schedule=None, status=None` | Generates an actual ferry crossing with actual times, loads, delays, fuel and status. |
| **Generate Ferry Ticket** | `route=None, crossing=None, passenger_name=None, ticket_class=None, status=None` | Generates a ferry ticket with passenger, class, seat, fare, fees, barcode and status. |
| **Generate Ferry Booking** | `route=None, crossing=None, passengers_count=None, vehicles_count=None, status=None` | Generates a ferry booking with passengers, vehicles, fare breakdown, contact and status. |
| **Generate Ferry Boarding Pass** | `booking=None, passenger_name=None, seat_preference=None, status=None` | Generates a ferry boarding pass with seat, gate, boarding time, QR and checks. |

### 18. Ski Resorts — `SkiResortDataGenerator`

Ski resorts, slopes, lifts, lift tickets, equipment rentals, lessons, snow reports and incidents.

**Import:** `Library    Libraries/Utilities/DataGenerators/Travel/SkiResortDataGenerator.py`

**Example:**

```robot
    ${resort}=    Generate Ski Resort    region=Alps
    ${slope}=    Generate Ski Slope    resort=${resort}    difficulty=Blue
    ${ticket}=    Generate Ski Lift Ticket    resort=${resort}    days=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ski Slope Difficulties** | — | Returns supported ski slope difficulty ratings. |
| **Get Ski Lift Types** | — | Returns supported ski lift types. |
| **Generate Ski Resort** | `name=None, region=None, status=None` | Generates a ski resort with elevation, slopes, lifts, season, facilities and status. |
| **Generate Ski Slope** | `resort=None, difficulty=None, status=None` | Generates a ski slope with difficulty, length, vertical drop, grooming, lighting and status. |
| **Generate Ski Lift** | `resort=None, lift_type=None, capacity_per_hour=None, status=None` | Generates a ski lift with type, capacity, ride time, stations, safety and status. |
| **Generate Ski Lift Ticket** | `resort=None, ticket_type=None, days=None, price=None, status=None` | Generates a ski lift ticket with type, validity, pricing, insurance, QR and status. |
| **Generate Ski Equipment Rental** | `resort=None, skier_name=None, equipment_type=None, days=None, status=None` | Generates a ski equipment rental with items, sizes, days, rates, deposit and status. |
| **Generate Ski Lesson** | `resort=None, instructor_name=None, level=None, days_from_now=None, status=None` | Generates a ski lesson booking with level, instructor, duration, meeting point, price and status. |
| **Generate Ski Snow Report** | `resort=None, report_date=None` | Generates a daily snow report with depth, fresh snow, groomed runs, lifts and conditions. |
| **Generate Ski Incident** | `resort=None, slope=None, severity=None, status=None` | Generates a ski incident report with type, location, injury, response, patrol actions and status. |

### 19. Food Trucks — `FoodTruckDataGenerator`

Food trucks, menu items, serving locations, permits, shifts, orders and inspections.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/FoodTruckDataGenerator.py`

**Example:**

```robot
    ${truck}=    Generate Food Truck    city=Riyadh    cuisine=Burgers
    ${item}=    Generate Food Truck Menu Item    truck=${truck}
    ${shift}=    Generate Food Truck Shift    truck=${truck}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Food Truck Cuisines** | — | Returns supported food-truck cuisines. |
| **Get Food Truck Service Types** | — | Returns supported food-truck service modes. |
| **Generate Food Truck** | `name=None, city=None, owner_name=None, cuisine=None, status=None` | Generates a food truck profile with vehicle details, cuisine, equipment, permits and status. |
| **Generate Food Truck Menu Item** | `truck=None, category=None, price=None, status=None` | Generates a food-truck menu item with category, pricing, cost, allergens and availability. |
| **Generate Food Truck Location** | `truck=None, city=None, spot_type=None, status=None` | Generates a food-truck serving location with address, hours, fees, capacity and status. |
| **Generate Food Truck Permit** | `truck=None, authority=None, permit_type=None, status=None` | Generates a food-truck permit with authority, dates, fees, documents and status. |
| **Generate Food Truck Shift** | `truck=None, days_from_now=None, start_time=None, status=None` | Generates a food-truck operating shift with location, crew, times, sales and status. |
| **Generate Food Truck Order** | `truck=None, items_count=None, days_from_now=None, status=None` | Generates a food-truck order with items, totals, VAT, payment and pickup details. |
| **Generate Food Truck Inspection** | `truck=None, days_from_now=None, status=None` | Generates a food-truck inspection with scores, violations, temperature logs and status. |

### 20. Equestrian & Stables — `EquestrianDataGenerator`

Stables, horses, riders, instructors, lessons, boarding contracts, veterinary records and competitions.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/EquestrianDataGenerator.py`

**Example:**

```robot
    ${stable}=    Generate Equestrian Stable    city=Riyadh
    ${horse}=    Generate Horse    stable=${stable}    breed=Arabian
    ${lesson}=    Generate Riding Lesson    horse=${horse}    rider=${rider}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Horse Breeds** | — | Returns supported horse breeds. |
| **Get Riding Disciplines** | — | Returns supported equestrian disciplines. |
| **Generate Equestrian Stable** | `name=None, city=None, capacity_horses=None, status=None` | Generates a stable/equestrian facility with capacity, services, staff, amenities and status. |
| **Generate Horse** | `stable=None, breed=None, name=None, status=None` | Generates a horse profile with breed, pedigree, markings, health, feed and boarding status. |
| **Generate Equestrian Rider** | `name=None, age=None, discipline=None, status=None` | Generates a rider profile with level, goals, emergency contacts, package and status. |
| **Generate Riding Instructor** | `name=None, discipline=None, stable=None, status=None` | Generates a riding instructor with certifications, specialties, rates, schedule and status. |
| **Generate Riding Lesson** | `rider=None, instructor=None, horse=None, days_from_now=None, status=None` | Generates a riding lesson booking with schedule, horse, discipline, cost and status. |
| **Generate Horse Boarding Contract** | `stable=None, horse=None, owner_name=None, status=None` | Generates a horse boarding contract with stall, feed, services, fees, dates and status. |
| **Generate Veterinary Record** | `horse=None, exam_type=None, days_from_now=None, status=None` | Generates an equine veterinary record with exam type, vitals, findings, vaccines and status. |
| **Generate Equestrian Competition** | `stable=None, discipline=None, days_from_now=None, status=None` | Generates an equestrian competition with classes, venue, entries, prizes, fees and status. |

### 21. Craft Breweries — `BreweryDataGenerator`

Breweries, beer recipes, batches, tanks, quality tests, kegs, distribution orders, taproom orders and tours.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/BreweryDataGenerator.py`

**Example:**

```robot
    ${brewery}=    Generate Brewery    city=Riyadh
    ${recipe}=    Generate Beer Recipe    style=IPA
    ${batch}=    Generate Brewing Batch    recipe=${recipe}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Beer Styles** | — | Returns supported beer styles. |
| **Get Brewery Tank Types** | — | Returns supported brewery tank types. |
| **Generate Brewery** | `name=None, city=None, capacity_hectoliters=None, status=None` | Generates a brewery with capacity, equipment, taproom, licenses and status. |
| **Generate Beer Recipe** | `brewery=None, style=None, abv=None, status=None` | Generates a beer recipe with target OG/FG, ABV, IBU, SRM, malts, hops, yeast and status. |
| **Generate Brewing Batch** | `recipe=None, brewery=None, status=None` | Generates a brewing batch with tank, dates, gravity, efficiency, yield, losses and status. |
| **Generate Fermentation Tank** | `brewery=None, tank_type=None, capacity_liters=None, status=None` | Generates a brewery tank with type, capacity, material, cooling, sensors and status. |
| **Generate Quality Control Test** | `batch=None, test_type=None, status=None` | Generates a brewery QC test with parameters, measured value, spec limits, result and status. |
| **Generate Keg** | `batch=None, size_liters=None, status=None` | Generates a keg record with size, fill date, location, deposit, tracking and status. |
| **Generate Beer Distribution Order** | `brewery=None, customer_name=None, kegs_count=None, status=None` | Generates a distribution order with customer, kegs/cans, delivery, pricing, VAT and status. |
| **Generate Taproom Order** | `brewery=None, items_count=None, status=None` | Generates a taproom order with drinks, food, tab, VAT, tip, payment and status. |
| **Generate Brewery Tour** | `brewery=None, days_from_now=None, status=None` | Generates a brewery tour booking/slot with capacity, guide, inclusions, price and status. |

### 22. Amusement Parks — `AmusementParkDataGenerator`

Parks, rides, maintenance, operation logs, tickets, bookings, food stalls and incidents.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/AmusementParkDataGenerator.py`

**Example:**

```robot
    ${park}=    Generate Amusement Park    city=Riyadh
    ${ride}=    Generate Amusement Ride    park=${park}    ride_type=Roller Coaster
    ${ticket}=    Generate Park Ticket    park=${park}    ticket_type=Day Pass
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Amusement Ride Types** | — | Returns supported amusement ride types. |
| **Get Ride Thrill Levels** | — | Returns supported ride thrill levels. |
| **Generate Amusement Park** | `name=None, city=None, status=None` | Generates an amusement park with size, rides, capacity, facilities, ticket prices and status. |
| **Generate Amusement Ride** | `park=None, ride_type=None, thrill_level=None, status=None` | Generates an amusement ride with category, limits, capacity, cycle time, safety and status. |
| **Generate Ride Maintenance** | `ride=None, days_from_now=None, status=None` | Generates a ride maintenance work order with inspection type, tasks, parts, downtime and status. |
| **Generate Ride Operation Log** | `ride=None, status=None` | Generates a ride operation log entry with cycles, riders, downtime, operator and status. |
| **Generate Park Ticket** | `park=None, ticket_type=None, price=None, status=None` | Generates an amusement park ticket with type, dates, price, taxes, QR and status. |
| **Generate Park Booking** | `park=None, ticket=None, visitors_count=None, visit_date=None, status=None` | Generates a group/park booking with visit date, visitors, add-ons, pricing, deposit and status. |
| **Generate Park Food Stall** | `park=None, cuisine=None, status=None` | Generates a park food stall with cuisine, menu highlights, prices, queue, hygiene and status. |
| **Generate Park Incident** | `park=None, ride=None, severity=None, status=None` | Generates a park incident report with type, location, injury, response, compensation and status. |

### 23. Escape Rooms — `EscapeRoomDataGenerator`

Venues, rooms, game masters, bookings, sessions, hint logs, reviews and maintenance.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/EscapeRoomDataGenerator.py`

**Example:**

```robot
    ${venue}=    Generate Escape Room Venue    city=Riyadh
    ${room}=    Generate Escape Room    venue=${venue}    theme=Egyptian Tomb
    ${booking}=    Generate Escape Room Booking    room=${room}    players_count=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Escape Room Themes** | — | Returns supported escape-room themes. |
| **Get Escape Room Difficulty Levels** | — | Returns supported escape-room difficulty levels. |
| **Generate Escape Room Venue** | `name=None, city=None, rooms_count=None, status=None` | Generates an escape-room venue with rooms, capacity, prices, amenities and status. |
| **Generate Escape Room** | `venue=None, theme=None, difficulty=None, status=None` | Generates an escape room with theme, difficulty, capacity, duration, price and status. |
| **Generate Game Master** | `venue=None, name=None, experience_years=None, status=None` | Generates a game master profile with experience, skills, languages, shifts and rating. |
| **Generate Escape Room Booking** | `room=None, team_name=None, players_count=None, days_from_now=None, status=None` | Generates an escape-room booking with slot, team, players, price, add-ons, payment and status. |
| **Generate Escape Room Session** | `booking=None, game_master=None, status=None` | Generates a played escape-room session with outcome, time, hints, clues and status. |
| **Generate Escape Room Hint Log** | `session=None, hint_number=None, hints_count=None, status=None` | Generates a hint delivery log for an escape-room session. |
| **Generate Escape Room Review** | `room=None, team_name=None, rating=None` | Generates an escape-room review with ratings, comment, escape outcome, photos and response. |
| **Generate Escape Room Maintenance** | `room=None, days_from_now=None, status=None` | Generates an escape-room maintenance record with tasks, props, technician, downtime and status. |

### 24. Mortgages — `MortgageDataGenerator`

Lenders, borrowers, properties, applications, rate locks, appraisals, underwriting conditions, closing disclosures and payments.

**Import:** `Library    Libraries/Utilities/DataGenerators/Finance/MortgageDataGenerator.py`

**Example:**

```robot
    ${lender}=    Generate Mortgage Lender    lender_type=Bank
    ${borrower}=    Generate Mortgage Borrower    city=Riyadh
    ${application}=    Generate Mortgage Application    borrower=${borrower}    lender=${lender}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Mortgage Loan Types** | — | Returns supported mortgage loan types. |
| **Get Mortgage Property Types** | — | Returns supported mortgaged property types. |
| **Generate Mortgage Lender** | `name=None, lender_type=None, city=None, status=None` | Generates a mortgage lender with rates, fees, loan types, approval turnaround and status. |
| **Generate Mortgage Borrower** | `name=None, employment_type=None, city=None, status=None` | Generates a mortgage borrower with income, credit, obligations, savings and status. |
| **Generate Mortgage Property** | `property_type=None, city=None, price=None, status=None` | Generates a mortgaged property with type, area, valuation, occupancy and legal details. |
| **Generate Mortgage Application** | `borrower=None, property=None, lender=None, loan_type=None, status=None` | Generates a mortgage application with loan amount, LTV, DTI, rate, fees, dates and status. |
| **Generate Rate Lock** | `application=None, days=None, status=None` | Generates a mortgage rate-lock confirmation with rate, period, expiry, fee and status. |
| **Generate Property Appraisal** | `application=None, property=None, appraiser_name=None, status=None` | Generates a property appraisal with appraised value, comparables, condition and status. |
| **Generate Underwriting Condition** | `application=None, condition_type=None, status=None` | Generates a mortgage underwriting condition with requirement, due date, owner and status. |
| **Generate Closing Disclosure** | `application=None, status=None` | Generates a closing disclosure with loan terms, closing costs, credits, cash to close and status. |
| **Generate Mortgage Payment** | `application=None, status=None` | Generates a mortgage payment record with instalment, breakdown, balances and status. |

### 25. Car Rental — `CarRentalDataGenerator`

Rental locations, vehicles, reservations, agreements, inspections, damage reports and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/CarRentalDataGenerator.py`

**Example:**

```robot
    ${location}=    Generate Car Rental Location    city=Riyadh
    ${vehicle}=    Generate Rental Vehicle    category=SUV
    ${reservation}=    Generate Car Rental Reservation    vehicle=${vehicle}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Rental Car Categories** | — | Returns supported rental car categories. |
| **Get Car Rental Insurance Types** | — | Returns supported car-rental insurance coverage types. |
| **Generate Car Rental Location** | `name=None, city=None, location_type=None, status=None` | Generates a car-rental branch with location, hours, fleet, counters and status. |
| **Generate Rental Vehicle** | `location=None, category=None, make=None, model=None, status=None` | Generates a rental vehicle with plate, specs, mileage, pricing, insurance and status. |
| **Generate Car Rental Reservation** | `vehicle=None, customer_name=None, days=None, status=None` | Generates a rental reservation with pickup/dropoff, driver, insurance, extras and totals. |
| **Generate Car Rental Agreement** | `reservation=None, vehicle=None, start_days_ago=None, status=None` | Generates a rental agreement/contract with odometer, fuel, terms, totals and status. |
| **Generate Car Rental Inspection** | `agreement=None, vehicle=None, inspection_type=None, status=None` | Generates a pickup/return vehicle inspection with checklist, damages, fuel, odometer and photos. |
| **Generate Car Rental Damage Report** | `agreement=None, vehicle=None, damage_type=None, amount=None, status=None` | Generates a car-rental damage report with incident details, evidence, liability, charges and status. |
| **Generate Car Rental Invoice** | `agreement=None, discount_percent=None, status=None` | Generates a car-rental invoice with rental lines, extras, deposit, balance, VAT and payment. |

### 26. Animal Shelters — `AnimalShelterDataGenerator`

Shelters, animals, adoption applications, foster homes, veterinary exams, adoptions, donations and volunteer shifts.

**Import:** `Library    Libraries/Utilities/DataGenerators/Animals/AnimalShelterDataGenerator.py`

**Example:**

```robot
    ${shelter}=    Generate Animal Shelter    city=Riyadh
    ${animal}=    Generate Shelter Animal    shelter=${shelter}    species=Dog
    ${application}=    Generate Adoption Application    animal=${animal}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Shelter Animal Types** | — | Returns supported shelter animal types. |
| **Get Adoption Application Statuses** | — | Returns supported adoption application statuses. |
| **Generate Animal Shelter** | `name=None, city=None, capacity=None, status=None` | Generates an animal shelter with capacity, animals, services, facilities and status. |
| **Generate Shelter Animal** | `shelter=None, species=None, breed=None, status=None` | Generates a shelter animal with breed, age, health, temperament, microchip and status. |
| **Generate Adoption Application** | `animal=None, adopter_name=None, status=None` | Generates an adoption application with adopter details, home, experience, references and status. |
| **Generate Foster Home** | `animal=None, foster_name=None, status=None` | Generates a foster placement with foster parent, animal, dates, supplies, costs and status. |
| **Generate Shelter Veterinary Exam** | `animal=None, exam_type=None, status=None` | Generates a shelter vet exam with vitals, diagnosis, vaccines, treatment and status. |
| **Generate Adoption** | `application=None, animal=None, adopter_name=None, status=None` | Generates a completed adoption with animal, adopter, fees, contract, follow-up and status. |
| **Generate Shelter Donation** | `shelter=None, donor_name=None, amount=None, status=None` | Generates a shelter donation with donor, channel, purpose, receipt and status. |
| **Generate Animal Shelter Volunteer Shift** | `shelter=None, volunteer_name=None, days_from_now=None, status=None` | Generates a shelter volunteer shift with role, date, hours, tasks, hours logged and status. |

### 27. Physiotherapy — `PhysiotherapyDataGenerator`

Clinics, physiotherapists, patients, assessments, treatment plans, therapy sessions, home exercise programs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/PhysiotherapyDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Physiotherapy Clinic    city=Riyadh
    ${patient}=    Generate Physiotherapy Patient    condition=Knee pain
    ${plan}=    Generate Physiotherapy Treatment Plan    patient=${patient}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Physiotherapy Specialties** | — | Returns supported physiotherapy specialties. |
| **Get Physiotherapy Session Types** | — | Returns supported physiotherapy session types. |
| **Generate Physiotherapy Clinic** | `name=None, city=None, status=None` | Generates a physiotherapy clinic with specialties, therapists, equipment, hours and status. |
| **Generate Physiotherapist** | `clinic=None, name=None, specialty=None, status=None` | Generates a physiotherapist with specialty, license, certifications, schedule, rates and status. |
| **Generate Physiotherapy Patient** | `name=None, condition=None, city=None, status=None` | Generates a physiotherapy patient with condition, history, pain, insurance, referral and status. |
| **Generate Physiotherapy Assessment** | `patient=None, therapist=None, status=None` | Generates a physiotherapy initial assessment with pain, range of motion, strength, diagnosis and plan. |
| **Generate Physiotherapy Treatment Plan** | `assessment=None, patient=None, status=None` | Generates a physiotherapy treatment plan with goals, frequency, exercises, milestones and status. |
| **Generate Therapy Session** | `plan=None, patient=None, therapist=None, days_from_now=None, status=None` | Generates a physiotherapy session with date/time, modalities, exercises, progress, cost and status. |
| **Generate Home Exercise Program** | `plan=None, patient=None, status=None` | Generates a home exercise program with exercises, prescriptions, equipment and status. |
| **Generate Physiotherapy Invoice** | `patient=None, plan=None, discount_percent=None, status=None` | Generates a physiotherapy invoice with sessions, extras, discount, insurance, VAT and payment. |

### 28. Auto Repair — `AutoRepairDataGenerator`

Repair shops, customers, serviced vehicles, estimates, work orders, technicians, part orders, inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/AutoRepairDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Auto Repair Shop    city=Riyadh
    ${vehicle}=    Generate Serviced Vehicle    make=Toyota
    ${estimate}=    Generate Repair Estimate    vehicle=${vehicle}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Auto Repair Service Types** | — | Returns supported auto-repair service types. |
| **Get Auto Repair Part Categories** | — | Returns supported auto-parts categories. |
| **Generate Auto Repair Shop** | `name=None, city=None, status=None` | Generates an auto-repair shop with bays, services, technicians, certifications and status. |
| **Generate Repair Customer** | `name=None, city=None, customer_type=None, status=None` | Generates an auto-repair customer with contact, address, vehicles, payment terms and status. |
| **Generate Serviced Vehicle** | `customer=None, make=None, model=None, year=None, status=None` | Generates a customer vehicle for repair with plate, VIN, mileage, service history and status. |
| **Generate Repair Estimate** | `vehicle=None, service_type=None, status=None` | Generates a repair estimate with labor, parts, fluids, tax, authorization and status. |
| **Generate Repair Work Order** | `estimate=None, vehicle=None, days_from_now=None, status=None` | Generates a repair work order with schedule, assigned technician, labor, parts, status and totals. |
| **Generate Repair Technician** | `shop=None, name=None, specialty=None, status=None` | Generates an auto-repair technician with specialties, certifications, productivity, rates and status. |
| **Generate Repair Part Order** | `work_order=None, parts_count=None, status=None` | Generates a repair part order with parts, supplier, pricing, delivery, warranty and status. |
| **Generate Repair Inspection** | `vehicle=None, work_order=None, inspection_type=None, status=None` | Generates a vehicle inspection with check results, measurements, findings, recommendation and status. |
| **Generate Repair Invoice** | `work_order=None, discount_percent=None, status=None` | Generates a repair invoice with labor, parts, fees, discount, VAT, payment and status. |

### 29. Tea Houses — `TeaHouseDataGenerator`

Tea houses, menu items, brewing sessions, tasting flights, bookings, orders, workshops and subscriptions.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/TeaHouseDataGenerator.py`

**Example:**

```robot
    ${teahouse}=    Generate Tea House    city=Riyadh
    ${tea}=    Generate Tea Menu Item    tea_house=${teahouse}    category=Green Tea
    ${booking}=    Generate Tea House Booking    tea_house=${teahouse}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Tea House Tea Types** | — | Returns supported tea types. |
| **Get Tea House Menu Categories** | — | Returns supported tea-house menu categories. |
| **Generate Tea House** | `name=None, city=None, seats=None, status=None` | Generates a tea house with seating, menu, rooms, prices, events and status. |
| **Generate Tea Menu Item** | `tea_house=None, category=None, price=None, status=None` | Generates a tea-house menu item with type, origin, price, brewing guide, stock and status. |
| **Generate Tea Brewing Session** | `menu_item=None, method=None, status=None` | Generates a tea brewing session with vessel, water, leaf ratio, steeps and tasting notes. |
| **Generate Tea Tasting Flight** | `tea_house=None, teas_count=None, status=None` | Generates a tea tasting flight with tea lineup, serving order, price, notes and status. |
| **Generate Tea House Booking** | `tea_house=None, guests_count=None, days_from_now=None, status=None` | Generates a table reservation with date, time, party size, seating, deposit and status. |
| **Generate Tea House Order** | `tea_house=None, items_count=None, status=None` | Generates a tea-house order with items, tea options, extras, totals, VAT, tip and status. |
| **Generate Tea House Workshop** | `tea_house=None, days_from_now=None, status=None` | Generates a tea workshop with type, schedule, instructor, capacity, price and status. |
| **Generate Tea House Subscription** | `tea_house=None, customer_name=None, plan=None, status=None` | Generates a tea subscription with plan, duration, pricing, delivery, preferences and status. |

### 30. Swim Schools — `SwimSchoolDataGenerator`

Swim schools, instructors, students, classes, lesson bookings, assessments, progress reports and certificates.

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/SwimSchoolDataGenerator.py`

**Example:**

```robot
    ${school}=    Generate Swim School    city=Riyadh
    ${student}=    Generate Swim Student    age=8    level=Beginner
    ${booking}=    Generate Swim Lesson Booking    student=${student}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Swim Lesson Levels** | — | Returns supported swim lesson levels. |
| **Get Swim Lesson Types** | — | Returns supported swim lesson types. |
| **Generate Swim School** | `name=None, city=None, pools_count=None, status=None` | Generates a swim school with pools, programs, levels, instructors, facilities and status. |
| **Generate Swim Instructor** | `school=None, name=None, primary_level=None, status=None` | Generates a swim instructor with certifications, specialties, availability, rates and status. |
| **Generate Swim Student** | `name=None, age=None, level=None, school=None, status=None` | Generates a swim student with age, level, skills, medical notes, guardian and status. |
| **Generate Swim Class** | `school=None, instructor=None, level=None, days_from_now=None, status=None` | Generates a swim class with schedule, instructor, level, capacity, enrolled students and status. |
| **Generate Swim Lesson Booking** | `student=None, swim_class=None, days_from_now=None, status=None` | Generates a swim lesson booking with student, class, schedule, attendance, fee and status. |
| **Generate Swim Assessment** | `student=None, instructor=None, status=None` | Generates a swim assessment with skill scores, strengths, areas to improve, level recommendation and status. |
| **Generate Swim Progress Report** | `student=None, assessment=None, status=None` | Generates a swim progress report with achievements, attendance, skills, goals and status. |
| **Generate Swim Certificate** | `student=None, level=None, status=None` | Generates a swim level completion certificate with verification, dates, signatures and status. |

### 31. Pet Boarding — `PetBoardingDataGenerator`

Pet boarding facilities, customers, pets, stays, vaccination checks, invoices and report cards.

**Import:** `Library    Libraries/Utilities/DataGenerators/Animals/PetBoardingDataGenerator.py`

**Example:**

```robot
    ${facility}=    Generate Pet Boarding Facility    city=Riyadh
    ${pet}=    Generate Boarding Pet    facility=${facility}    pet_type=Dog
    ${stay}=    Generate Pet Boarding Stay    pet=${pet}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pet Boarding Pet Types** | — | Returns supported pet types for boarding. |
| **Get Pet Boarding Care Levels** | — | Returns supported pet-boarding care levels. |
| **Generate Pet Boarding Facility** | `name=None, city=None, capacity=None, status=None` | Generates a pet boarding facility with capacity, suites, services, cameras and status. |
| **Generate Boarding Customer** | `name=None, city=None, status=None` | Generates a pet-boarding customer with contact, emergency vet, pets and preferences. |
| **Generate Boarding Pet** | `facility=None, customer=None, pet_type=None, pet_name=None, status=None` | Generates a boarding pet with breed, size, temperament, vaccinations, feeding and status. |
| **Generate Pet Boarding Stay** | `pet=None, customer=None, facility=None, days_from_now=None, status=None` | Generates a boarding stay with dates, suite, care level, services, pricing, deposit and status. |
| **Generate Boarding Vaccination Check** | `pet=None, facility=None, status=None` | Generates a boarding vaccination/health check with required vaccines, statuses and clearance. |
| **Generate Pet Boarding Invoice** | `stay=None, discount_percent=None, status=None` | Generates a boarding invoice with lodging, services, discount, VAT, deposit and status. |
| **Generate Pet Boarding Report Card** | `stay=None, status=None` | Generates a daily boarding report card with eating, play, mood, photos, notes and status. |

### 32. Chocolate Shops — `ChocolateShopDataGenerator`

Chocolate shops, products, gift boxes, batches, orders, tastings, workshops and subscriptions.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/ChocolateShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Chocolate Shop    city=Riyadh
    ${product}=    Generate Chocolate Product    category=Truffles
    ${order}=    Generate Chocolate Order    items_count=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Chocolate Types** | — | Returns supported chocolate types. |
| **Get Chocolate Product Categories** | — | Returns supported chocolate product categories. |
| **Generate Chocolate Shop** | `name=None, city=None, status=None` | Generates a chocolate shop with location, production kitchen, products, tasting room and status. |
| **Generate Chocolate Product** | `shop=None, category=None, price=None, status=None` | Generates a chocolate product with type, origin, cocoa, fillings, allergens, pricing and status. |
| **Generate Chocolate Gift Box** | `shop=None, customer_name=None, box_size=None, status=None` | Generates a curated chocolate gift box with pieces, packaging, personalization and status. |
| **Generate Chocolate Batch** | `product=None, shop=None, status=None` | Generates a chocolate production batch with recipe, tempering, quantities, QC and status. |
| **Generate Chocolate Order** | `shop=None, customer_name=None, items_count=None, days_from_now=None, status=None` | Generates a chocolate shop order with products, gift options, delivery, VAT, payment and status. |
| **Generate Chocolate Tasting** | `shop=None, customer_name=None, chocolates_count=None, status=None` | Generates a chocolate tasting session with flights, tasting notes, ratings, price and status. |
| **Generate Chocolate Workshop** | `shop=None, days_from_now=None, status=None` | Generates a chocolate-making workshop with schedule, capacity, menu, pricing and status. |
| **Generate Chocolate Subscription** | `shop=None, customer_name=None, plan=None, status=None` | Generates a chocolate subscription with plan, frequency, preferences, delivery and status. |

### 33. Tailoring & Alterations — `TailoringDataGenerator`

Tailoring shops, tailors, customers, measurements, garment orders, fittings, alteration jobs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/TailoringDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Tailoring Shop    city=Riyadh
    ${customer}=    Generate Tailoring Customer    city=Riyadh
    ${order}=    Generate Garment Order    customer=${customer}    garment_type=Thobe
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Tailoring Garment Types** | — | Returns supported tailoring garment types. |
| **Get Tailoring Fabric Types** | — | Returns supported tailoring fabric types. |
| **Generate Tailoring Shop** | `name=None, city=None, status=None` | Generates a tailoring shop with tailors, machines, specialties, services, hours and status. |
| **Generate Tailor** | `shop=None, name=None, specialty=None, status=None` | Generates a tailor with specialties, experience, languages, rates, workload and status. |
| **Generate Tailoring Customer** | `name=None, city=None, status=None` | Generates a tailoring customer with contact, measurements profile, preferences and status. |
| **Generate Tailoring Measurement** | `customer=None, garment_type=None, tailor=None` | Generates a reusable measurement set for a customer garment. |
| **Generate Garment Order** | `customer=None, garment_type=None, days_from_now=None, status=None` | Generates a tailored garment order with fabric, style, measurements, pricing, due date and status. |
| **Generate Fitting Appointment** | `order=None, customer=None, days_from_now=None, status=None` | Generates a fitting appointment with date, room, tailor, notes, outcome and status. |
| **Generate Alteration Job** | `order=None, customer=None, days_from_now=None, status=None` | Generates an alteration job with items, adjustments, pricing, due date and status. |
| **Generate Tailoring Invoice** | `order=None, alteration=None, discount_percent=None, status=None` | Generates a tailoring invoice with order/alteration lines, deposit, discount, VAT and payment. |

### 34. Locksmith Services — `LocksmithDataGenerator`

Locksmith companies, technicians, customers, service calls, key copies, installations, lockouts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/LocksmithDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Locksmith Company    city=Riyadh
    ${customer}=    Generate Locksmith Customer    city=Riyadh
    ${call}=    Generate Locksmith Service Call    customer=${customer}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Locksmith Service Types** | — | Returns supported locksmith service types. |
| **Get Lock Types** | — | Returns supported lock types. |
| **Generate Locksmith Company** | `name=None, city=None, status=None` | Generates a locksmith company with coverage, fleet, licenses, service types and status. |
| **Generate Locksmith Technician** | `company=None, name=None, specialty=None, status=None` | Generates a locksmith technician with specialty, certifications, van, schedule, rates and status. |
| **Generate Locksmith Customer** | `name=None, city=None, property_type=None, status=None` | Generates a locksmith customer with contact, address, property, locks and status. |
| **Generate Locksmith Service Call** | `customer=None, company=None, service_type=None, urgency=None, status=None` | Generates a locksmith service call with location, diagnosis, technician, ETA, pricing and status. |
| **Generate Key Copy Order** | `customer=None, company=None, key_type=None, quantity=None, status=None` | Generates a key duplication order with key type, quantities, pricing, pickup and status. |
| **Generate Lock Installation Job** | `customer=None, company=None, lock_type=None, days_from_now=None, status=None` | Generates a lock installation/replacement job with work details, door specs, technician, cost and status. |
| **Generate Lockout Job** | `customer=None, company=None, property_type=None, urgency=None, status=None` | Generates a lockout assistance job with arrival, verification, opening method, damage, cost and status. |
| **Generate Locksmith Invoice** | `service_call=None, job=None, discount_percent=None, status=None` | Generates a locksmith invoice with callout, labor, parts, surcharge, VAT and payment. |

### 35. Archery Clubs — `ArcheryClubDataGenerator`

Archery clubs, coaches, members, ranges, classes, equipment rentals, scorecards and tournaments.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/ArcheryClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Archery Club    city=Riyadh
    ${member}=    Generate Archery Member    bow_type=Recurve
    ${scorecard}=    Generate Archery Scorecard    member=${member}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Archery Bow Types** | — | Returns supported archery bow types. |
| **Get Archery Class Levels** | — | Returns supported archery class levels. |
| **Generate Archery Club** | `name=None, city=None, status=None` | Generates an archery club with ranges, disciplines, coaches, facilities and status. |
| **Generate Archery Coach** | `club=None, name=None, specialty=None, status=None` | Generates an archery coach with certifications, specialties, rates, availability and status. |
| **Generate Archery Member** | `club=None, name=None, bow_type=None, status=None` | Generates an archery club member with bow type, level, membership, goals and status. |
| **Generate Archery Range** | `club=None, range_type=None, status=None` | Generates an archery range with distances, lanes, targets, lighting, safety and status. |
| **Generate Archery Class** | `club=None, coach=None, level=None, days_from_now=None, status=None` | Generates an archery class with schedule, level, coach, range, capacity, enrolled members and status. |
| **Generate Archery Equipment Rental** | `club=None, member=None, equipment_type=None, days=1, status=None` | Generates archery equipment rental with bow, arrows, deposit, fees, return condition and status. |
| **Generate Archery Scorecard** | `member=None, event=None, bow_type=None, status=None` | Generates an archery scorecard with round, distance, ends, arrow scores, total and status. |
| **Generate Archery Tournament** | `club=None, days_from_now=None, status=None` | Generates an archery tournament with format, categories, schedule, entries, fees, prizes and status. |

### 36. Food Banks — `FoodBankDataGenerator`

Food banks, donors, donations, inventory items, recipient households, distribution events, pickups and reports.

**Import:** `Library    Libraries/Utilities/DataGenerators/PublicServices/FoodBankDataGenerator.py`

**Example:**

```robot
    ${food_bank}=    Generate Food Bank    city=Riyadh
    ${donor}=    Generate Food Bank Donor    donor_type=Corporate
    ${donation}=    Generate Food Donation    donor=${donor}    food_category=Rice
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Food Bank Donation Types** | — | Returns supported food-bank donation types. |
| **Get Food Bank Food Categories** | — | Returns supported food-bank food and supply categories. |
| **Generate Food Bank** | `name=None, city=None, status=None` | Generates a food bank with storage, capacity, programs, fleet, partners and status. |
| **Generate Food Bank Donor** | `name=None, donor_type=None, city=None, status=None` | Generates a food-bank donor with type, contact, giving history, preferences and status. |
| **Generate Food Donation** | `donor=None, food_category=None, quantity=None, status=None` | Generates a food donation with items, quantities, intake inspection, storage, value and status. |
| **Generate Food Bank Inventory Item** | `food_bank=None, food_category=None, quantity=None, status=None` | Generates a food-bank inventory stock item with batch, location, expiry, reorder and status. |
| **Generate Food Bank Recipient Household** | `name=None, city=None, status=None` | Generates a recipient household with members, income, needs, verification, package and status. |
| **Generate Food Distribution Event** | `food_bank=None, city=None, days_from_now=None, status=None` | Generates a food distribution event with location, capacity, packages, volunteers, costs and status. |
| **Generate Food Bank Pickup** | `food_bank=None, source=None, source_type=None, days_from_now=None, status=None` | Generates a food rescue pickup with source, items, vehicle, crew, window, weight and status. |
| **Generate Food Bank Report** | `food_bank=None, period_days=None, report_date=None` | Generates a food-bank performance report with intake, distribution, recipients, costs and status. |

### 37. Title & Escrow — `TitleEscrowDataGenerator`

Title companies, escrow officers, title orders, search reports, liens, escrow accounts, closing settlements, policies and disbursements.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/TitleEscrowDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Title Company    city=Riyadh
    ${order}=    Generate Title Order    company=${company}    property_type=Villa
    ${settlement}=    Generate Closing Settlement    order=${order}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Title Policy Types** | — | Returns supported title policy/endorsement types. |
| **Get Title Search Types** | — | Returns supported title search types. |
| **Generate Title Company** | `name=None, city=None, status=None` | Generates a title and escrow company with licenses, services, staff, coverage and status. |
| **Generate Escrow Officer** | `company=None, name=None, specialty=None, status=None` | Generates an escrow officer with license, specialties, languages, closings and status. |
| **Generate Title Order** | `company=None, buyer_name=None, seller_name=None, property_type=None, status=None` | Generates a title order with property, parties, loan, fees, dates, escrow officer and status. |
| **Generate Title Search Report** | `order=None, search_type=None, status=None` | Generates a title search report with vesting deed, ownership, encumbrances, liens and status. |
| **Generate Lien Record** | `order=None, property_address=None, lien_type=None, status=None` | Generates a lien/encumbrance record with holder, amount, dates, payoff and release status. |
| **Generate Escrow Account** | `order=None, buyer_name=None, seller_name=None, status=None` | Generates an escrow account with opening deposit, receipts, disbursements, balance and status. |
| **Generate Closing Settlement** | `order=None, escrow=None, days_from_now=None, status=None` | Generates a closing settlement with closing date, payoffs, prorations, commissions, fees, fees due and status. |
| **Generate Title Policy** | `order=None, policy_type=None, status=None` | Generates a title insurance policy with effective date, coverage, premium, endorsements and status. |
| **Generate Disbursement Record** | `settlement=None, escrow=None, status=None` | Generates a closing disbursement record with bank/wire details, payees, amounts, confirmation and status. |

### 38. Dairy Farms — `DairyFarmDataGenerator`

Dairy farms, dairy cows, milking sessions, milk tank readings, feed rations, veterinary checks, pickups and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Agriculture/DairyFarmDataGenerator.py`

**Example:**

```robot
    ${farm}=    Generate Dairy Farm    city=Riyadh
    ${cow}=    Generate Dairy Cow    breed=Holstein
    ${milking}=    Generate Milking Session    cow=${cow}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Dairy Cattle Breeds** | — | Returns supported dairy cattle breeds. |
| **Get Dairy Product Types** | — | Returns supported dairy product types. |
| **Generate Dairy Farm** | `name=None, city=None, herd_size=None, status=None` | Generates a dairy farm with herd, milking parlour, tanks, licenses, production and status. |
| **Generate Dairy Cow** | `farm=None, breed=None, cow_name=None, status=None` | Generates a dairy cow with tag, breed, pedigree, milk yield, health, breeding and status. |
| **Generate Milking Session** | `cow=None, farm=None, milking_number=None, status=None` | Generates a milking session record with parlour, yield, fat/protein, SCC, duration and status. |
| **Generate Milk Tank Reading** | `farm=None, tank_number=None, status=None` | Generates a bulk milk tank reading with volume, temperature, quality tests, agitation and status. |
| **Generate Feed Ration** | `farm=None, group_name=None, status=None` | Generates a feed ration with ingredients, quantities, cost, nutrition values and status. |
| **Generate Dairy Vet Check** | `farm=None, cow=None, check_type=None, status=None` | Generates a dairy veterinary/health check record with findings, treatment, withdrawal and status. |
| **Generate Milk Pickup** | `farm=None, tank=None, days_from_now=None, status=None` | Generates a milk pickup with tank, volume, temperature, sample, route, driver, receipt and status. |
| **Generate Dairy Invoice** | `farm=None, processor=None, period_days=None, discount_percent=None, status=None` | Generates a dairy processor invoice with milk volumes, quality bonuses, deductions, VAT and status. |

### 39. Garden Centers — `GardenCenterDataGenerator`

Garden centers, plant products, customers, orders, care guides, workshops, greenhouse batches and deliveries.

**Import:** `Library    Libraries/Utilities/DataGenerators/Commerce/GardenCenterDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Garden Center    city=Riyadh
    ${plant}=    Generate Plant Product    category=Indoor Plants
    ${order}=    Generate Garden Center Order    center=${center}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Garden Center Plant Categories** | — | Returns supported garden-center product categories. |
| **Get Garden Center Plant Types** | — | Returns supported plant types. |
| **Generate Garden Center** | `name=None, city=None, status=None` | Generates a garden center with retail area, greenhouse, categories, services, staff and status. |
| **Generate Plant Product** | `center=None, category=None, pot_size=None, price=None, status=None` | Generates a plant or garden product with care requirements, size, stock, pricing and status. |
| **Generate Garden Center Customer** | `name=None, city=None, customer_type=None, status=None` | Generates a garden-center customer with contact, garden type, preferences, loyalty and status. |
| **Generate Garden Center Order** | `center=None, customer=None, items_count=None, days_from_now=None, status=None` | Generates a garden-center order with plants/items, delivery, VAT, payment and status. |
| **Generate Plant Care Guide** | `plant_product=None, status=None` | Generates a plant care guide with light, water, soil, fertilizer, pruning and troubleshooting. |
| **Generate Garden Workshop** | `center=None, days_from_now=None, status=None` | Generates a gardening workshop with schedule, instructor, capacity, materials, price and status. |
| **Generate Greenhouse Batch** | `center=None, plant_product=None, status=None` | Generates a greenhouse propagation batch with seeds/cuttings, quantities, germination, growth and status. |
| **Generate Garden Delivery** | `order=None, days_from_now=None, status=None` | Generates a plant delivery with route, driver, load, handling notes, fees, proof and status. |

### 40. VR Arcades — `VRArcadeDataGenerator`

VR arcades, stations, games, session bookings, session records, headset maintenance, memberships and tournaments.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/VRArcadeDataGenerator.py`

**Example:**

```robot
    ${arcade}=    Generate VR Arcade    city=Riyadh
    ${station}=    Generate VR Station    arcade=${arcade}
    ${booking}=    Generate VR Session Booking    station=${station}    game=${game}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get VR Arcade Game Genres** | — | Returns supported VR game genres. |
| **Get VR Headset Types** | — | Returns supported VR headset models. |
| **Generate VR Arcade** | `name=None, city=None, status=None` | Generates a VR arcade with stations, headsets, games, facilities, pricing and status. |
| **Generate VR Station** | `arcade=None, station_type=None, status=None` | Generates a VR station with headset, controllers, play area, games, sanitization and status. |
| **Generate VR Game** | `arcade=None, genre=None, status=None` | Generates a VR game with genre, players, duration, age rating, comfort, price and status. |
| **Generate VR Session Booking** | `station=None, game=None, players_count=None, days_from_now=None, status=None` | Generates a VR session booking with schedule, players, station, game, price, add-ons and status. |
| **Generate VR Session Record** | `booking=None, station=None, game=None, status=None` | Generates a completed/played VR session with scores, duration, comfort, hygiene and status. |
| **Generate VR Headset Maintenance** | `station=None, maintenance_type=None, status=None` | Generates a VR headset maintenance record with tasks, parts, technician, downtime and status. |
| **Generate VR Membership** | `arcade=None, member_name=None, tier=None, status=None` | Generates a VR arcade membership with tier, benefits, validity, usage, payments and status. |
| **Generate VR Tournament** | `arcade=None, game=None, days_from_now=None, status=None` | Generates a VR tournament with format, game, schedule, entries, prizes, rules and status. |

### 41. Law Firms — `LawFirmDataGenerator`

Law firms, attorneys, clients, legal matters, court hearings, legal documents, billable time entries and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Business/LawFirmDataGenerator.py`

**Example:**

```robot
    ${firm}=    Generate Law Firm    city=Riyadh
    ${attorney}=    Generate Attorney    practice_area=Corporate Law
    ${matter}=    Generate Law Firm Matter    client=${client}    attorney=${attorney}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Legal Practice Areas** | — | Returns supported legal practice areas. |
| **Get Court Types** | — | Returns supported court types. |
| **Generate Law Firm** | `name=None, city=None, status=None` | Generates a law firm with practice areas, attorneys, clients, offices, billing and status. |
| **Generate Attorney** | `firm=None, name=None, practice_area=None, status=None` | Generates an attorney/lawyer with practice areas, license, admissions, rates, caseload and status. |
| **Generate Law Client** | `name=None, client_type=None, city=None, status=None` | Generates a law-firm client with contacts, billing, engagement, preferences and status. |
| **Generate Law Firm Matter** | `client=None, attorney=None, practice_area=None, status=None` | Generates a legal matter with case details, court, parties, fees, dates, team and status. |
| **Generate Court Hearing** | `matter=None, attorney=None, days_from_now=None, status=None` | Generates a court hearing with date, court, judge, parties, purpose, outcome and status. |
| **Generate Legal Document** | `matter=None, document_type=None, status=None` | Generates a legal document with type, version, authorship, review, filing and status. |
| **Generate Billable Time Entry** | `matter=None, attorney=None, activity=None, status=None` | Generates a billable time entry with date, duration, rate, narrative, write-off and status. |
| **Generate Legal Invoice** | `matter=None, client=None, discount_percent=None, days_from_now=0, status=None` | Generates a legal invoice with time entries, expenses, fees, discount, VAT, retainer and status. |

### 42. Climbing Gyms — `ClimbingGymDataGenerator`

Climbing gyms, walls, routes, members, day passes, classes, gear rentals and competitions.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/ClimbingGymDataGenerator.py`

**Example:**

```robot
    ${gym}=    Generate Climbing Gym    city=Riyadh
    ${route}=    Generate Climbing Route    wall=${wall}    grade=V4
    ${booking}=    Generate Climbing Day Pass    gym=${gym}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Climbing Wall Types** | — | Returns supported climbing wall types. |
| **Get Climbing Route Grades** | — | Returns supported climbing route grades across bouldering and rope scales. |
| **Generate Climbing Gym** | `name=None, city=None, status=None` | Generates a climbing gym with walls, facilities, membership pricing, classes and status. |
| **Generate Climbing Wall** | `gym=None, wall_type=None, status=None` | Generates a climbing wall with type, surface, routes, overhang, safety and status. |
| **Generate Climbing Route** | `wall=None, grade=None, status=None` | Generates a climbing route/boulder with grade, color, setter, holds, attempts, rating and status. |
| **Generate Climbing Member** | `gym=None, name=None, membership_type=None, status=None` | Generates a climbing gym member with tier, visits, climbing interests, gear and status. |
| **Generate Climbing Day Pass** | `gym=None, visitor_name=None, visit_date=None, status=None` | Generates a climbing day pass with visitor, pass type, price, addons, rules and status. |
| **Generate Climbing Class** | `gym=None, instructor=None, level=None, days_from_now=None, status=None` | Generates a climbing class with level, coach, schedule, capacity, enrolled members and status. |
| **Generate Climbing Gear Rental** | `gym=None, member=None, gear_type=None, days=1, status=None` | Generates climbing gear rental with items, size, condition, deposit, fees and status. |
| **Generate Climbing Competition** | `gym=None, days_from_now=None, status=None` | Generates a climbing competition with format, categories, schedule, entries, prizes and status. |

### 43. Barbershops — `BarbershopDataGenerator`

Barbershops, barbers, chairs, customers, appointments, haircut records, memberships and product sales.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/BarbershopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Barbershop    city=Riyadh
    ${barber}=    Generate Barber    shop=${shop}
    ${appointment}=    Generate Barber Appointment    customer=${customer}    barber=${barber}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Barbershop Services** | — | Returns supported barbershop services. |
| **Get Haircut Styles** | — | Returns supported haircut styles. |
| **Generate Barbershop** | `name=None, city=None, status=None` | Generates a barbershop with chairs, barbers, services, prices, amenities and status. |
| **Generate Barber** | `shop=None, name=None, specialty=None, status=None` | Generates a barber with specialties, certifications, chair, schedule, rates and status. |
| **Generate Barbershop Chair** | `shop=None, chair_type=None, status=None` | Generates a barbershop chair/station with equipment, occupancy, schedule, revenue and status. |
| **Generate Barbershop Customer** | `name=None, city=None, status=None` | Generates a barbershop customer with preferences, hair profile, history, loyalty and status. |
| **Generate Barber Appointment** | `customer=None, barber=None, shop=None, days_from_now=None, status=None` | Generates a barber appointment with schedule, chair, services, price, payment and status. |
| **Generate Haircut Record** | `appointment=None, customer=None, barber=None, status=None` | Generates a completed haircut record with style, techniques, products, satisfaction and status. |
| **Generate Barbershop Membership** | `customer=None, shop=None, tier=None, status=None` | Generates a barber-shop membership with tier, price, benefits, usage, dates and status. |
| **Generate Barber Product Sale** | `customer=None, shop=None, items_count=None, status=None` | Generates a barbershop retail product sale with items, totals, payment and status. |

### 44. Courier & Parcel Delivery — `CourierDataGenerator`

Courier companies, couriers, parcels, bookings, pickups, tracking events, delivery attempts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/CourierDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Courier Company    city=Riyadh
    ${parcel}=    Generate Parcel    size_category=Small
    ${tracking}=    Generate Parcel Tracking Event    parcel=${parcel}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Courier Service Types** | — | Returns supported courier service types. |
| **Get Parcel Size Categories** | — | Returns supported parcel size categories. |
| **Generate Courier Company** | `name=None, city=None, status=None` | Generates a courier company with fleet, hubs, services, coverage, pricing and status. |
| **Generate Courier** | `company=None, name=None, vehicle_type=None, status=None` | Generates a courier with vehicle, zone, capacity, performance, documents and status. |
| **Generate Parcel** | `sender_name=None, recipient_name=None, city=None, size_category=None, status=None` | Generates a parcel with sender/recipient, dimensions, weight, contents, value, COD and status. |
| **Generate Parcel Booking** | `parcel=None, company=None, service_type=None, days_from_now=None, status=None` | Generates a parcel booking with service, pickup/delivery schedule, charges, payment and status. |
| **Generate Parcel Pickup** | `booking=None, parcel=None, courier=None, status=None` | Generates a pickup record with courier, time window, parcels collected, weight and status. |
| **Generate Parcel Tracking Event** | `parcel=None, event=None, status=None` | Generates a parcel tracking event with location, hub, courier, timestamp, details and status. |
| **Generate Courier Delivery Attempt** | `parcel=None, courier=None, outcome=None, status=None` | Generates a delivery attempt with outcome, timestamp, proof, reschedule and status. |
| **Generate Courier Invoice** | `company=None, parcel=None, bookings_count=None, discount_percent=None, status=None` | Generates a courier invoice with shipment lines, surcharges, COD fees, VAT, payment and status. |

### 45. Comedy Clubs — `ComedyClubDataGenerator`

Comedy clubs, comedians, shows, lineup slots, tables, ticket bookings, drink orders and reviews.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ComedyClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Comedy Club    city=Riyadh
    ${comedian}=    Generate Comedian    style=Stand-Up
    ${show}=    Generate Comedy Show    club=${club}    host=${comedian}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Comedy Club Event Types** | — | Returns supported comedy-club show/event types. |
| **Get Comedy Styles** | — | Returns supported comedy styles. |
| **Generate Comedy Club** | `name=None, city=None, status=None` | Generates a comedy club with capacity, stage, show schedule, food/drink, pricing and status. |
| **Generate Comedian** | `club=None, stage_name=None, style=None, status=None` | Generates a comedian profile with style, language, credits, fees, ratings and status. |
| **Generate Comedy Show** | `club=None, host=None, show_type=None, days_from_now=None, status=None` | Generates a comedy show with date, lineup, host, ticket tiers, capacity, pricing and status. |
| **Generate Comedy Lineup Slot** | `show=None, comedian=None, slot_order=None, status=None` | Generates a lineup slot with slot order, set length, payment, recording and status. |
| **Generate Comedy Club Table** | `club=None, table_type=None, status=None` | Generates a comedy club table with location, seats, minimum spend, reservation and status. |
| **Generate Comedy Ticket Booking** | `show=None, table=None, customer_name=None, seats_count=None, status=None` | Generates a comedy ticket booking with seats, table, pricing, fees, VAT, payment and status. |
| **Generate Comedy Drink Order** | `booking=None, waiter_name=None, items_count=None, status=None` | Generates a comedy club drink/food order with items, minimum spend tracking, total, tip and status. |
| **Generate Comedy Club Review** | `show=None, club=None, comedian=None, rating=None` | Generates a comedy club review with ratings, comment, recommendation, response and status. |

### 46. Funeral Homes — `FuneralHomeDataGenerator`

Funeral homes, staff, deceased records, service packages, arrangements, visitations, obituaries, casket inventory and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/FuneralHomeDataGenerator.py`

**Example:**

```robot
    ${home}=    Generate Funeral Home    city=Riyadh
    ${deceased}=    Generate Deceased Record    death_date=2026-01-10
    ${arrangement}=    Generate Funeral Arrangement    home=${home}    deceased=${deceased}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Funeral Service Types** | — | Returns supported funeral service types. |
| **Get Funeral Home Staff Roles** | — | Returns supported funeral home staff roles. |
| **Generate Funeral Home** | `name=None, city=None, status=None` | Generates a funeral home with facilities, services, staff, pricing and status. |
| **Generate Funeral Staff** | `home=None, name=None, role=None, status=None` | Generates funeral home staff with role, license, certifications, shifts and status. |
| **Generate Deceased Record** | `name=None, religion=None, death_date=None, city=None` | Generates a deceased person record with personal details, death cause, religion and preferences. |
| **Generate Funeral Service Package** | `home=None, service_type=None, status=None` | Generates a funeral service package with inclusions, pricing, exclusions and status. |
| **Generate Funeral Arrangement** | `home=None, deceased=None, service_type=None, days_from_now=None, status=None` | Generates a funeral arrangement with service schedule, venue, attendees, costs, payment and status. |
| **Generate Visitation Record** | `arrangement=None, visitor_name=None, relationship=None` | Generates a visitation guestbook record with guest details, relationship, donations and tribute. |
| **Generate Obituary** | `deceased=None, arrangement=None` | Generates an obituary with biography, survivor information, service details, tribute and publication status. |
| **Generate Casket Inventory** | `home=None, casket_type=None, status=None` | Generates a casket inventory item with material, size, finish, stock, cost, price and status. |
| **Generate Funeral Invoice** | `arrangement=None, home=None, discount_percent=None, status=None` | Generates a funeral invoice with service lines, extras, discount, VAT, insurance and status. |

### 47. Pawn Shops — `PawnShopDataGenerator`

Pawn shops, customers, pawn items, loans, loan payments, renewals, buybacks, forfeited items and item sales.

**Import:** `Library    Libraries/Utilities/DataGenerators/Commerce/PawnShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Pawn Shop    city=Riyadh
    ${item}=    Generate Pawn Item    category=Gold
    ${loan}=    Generate Pawn Loan    item=${item}    customer=${customer}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pawn Item Categories** | — | Returns supported pawn item categories. |
| **Get Pawn Loan Statuses** | — | Returns supported pawn loan statuses. |
| **Generate Pawn Shop** | `name=None, city=None, status=None` | Generates a pawn shop with licenses, counters, vaults, services, rates and status. |
| **Generate Pawn Shop Customer** | `name=None, city=None, status=None` | Generates a pawn shop customer with KYC, risk rating, loan history, preferences and status. |
| **Generate Pawn Item** | `customer=None, category=None, condition=None, status=None` | Generates a pawnable item with description, brand, valuation, identifiers, photos and status. |
| **Generate Pawn Loan** | `item=None, customer=None, shop=None, loan_amount=None, days_from_now=None, status=None` | Generates a pawn loan with principal, interest, due date, collateral, LTV, payment and status. |
| **Generate Pawn Loan Payment** | `loan=None, amount=None, payment_type=None, status=None` | Generates a pawn loan payment/renewal transaction with principal/interest split, receipt and status. |
| **Generate Pawn Renewal** | `loan=None, extension_days=None, status=None` | Generates a pawn loan renewal with extension, fees, accrued interest, new maturity and status. |
| **Generate Pawn Buyback** | `item=None, customer=None, status=None` | Generates an item buyback by a pawn shop with offer, payout, margin, resale and status. |
| **Generate Forfeited Item** | `loan=None, item=None, status=None` | Generates a forfeited pawn item record with notice dates, disposition, valuation and status. |
| **Generate Pawn Item Sale** | `item=None, shop=None, buyer_name=None, status=None` | Generates a pawn item sale with pricing, discount, tax, payment, warranty and status. |

### 48. Truck Stops — `TruckStopDataGenerator`

Truck stops, drivers, trucks, fuel transactions, parking reservations, showers, repair orders, inspections and fleet fuel invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/TruckStopDataGenerator.py`

**Example:**

```robot
    ${stop}=    Generate Truck Stop    city=Riyadh
    ${driver}=    Generate Truck Driver    carrier_name=SpeedCargo
    ${fuel}=    Generate Truck Stop Fuel Transaction    stop=${stop}    driver=${driver}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Truck Fuel Types** | — | Returns supported fuel types for truck stops. |
| **Get Truck Stop Service Types** | — | Returns supported repair/service items at truck stops. |
| **Generate Truck Stop** | `name=None, city=None, status=None` | Generates a truck stop with fuel lanes, parking, amenities, services, prices and status. |
| **Generate Truck Driver** | `stop=None, name=None, status=None` | Generates a truck driver with license, carrier, truck, hours of service, status and preferences. |
| **Generate Truck** | `carrier=None, truck_type=None, status=None` | Generates a truck with specs, identifiers, odometer, fuel, maintenance, compliance and status. |
| **Generate Truck Stop Fuel Transaction** | `stop=None, driver=None, fuel_type=None, liters=None, status=None` | Generates a fuel transaction with lane, pump, liters, price, fleet card, totals and status. |
| **Generate Truck Parking Reservation** | `stop=None, driver=None, days_from_now=None, status=None` | Generates a parking reservation with spot, vehicle, dates, services, price, payment and status. |
| **Generate Truck Shower** | `stop=None, driver=None, package=None, status=None` | Generates a shower purchase/usage record with room, package, fee, cleanliness, credits and status. |
| **Generate Truck Repair Order** | `stop=None, driver=None, truck=None, status=None` | Generates a truck repair order with symptoms, diagnosis, parts, labor, costs, approval and status. |
| **Generate Truck Inspection** | `truck=None, driver=None, inspection_type=None, status=None` | Generates a truck/DOT inspection with checklist items, defects, score, result and status. |
| **Generate Fleet Fuel Invoice** | `carrier=None, transactions_count=None, status=None` | Generates a fleet fuel invoice with fuel lines, discounts, VAT, totals, payment and status. |

### 49. Towing Services — `TowingServiceDataGenerator`

Towing companies, tow trucks, drivers, towing requests, dispatches, roadside assistance calls, impound records and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/TowingServiceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Towing Company    city=Riyadh
    ${truck}=    Generate Tow Truck    company=${company}    truck_class=Flatbed
    ${request}=    Generate Towing Request    company=${company}    vehicle_make=Toyota
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Towing Service Types** | — | Returns supported towing and roadside service types. |
| **Get Towing Vehicle Types** | — | Returns supported vehicle types served by towing companies. |
| **Generate Towing Company** | `name=None, city=None, status=None` | Generates a towing company with fleet, coverage, services, pricing and status. |
| **Generate Tow Truck** | `company=None, truck_class=None, status=None` | Generates a tow truck with class, equipment, capacity, driver, location and status. |
| **Generate Tow Truck Driver** | `company=None, name=None, status=None` | Generates a tow truck driver with license, certifications, shift, performance and status. |
| **Generate Towing Request** | `company=None, vehicle_make=None, vehicle_type=None, days_from_now=None, status=None` | Generates a customer towing request with vehicle, location, damage, service, pricing and status. |
| **Generate Towing Dispatch** | `request=None, truck=None, driver=None, status=None` | Generates a towing dispatch job with assignment, timestamps, response times, costs and status. |
| **Generate Roadside Assistance Call** | `company=None, driver=None, assistance_type=None, days_from_now=None, status=None` | Generates a roadside assistance call with incident, location, service time, pricing and status. |
| **Generate Vehicle Impound Record** | `company=None, request=None, status=None` | Generates an impounded vehicle record with reason, lot location, fees, release and status. |
| **Generate Towing Invoice** | `company=None, request=None, dispatch=None, discount_percent=None, status=None` | Generates a towing invoice with hook, distance, waiting, extras, VAT, payment and status. |

### 50. Nail Salons — `NailSalonDataGenerator`

Nail salons, technicians, customers, appointments, nail art designs, service records, memberships and product sales.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/NailSalonDataGenerator.py`

**Example:**

```robot
    ${salon}=    Generate Nail Salon    city=Riyadh
    ${tech}=    Generate Nail Technician    salon=${salon}
    ${appointment}=    Generate Nail Salon Appointment    salon=${salon}    technician=${tech}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Nail Salon Services** | — | Returns supported nail salon services. |
| **Get Nail Art Styles** | — | Returns supported nail art design styles. |
| **Generate Nail Salon** | `name=None, city=None, status=None` | Generates a nail salon with stations, services, pricing, amenities and status. |
| **Generate Nail Technician** | `salon=None, name=None, specialty=None, status=None` | Generates a nail technician with specialties, certifications, schedule, rates and status. |
| **Generate Nail Salon Customer** | `name=None, city=None, status=None` | Generates a nail salon customer with preferences, nail profile, history, loyalty and status. |
| **Generate Nail Salon Appointment** | `salon=None, customer=None, technician=None, services_count=None, days_from_now=None, status=None` | Generates a nail salon appointment with services, schedule, technician, pricing, payment and status. |
| **Generate Nail Art Design** | `salon=None, technician=None, style=None, status=None` | Generates a nail art design reference with style, colors, finish, difficulty, pricing and status. |
| **Generate Nail Service Record** | `appointment=None, technician=None, customer=None, status=None` | Generates a completed nail service record with technical details, products, aftercare, rating and status. |
| **Generate Nail Salon Membership** | `salon=None, customer=None, tier=None, status=None` | Generates a nail salon membership with tier, price, benefits, usage, dates, payments and status. |
| **Generate Nail Product Sale** | `salon=None, customer=None, items_count=None, status=None` | Generates a nail product sale with items, totals, discount, VAT, payment and status. |

### 51. Pet Grooming — `PetGroomingDataGenerator`

Pet grooming salons, groomers, pets, packages, appointments, grooming records, memberships and product sales.

**Import:** `Library    Libraries/Utilities/DataGenerators/Animals/PetGroomingDataGenerator.py`

**Example:**

```robot
    ${salon}=    Generate Pet Grooming Salon    city=Riyadh
    ${groomer}=    Generate Pet Groomer    salon=${salon}
    ${appointment}=    Generate Pet Grooming Appointment    salon=${salon}    groomer=${groomer}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pet Grooming Packages** | — | Returns supported pet grooming package names. |
| **Get Pet Grooming Breed Types** | — | Returns supported dog and cat breed names for grooming records. |
| **Generate Pet Grooming Salon** | `name=None, city=None, status=None` | Generates a pet grooming salon with stations, services, packages, pricing, amenities and status. |
| **Generate Pet Groomer** | `salon=None, name=None, specialty=None, status=None` | Generates a pet groomer with specialties, certifications, table, schedule, ratings and status. |
| **Generate Grooming Pet** | `owner_name=None, pet_type=None, breed=None, status=None` | Generates a pet profile for grooming with breed, coat, temperament, medical notes and status. |
| **Generate Pet Grooming Package** | `salon=None, package_name=None, pet_type=None, status=None` | Generates a grooming package with services, pricing by size, duration, inclusions and status. |
| **Generate Pet Grooming Appointment** | `salon=None, pet=None, groomer=None, package_name=None, days_from_now=None, status=None` | Generates a pet grooming appointment with schedule, services, groomer, pricing, payment and status. |
| **Generate Pet Grooming Record** | `appointment=None, groomer=None, pet=None, status=None` | Generates a completed grooming record with coat condition, services, products, behavior, photos and status. |
| **Generate Pet Grooming Membership** | `salon=None, pet=None, tier=None, status=None` | Generates a pet grooming membership with tier, price, benefits, usage, dates, payments and status. |
| **Generate Pet Grooming Product Sale** | `salon=None, pet=None, items_count=None, status=None` | Generates a pet grooming retail product sale with items, totals, payment and status. |

### 52. Tutoring Centers — `TutoringCenterDataGenerator`

Tutoring centers, tutors, students, packages, sessions, progress reports, attendance records and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/TutoringCenterDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Tutoring Center    city=Riyadh
    ${tutor}=    Generate Tutor    subject=Mathematics
    ${session}=    Generate Tutoring Session    center=${center}    tutor=${tutor}    student=${student}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Tutoring Subjects** | — | Returns supported tutoring subjects. |
| **Get Tutoring Session Formats** | — | Returns supported tutoring session formats. |
| **Generate Tutoring Center** | `name=None, city=None, status=None` | Generates a tutoring center with classrooms, tutors, subjects, programs, pricing and status. |
| **Generate Tutor** | `center=None, name=None, subject=None, status=None` | Generates a tutor with subjects, qualifications, rates, schedule, ratings and status. |
| **Generate Tutoring Student** | `name=None, grade_level=None, city=None, status=None` | Generates a tutoring student with grade, school, subjects, goals, enrollment, billing and status. |
| **Generate Tutoring Package** | `center=None, package_type=None, subject=None, status=None` | Generates a tutoring package with sessions, hours, pricing, validity, inclusions and status. |
| **Generate Tutoring Session** | `center=None, tutor=None, student=None, subject=None, days_from_now=None, status=None` | Generates a tutoring session with schedule, format, attendance, topics, homework, pricing and status. |
| **Generate Tutoring Progress Report** | `student=None, tutor=None, center=None, subject=None, report_date=None` | Generates a tutoring progress report with scores, skills, strengths, focus areas, comments and status. |
| **Generate Tutoring Attendance Record** | `session=None, student=None, tutor=None` | Generates an attendance record for a tutoring session with check-in/out, status and notes. |
| **Generate Tutoring Invoice** | `center=None, student=None, sessions_count=None, discount_percent=None, status=None` | Generates a tutoring invoice with session lines, package discounts, VAT, payment and status. |

### 53. Elder Care — `ElderCareDataGenerator`

Elder care facilities, caregivers, residents, care plans, visits, medication administration records, activities and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/ElderCareDataGenerator.py`

**Example:**

```robot
    ${facility}=    Generate Elder Care Facility    city=Riyadh
    ${resident}=    Generate Elder Care Resident    facility=${facility}    care_level=Assisted Living
    ${plan}=    Generate Elder Care Plan    resident=${resident}    caregiver=${caregiver}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Elder Care Services** | — | Returns supported elder care services. |
| **Get Elder Care Room Types** | — | Returns supported elder care accommodation room types. |
| **Generate Elder Care Facility** | `name=None, city=None, status=None` | Generates an elder care facility with capacity, staff, services, safety, pricing and status. |
| **Generate Caregiver** | `facility=None, name=None, role=None, status=None` | Generates an elder care caregiver with role, certifications, shift, training, ratings and status. |
| **Generate Elder Care Resident** | `facility=None, caregiver=None, name=None, care_level=None, status=None` | Generates an elder care resident with personal details, medical profile, room, contacts, billing and status. |
| **Generate Elder Care Plan** | `resident=None, caregiver=None, facility=None, review_days=None` | Generates a person-centered elder care plan with goals, interventions, schedule, review dates and status. |
| **Generate Elder Care Visit** | `resident=None, caregiver=None, visit_type=None, days_from_now=None, status=None` | Generates an elder care visit with schedule, vitals, observations, interventions, family contact and status. |
| **Generate Medication Administration Record** | `resident=None, caregiver=None, medication_name=None, status=None` | Generates a medication administration record with dose, route, schedule, administration outcome and status. |
| **Generate Elder Care Activity** | `facility=None, resident=None, caregiver=None, activity_name=None, days_from_now=None, status=None` | Generates an elder care activity session with schedule, participation, resident engagement and status. |
| **Generate Elder Care Invoice** | `facility=None, resident=None, month_offset=None, discount_percent=None, status=None` | Generates an elder care monthly invoice with room, care, services, extras, VAT, insurance and status. |

### 54. Car Detailing — `CarDetailingDataGenerator`

Car detailing studios, detailers, vehicles, packages, appointments, detailing records, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/CarDetailingDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Car Detailing Studio    city=Riyadh
    ${vehicle}=    Generate Detailing Vehicle    vehicle_type=SUV
    ${appointment}=    Generate Car Detailing Appointment    studio=${studio}    vehicle=${vehicle}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Car Detailing Services** | — | Returns supported car detailing services. |
| **Get Car Detailing Packages** | — | Returns supported car detailing package names. |
| **Generate Car Detailing Studio** | `name=None, city=None, status=None` | Generates a car detailing studio with bays, services, packages, equipment, pricing and status. |
| **Generate Car Detailer** | `studio=None, name=None, specialty=None, status=None` | Generates a car detailer with specialties, certifications, equipment skills, schedule and status. |
| **Generate Detailing Vehicle** | `owner_name=None, vehicle_type=None, status=None` | Generates a detailing vehicle with make, model, paint/interior condition, history and status. |
| **Generate Car Detailing Package** | `studio=None, package_name=None, vehicle_type=None, status=None` | Generates a car detailing package with included services, duration, pricing by vehicle size and status. |
| **Generate Car Detailing Appointment** | `studio=None, vehicle=None, detailer=None, package_name=None, days_from_now=None, status=None` | Generates a car detailing appointment with schedule, package, services, pricing, payment and status. |
| **Generate Car Detailing Record** | `appointment=None, detailer=None, vehicle=None, status=None` | Generates a completed detailing record with steps, products, condition change, quality checks and status. |
| **Generate Car Detailing Membership** | `studio=None, vehicle=None, owner_name=None, tier=None, status=None` | Generates a car detailing membership with tier, price, benefits, usage, dates, payment and status. |
| **Generate Car Detailing Invoice** | `studio=None, appointment=None, vehicle=None, discount_percent=None, status=None` | Generates a car detailing invoice with package, services, addons, discount, VAT, payment and status. |

### 55. Bowling Alleys — `BowlingAlleyDataGenerator`

Bowling alleys, lanes, bowlers, reservations, games, leagues, shoe rentals and pro shop sales.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BowlingAlleyDataGenerator.py`

**Example:**

```robot
    ${alley}=    Generate Bowling Alley    city=Riyadh
    ${lane}=    Generate Bowling Lane    alley=${alley}
    ${reservation}=    Generate Bowling Reservation    alley=${alley}    lane=${lane}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Bowling Alley Lane Types** | — | Returns supported bowling lane types. |
| **Get Bowling Ball Weights** | — | Returns supported bowling ball weight labels. |
| **Generate Bowling Alley** | `name=None, city=None, status=None` | Generates a bowling alley with lanes, pricing, amenities, leagues and status. |
| **Generate Bowling Lane** | `alley=None, lane_type=None, status=None` | Generates a bowling lane with oil pattern, pins, scoring, dimensions, conditions and status. |
| **Generate Bowler** | `name=None, city=None, status=None` | Generates a bowler profile with average, style, ball preferences, league history and status. |
| **Generate Bowling Reservation** | `alley=None, lane=None, bowler=None, days_from_now=None, status=None` | Generates a bowling reservation with lane, time, guests, shoes, package, pricing and status. |
| **Generate Bowling Game** | `bowler=None, lane=None, reservation=None, status=None` | Generates a completed bowling game with frames, strikes, spares, score, rating and context. |
| **Generate Bowling League** | `alley=None, league_format=None, status=None` | Generates a bowling league with teams, schedule, format, fees, standings and status. |
| **Generate Bowling Shoe Rental** | `alley=None, bowler=None, shoe_size=None, status=None` | Generates a bowling shoe rental with size, condition, deposit, fee, return and status. |
| **Generate Bowling Pro Shop Sale** | `alley=None, bowler=None, items_count=None, status=None` | Generates a bowling pro shop sale with items, drilling service, totals, payment and status. |

### 56. Trampoline Parks — `TrampolineParkDataGenerator`

Trampoline parks, zones, jumpers, session bookings, safety waivers, party bookings, memberships and incidents.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/TrampolineParkDataGenerator.py`

**Example:**

```robot
    ${park}=    Generate Trampoline Park    city=Riyadh
    ${zone}=    Generate Trampoline Zone    park=${park}
    ${booking}=    Generate Trampoline Session Booking    park=${park}    jumper=${jumper}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Trampoline Park Activities** | — | Returns supported trampoline park activities. |
| **Get Trampoline Park Zones** | — | Returns supported trampoline park zone types. |
| **Generate Trampoline Park** | `name=None, city=None, status=None` | Generates a trampoline park with zones, activities, pricing, safety features, capacity and status. |
| **Generate Trampoline Zone** | `park=None, zone_type=None, status=None` | Generates a trampoline park zone with capacity, equipment, rules, supervision and status. |
| **Generate Jumper** | `name=None, jumper_type=None, city=None, status=None` | Generates a trampoline park jumper with age, contact, waiver, sock size, visit history and status. |
| **Generate Trampoline Session Booking** | `park=None, jumper=None, session_type=None, days_from_now=None, status=None` | Generates a trampoline session booking with session, guests, socks, pricing, payment and status. |
| **Generate Trampoline Safety Waiver** | `park=None, jumper=None, status=None` | Generates a trampoline park safety waiver with signer, rules, medical disclosures, signature and status. |
| **Generate Trampoline Party Booking** | `park=None, host_name=None, days_from_now=None, status=None` | Generates a trampoline birthday party booking with guests, room, food, timing, pricing and status. |
| **Generate Trampoline Membership** | `park=None, jumper=None, tier=None, status=None` | Generates a trampoline park membership with tier, price, benefits, usage, dates and status. |
| **Generate Trampoline Park Incident** | `park=None, jumper=None, incident_type=None, status=None` | Generates a trampoline park incident report with zone, injury, care, notifications, witnesses and status. |

### 57. Go-Karting — `GoKartingDataGenerator`

Go-karting tracks, karts, drivers, session bookings, races, lap records, maintenance records and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/GoKartingDataGenerator.py`

**Example:**

```robot
    ${track}=    Generate Go Karting Track    city=Riyadh
    ${kart}=    Generate Go Kart    track=${track}
    ${session}=    Generate Go Karting Session Booking    track=${track}    kart=${kart}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Go Karting Session Types** | — | Returns supported go-karting session types. |
| **Get Go Karting Kart Classes** | — | Returns supported go-kart classes. |
| **Generate Go Karting Track** | `name=None, city=None, status=None` | Generates a go-karting track with layout, karts, safety, pricing, facilities and status. |
| **Generate Go Kart** | `track=None, kart_class=None, status=None` | Generates a go-kart with class, engine, specs, telemetry, condition, maintenance and status. |
| **Generate Go Kart Driver** | `name=None, driver_level=None, city=None, status=None` | Generates a go-kart driver with license, experience, stats, preferences, contacts and status. |
| **Generate Go Karting Session Booking** | `track=None, driver=None, kart=None, session_type=None, days_from_now=None, status=None` | Generates a go-karting session booking with schedule, drivers, karts, gear, pricing, payment and status. |
| **Generate Go Kart Race** | `track=None, session=None, race_type=None, status=None` | Generates a go-kart race with schedule, heats, drivers, results, podium, penalties and status. |
| **Generate Go Kart Lap Record** | `track=None, driver=None, kart=None, session=None` | Generates a lap timing record with lap time, sector times, position, conditions and telemetry. |
| **Generate Go Kart Maintenance Record** | `kart=None, track=None, maintenance_type=None, status=None` | Generates a go-kart maintenance record with tasks, parts, labor, downtime, technician and status. |
| **Generate Go Karting Invoice** | `track=None, booking=None, discount_percent=None, status=None` | Generates a go-karting invoice with session, gear, race, discount, VAT, payment and status. |

### 58. Karaoke Bars — `KaraokeBarDataGenerator`

Karaoke bars, rooms, customers, session bookings, song requests, drink orders, memberships and reviews.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/KaraokeBarDataGenerator.py`

**Example:**

```robot
    ${bar}=    Generate Karaoke Bar    city=Riyadh
    ${room}=    Generate Karaoke Room    bar=${bar}
    ${session}=    Generate Karaoke Session Booking    bar=${bar}    room=${room}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Karaoke Song Genres** | — | Returns supported karaoke song genres. |
| **Get Karaoke Room Types** | — | Returns supported karaoke room types. |
| **Generate Karaoke Bar** | `name=None, city=None, status=None` | Generates a karaoke bar with rooms, stages, equipment, song catalog, pricing and status. |
| **Generate Karaoke Room** | `bar=None, room_type=None, status=None` | Generates a karaoke room with capacity, equipment, rates, theme, features and status. |
| **Generate Karaoke Customer** | `name=None, city=None, status=None` | Generates a karaoke customer with preferences, favorite songs, visits, membership and status. |
| **Generate Karaoke Session Booking** | `bar=None, room=None, customer=None, session_type=None, days_from_now=None, status=None` | Generates a karaoke session booking with room, time, guests, package, pricing, payment and status. |
| **Generate Karaoke Song Request** | `booking=None, room=None, singer_name=None, song_title=None, status=None` | Generates a karaoke song request with order, song details, singer, votes, playback and status. |
| **Generate Karaoke Drink Order** | `booking=None, waiter_name=None, items_count=None, status=None` | Generates a karaoke bar drink/food order with items, totals, service, payment and status. |
| **Generate Karaoke Membership** | `bar=None, customer=None, tier=None, status=None` | Generates a karaoke bar membership with tier, price, benefits, usage, dates and status. |
| **Generate Karaoke Bar Review** | `booking=None, bar=None, rating=None` | Generates a karaoke bar review with ratings, comment, recommendation, response and status. |

### 59. Debt Collection — `DebtCollectionDataGenerator`

Collection agencies, collectors, debtors, debt accounts, collection calls, promises to pay, payment plans, settlements and receipts.

**Import:** `Library    Libraries/Utilities/DataGenerators/Finance/DebtCollectionDataGenerator.py`

**Example:**

```robot
    ${agency}=    Generate Collection Agency    city=Riyadh
    ${debtor}=    Generate Debtor    city=Riyadh
    ${account}=    Generate Debt Account    agency=${agency}    debtor=${debtor}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Debt Collection Account Statuses** | — | Returns supported debt collection account statuses. |
| **Get Debt Types** | — | Returns supported debt types. |
| **Generate Collection Agency** | `name=None, city=None, status=None` | Generates a collection agency with license, staff, services, performance metrics, pricing and status. |
| **Generate Debt Collector** | `agency=None, name=None, status=None` | Generates a debt collector with role, portfolio, certifications, performance metrics and status. |
| **Generate Debtor** | `name=None, city=None, status=None` | Generates a debtor profile with contact info, employment, income, risk indicators and status. |
| **Generate Debt Account** | `agency=None, debtor=None, collector=None, debt_type=None, status=None` | Generates a debt account with creditor, balances, aging, interest, contact history, priority and status. |
| **Generate Collection Call** | `account=None, collector=None, debtor=None, outcome=None, status=None` | Generates a collection call record with contact, duration, outcome, recording, compliance and status. |
| **Generate Promise To Pay** | `account=None, caller=None, amount=None, days_from_now=None, status=None` | Generates a promise-to-pay record with promised amount, date, channel, kept status and notes. |
| **Generate Debt Payment Plan** | `account=None, collector=None, installments_count=None, status=None` | Generates a debt payment plan with installments schedule, totals, approval, compliance and status. |
| **Generate Debt Settlement** | `account=None, collector=None, settlement_type=None, status=None` | Generates a debt settlement offer with original balance, settlement amount, approvals, payment and status. |
| **Generate Debt Collection Receipt** | `account=None, payment_amount=None, payment_method=None, status=None` | Generates a debt collection payment receipt with allocation, balance after, method, reference and status. |

### 60. Staffing Agencies — `StaffingAgencyDataGenerator`

Staffing agencies, recruiters, candidates, job orders, placements, timesheets, contracts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Business/StaffingAgencyDataGenerator.py`

**Example:**

```robot
    ${agency}=    Generate Staffing Agency    city=Riyadh
    ${candidate}=    Generate Staffing Candidate    city=Riyadh
    ${job_order}=    Generate Staffing Job Order    agency=${agency}    category=IT
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Staffing Job Categories** | — | Returns supported staffing job categories. |
| **Get Staffing Placement Types** | — | Returns supported staffing placement types. |
| **Generate Staffing Agency** | `name=None, city=None, status=None` | Generates a staffing agency with recruiters, specializations, licenses, pricing and status. |
| **Generate Staffing Recruiter** | `agency=None, name=None, status=None` | Generates a staffing recruiter with specialization, clients, performance, commission and status. |
| **Generate Staffing Candidate** | `name=None, category=None, city=None, status=None` | Generates a staffing candidate with resume details, skills, availability, salary expectation and status. |
| **Generate Staffing Job Order** | `agency=None, client_name=None, category=None, placement_type=None, status=None` | Generates a client job order with role, requirements, salary, openings, timeline and status. |
| **Generate Staffing Placement** | `agency=None, candidate=None, job_order=None, recruiter=None, status=None` | Generates a staffing placement with role, start date, salary, placement fee, margin, guarantees and status. |
| **Generate Staffing Timesheet** | `placement=None, candidate=None, week_offset=None, status=None` | Generates a staffing timesheet with regular/overtime hours, rates, approval, payroll and status. |
| **Generate Staffing Contract** | `agency=None, client_name=None, placement=None, placement_type=None, status=None` | Generates a staffing contract with terms, fees, duration, signatures, compliance and status. |
| **Generate Staffing Invoice** | `agency=None, placement=None, client_name=None, discount_percent=None, status=None` | Generates a staffing invoice with placement fee or timesheet lines, taxes, payment and status. |

### 61. Piercing Studios — `PiercingStudioDataGenerator`

Piercing studios, piercers, clients, appointments, jewelry inventory, aftercare plans, memberships and jewelry sales.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/PiercingStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Piercing Studio    city=Riyadh
    ${piercer}=    Generate Piercer    studio=${studio}
    ${appointment}=    Generate Piercing Appointment    studio=${studio}    piercer=${piercer}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Piercing Types** | — | Returns supported piercing types. |
| **Get Piercing Jewelry Materials** | — | Returns supported piercing jewelry materials. |
| **Generate Piercing Studio** | `name=None, city=None, status=None` | Generates a piercing studio with rooms, piercers, services, hygiene, pricing and status. |
| **Generate Piercer** | `studio=None, name=None, status=None` | Generates a piercer with specialty, certifications, license, schedule, ratings and status. |
| **Generate Piercing Client** | `name=None, city=None, status=None` | Generates a piercing client with preferences, skin profile, allergies, history, loyalty and status. |
| **Generate Piercing Appointment** | `studio=None, client=None, piercer=None, piercing_type=None, days_from_now=None, status=None` | Generates a piercing appointment with piercing details, jewelry, pricing, consent, payment and status. |
| **Generate Piercing Jewelry Item** | `studio=None, material=None, status=None` | Generates a piercing jewelry inventory item with material, type, gauge, size, price, stock and status. |
| **Generate Piercing Aftercare Plan** | `appointment=None, client=None, piercing_type=None` | Generates an aftercare plan with cleaning routine, healing timeline, warnings, products and status. |
| **Generate Piercing Membership** | `studio=None, client=None, tier=None, status=None` | Generates a piercing studio membership with tier, price, benefits, usage, dates and status. |
| **Generate Piercing Jewelry Sale** | `studio=None, client=None, items_count=None, status=None` | Generates a piercing jewelry retail sale with items, totals, discount, VAT, payment and status. |

### 62. Badminton Clubs — `BadmintonClubDataGenerator`

Badminton clubs, courts, players, court bookings, coaching sessions, tournaments, equipment rentals and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/BadmintonClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Badminton Club    city=Riyadh
    ${court}=    Generate Badminton Court    club=${club}
    ${booking}=    Generate Badminton Court Booking    club=${club}    court=${court}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Badminton Club Court Types** | — | Returns supported badminton court types. |
| **Get Badminton Skill Levels** | — | Returns supported badminton skill levels. |
| **Generate Badminton Club** | `name=None, city=None, status=None` | Generates a badminton club with courts, facilities, coaching, pricing, programs and status. |
| **Generate Badminton Court** | `club=None, court_type=None, status=None` | Generates a badminton court with surface, dimensions, lighting, nets, conditions, rates and status. |
| **Generate Badminton Player** | `name=None, skill_level=None, city=None, status=None` | Generates a badminton player with level, playing style, equipment, rankings, history and status. |
| **Generate Badminton Court Booking** | `club=None, court=None, player=None, session_type=None, days_from_now=None, status=None` | Generates a badminton court booking with schedule, players, court, pricing, payment and status. |
| **Generate Badminton Coaching Session** | `club=None, player=None, coach=None, specialty=None, days_from_now=None, status=None` | Generates a badminton coaching session with coach, focus, drills, schedule, pricing and status. |
| **Generate Badminton Tournament** | `club=None, days_from_now=None, status=None` | Generates a badminton tournament with categories, format, schedule, entries, prizes and status. |
| **Generate Badminton Equipment Rental** | `club=None, player=None, equipment_type=None, days=1, status=None` | Generates a badminton equipment rental with item, brand, condition, deposit, fees and status. |
| **Generate Badminton Membership** | `club=None, player=None, tier=None, status=None` | Generates a badminton club membership with tier, price, benefits, usage, dates and status. |

### 63. Bookstores — `BookstoreDataGenerator`

Bookstores, books, customers, orders, memberships, book signing events, reviews and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Commerce/BookstoreDataGenerator.py`

**Example:**

```robot
    ${store}=    Generate Bookstore    city=Riyadh
    ${book}=    Generate Bookstore Book    genre=Business
    ${order}=    Generate Bookstore Order    store=${store}    customer=${customer}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Bookstore Genres** | — | Returns supported bookstore genres. |
| **Get Bookstore Formats** | — | Returns supported book formats. |
| **Generate Bookstore** | `name=None, city=None, status=None` | Generates a bookstore with inventory, sections, events, services, pricing and status. |
| **Generate Bookstore Book** | `store=None, genre=None, format=None, status=None` | Generates a bookstore book with ISBN, metadata, price, stock, rating and status. |
| **Generate Bookstore Customer** | `name=None, city=None, status=None` | Generates a bookstore customer with reading preferences, history, membership, loyalty and status. |
| **Generate Bookstore Order** | `store=None, customer=None, books_count=None, days_from_now=None, status=None` | Generates a bookstore order with items, pricing, discount, VAT, fulfillment, payment and status. |
| **Generate Bookstore Membership** | `store=None, customer=None, tier=None, status=None` | Generates a bookstore membership with tier, price, benefits, usage, dates and status. |
| **Generate Book Signing Event** | `store=None, book=None, author=None, days_from_now=None, status=None` | Generates a book signing event with author, schedule, capacity, tickets, sales and status. |
| **Generate Bookstore Review** | `store=None, book=None, customer=None, rating=None` | Generates a bookstore book review with ratings, comment, recommendation, response and status. |
| **Generate Bookstore Invoice** | `store=None, order=None, customer=None, discount_percent=None, status=None` | Generates a bookstore invoice with book lines, shipping, gift wrap, discount, VAT, payment and status. |

### 64. Flight Schools — `FlightSchoolDataGenerator`

Flight schools, instructors, students, aircraft, lesson bookings, flight log entries, exams and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/FlightSchoolDataGenerator.py`

**Example:**

```robot
    ${school}=    Generate Flight School    city=Riyadh
    ${instructor}=    Generate Flight Instructor    school=${school}
    ${booking}=    Generate Flight Lesson Booking    school=${school}    instructor=${instructor}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Flight School Lesson Types** | — | Returns supported flight school lesson types. |
| **Get Flight School Aircraft Types** | — | Returns supported training aircraft types. |
| **Generate Flight School** | `name=None, city=None, status=None` | Generates a flight school with fleet, instructors, courses, approvals, pricing and status. |
| **Generate Flight Instructor** | `school=None, name=None, status=None` | Generates a flight instructor with ratings, hours, specialties, schedule, ratings and status. |
| **Generate Flight Student** | `school=None, name=None, city=None, status=None` | Generates a flight student with program, license, hours, medical, progress, payments and status. |
| **Generate Flight Lesson Booking** | `school=None, student=None, instructor=None, aircraft=None, lesson_type=None, days_from_now=None, status=None` | Generates a flight lesson booking with schedule, aircraft, instructor, weather, pricing and status. |
| **Generate Flight School Aircraft** | `school=None, aircraft_type=None, status=None` | Generates a training aircraft with registration, avionics, airworthiness, hours, rate and status. |
| **Generate Flight Log Entry** | `student=None, instructor=None, aircraft=None, booking=None` | Generates a flight logbook entry with route, times, landings, maneuvers, conditions and remarks. |
| **Generate Flight School Exam** | `school=None, student=None, exam_type=None, days_from_now=None, status=None` | Generates a flight school exam/checkride record with schedule, examiner, score, result and status. |
| **Generate Flight School Invoice** | `school=None, student=None, booking=None, discount_percent=None, status=None` | Generates a flight school invoice with aircraft/instructor/ground fees, exams, discount, VAT and status. |

### 65. Cobblers — `CobblerDataGenerator`

Cobbler shops, cobblers, customers, shoe repair orders, repair items, pickups, shoe-care product sales and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/CobblerDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Cobbler Shop    city=Riyadh
    ${cobbler}=    Generate Cobbler    shop=${shop}
    ${order}=    Generate Shoe Repair Order    shop=${shop}    cobbler=${cobbler}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cobbler Repair Services** | — | Returns supported shoe and leather repair services. |
| **Get Cobbler Shoe Types** | — | Returns supported shoe and leather item types. |
| **Generate Cobbler Shop** | `name=None, city=None, status=None` | Generates a cobbler shop with services, workshop, equipment, pricing and status. |
| **Generate Cobbler** | `shop=None, name=None, status=None` | Generates a cobbler craftsperson with specialties, experience, certifications, rates and status. |
| **Generate Shoe Repair Customer** | `name=None, city=None, status=None` | Generates a cobbler customer with preferences, history, loyalty, contact and status. |
| **Generate Shoe Repair Order** | `shop=None, customer=None, cobbler=None, days_from_now=None, status=None` | Generates a shoe repair order with items, services, schedule, pricing, payment and status. |
| **Generate Shoe Repair Item** | `order=None, item_type=None, condition=None, status=None` | Generates a shoe/leather repair item with brand, material, repairs, cost, images and status. |
| **Generate Shoe Pickup** | `order=None, customer=None, status=None` | Generates a shoe pickup/delivery record with driver, window, verification, fee and status. |
| **Generate Cobbler Invoice** | `shop=None, order=None, customer=None, discount_percent=None, status=None` | Generates a cobbler invoice with repair lines, express fee, discount, VAT, payment and status. |
| **Generate Shoe Care Product Sale** | `shop=None, customer=None, items_count=None, status=None` | Generates a shoe-care product sale with items, totals, payment, loyalty and status. |

### 66. Sailing Clubs — `SailingClubDataGenerator`

Sailing clubs, boats, members, lesson bookings, charter bookings, boat maintenance records, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SailingClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Sailing Club    city=Jeddah
    ${boat}=    Generate Sailing Boat    club=${club}    boat_class=Keelboat
    ${booking}=    Generate Sailing Lesson Booking    club=${club}    boat=${boat}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Sailing Club Course Types** | — | Returns supported sailing club course types. |
| **Get Sailing Club Boat Classes** | — | Returns supported sailing club boat classes. |
| **Generate Sailing Club** | `name=None, city=None, status=None` | Generates a sailing club with marina, fleet, courses, facilities, pricing and status. |
| **Generate Sailing Boat** | `club=None, boat_class=None, status=None` | Generates a sailing boat with class, make, specs, safety equipment, condition and status. |
| **Generate Sailing Club Member** | `club=None, name=None, city=None, status=None` | Generates a sailing club member with level, certifications, experience, boats, membership and status. |
| **Generate Sailing Lesson Booking** | `club=None, member=None, boat=None, course_type=None, days_from_now=None, status=None` | Generates a sailing lesson booking with course, boat, instructor, schedule, weather, pricing and status. |
| **Generate Sailing Charter Booking** | `club=None, member=None, boat=None, days_from_now=None, status=None` | Generates a sailing charter booking with itinerary, crew, skipper, schedule, pricing and status. |
| **Generate Boat Maintenance Record** | `club=None, boat=None, maintenance_type=None, status=None` | Generates a boat maintenance record with tasks, parts, technician, downtime, cost and status. |
| **Generate Sailing Club Membership** | `club=None, member=None, tier=None, status=None` | Generates a sailing club membership with tier, price, sailing privileges, usage, dates and status. |
| **Generate Sailing Club Invoice** | `club=None, member=None, booking=None, discount_percent=None, status=None` | Generates a sailing club invoice with course, charter, membership or maintenance lines, VAT and status. |

### 67. Laser Tag Arenas — `LaserTagDataGenerator`

Laser tag arenas, teams, players, bookings, games, equipment inventory, memberships and tournaments.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/LaserTagDataGenerator.py`

**Example:**

```robot
    ${arena}=    Generate Laser Tag Arena    city=Riyadh
    ${team}=    Generate Laser Tag Team    arena=${arena}
    ${booking}=    Generate Laser Tag Booking    arena=${arena}    team=${team}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Laser Tag Game Modes** | — | Returns supported laser tag game modes. |
| **Get Laser Tag Arena Zones** | — | Returns supported laser tag arena zone names. |
| **Generate Laser Tag Arena** | `name=None, city=None, status=None` | Generates a laser tag arena with zones, gear, pricing, facilities and status. |
| **Generate Laser Tag Team** | `arena=None, team_name=None, status=None` | Generates a laser tag team with colors, members, stats, captain and status. |
| **Generate Laser Tag Player** | `name=None, skill_level=None, city=None, status=None` | Generates a laser tag player with level, stats, preferences, gear, contacts and status. |
| **Generate Laser Tag Booking** | `arena=None, team=None, player=None, game_mode=None, days_from_now=None, status=None` | Generates a laser tag booking with participants, mode, schedule, pricing, payment and status. |
| **Generate Laser Tag Game** | `booking=None, arena=None, game_mode=None, status=None` | Generates a played laser tag game with teams, scores, awards, duration, weather and status. |
| **Generate Laser Tag Equipment** | `arena=None, equipment_type=None, status=None` | Generates laser tag equipment inventory with identifiers, condition, battery, maintenance and status. |
| **Generate Laser Tag Membership** | `arena=None, player=None, tier=None, status=None` | Generates a laser tag membership with tier, price, benefits, usage, dates and status. |
| **Generate Laser Tag Tournament** | `arena=None, days_from_now=None, status=None` | Generates a laser tag tournament with format, schedule, teams, prizes, results and status. |

### 68. Paintball Fields — `PaintballDataGenerator`

Paintball fields, teams, players, bookings, matches, equipment rentals, tournaments and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/PaintballDataGenerator.py`

**Example:**

```robot
    ${field}=    Generate Paintball Field    city=Riyadh
    ${team}=    Generate Paintball Team    field=${field}
    ${booking}=    Generate Paintball Booking    field=${field}    team=${team}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Paintball Field Types** | — | Returns supported paintball field types. |
| **Get Paintball Game Modes** | — | Returns supported paintball game modes. |
| **Generate Paintball Field** | `name=None, city=None, status=None` | Generates a paintball field with zones, game modes, equipment, pricing, facilities and status. |
| **Generate Paintball Team** | `field=None, team_name=None, status=None` | Generates a paintball team with colors, captain, members, stats, division and status. |
| **Generate Paintball Player** | `name=None, skill_level=None, city=None, status=None` | Generates a paintball player with skill, stats, equipment preferences, contacts and status. |
| **Generate Paintball Booking** | `field=None, team=None, player=None, game_mode=None, days_from_now=None, status=None` | Generates a paintball booking with group, mode, schedule, package, pricing, payment and status. |
| **Generate Paintball Match** | `booking=None, field=None, game_mode=None, status=None` | Generates a paintball match with teams, rounds, scores, stats, winner and status. |
| **Generate Paintball Equipment Rental** | `field=None, player=None, equipment_item=None, status=None` | Generates paintball equipment rental with items, deposit, condition, return, fees and status. |
| **Generate Paintball Tournament** | `field=None, days_from_now=None, status=None` | Generates a paintball tournament with format, schedule, teams, prizes, standings and status. |
| **Generate Paintball Membership** | `field=None, player=None, tier=None, status=None` | Generates a paintball membership with tier, price, benefits, usage, dates and status. |

### 69. Roller Rinks — `RollerRinkDataGenerator`

Roller rinks, skates, skaters, session bookings, skating lessons, skate rentals, memberships and party bookings.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/RollerRinkDataGenerator.py`

**Example:**

```robot
    ${rink}=    Generate Roller Rink    city=Riyadh
    ${skater}=    Generate Roller Skater    city=Riyadh
    ${booking}=    Generate Roller Rink Session Booking    rink=${rink}    skater=${skater}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Roller Rink Skate Types** | — | Returns supported roller skate types. |
| **Get Roller Rink Session Types** | — | Returns supported roller rink session types. |
| **Generate Roller Rink** | `name=None, city=None, status=None` | Generates a roller rink with floor, sessions, skate fleet, facilities, pricing and status. |
| **Generate Roller Skate** | `rink=None, skate_type=None, status=None` | Generates a roller skate inventory item with type, brand, size, condition, rental and status. |
| **Generate Roller Skater** | `name=None, skill_level=None, city=None, status=None` | Generates a roller skater with level, preferences, gear, stats, contacts and status. |
| **Generate Roller Rink Session Booking** | `rink=None, skater=None, session_type=None, days_from_now=None, status=None` | Generates a roller rink session booking with schedule, skaters, rentals, pricing, payment and status. |
| **Generate Roller Skating Lesson** | `rink=None, skater=None, instructor_name=None, days_from_now=None, status=None` | Generates a roller skating lesson with instructor, level, focus, schedule, pricing, progress and status. |
| **Generate Roller Skate Rental** | `rink=None, skater=None, skate_type=None, status=None` | Generates a roller skate rental record with skate, size, deposit, fee, return and status. |
| **Generate Roller Rink Party Booking** | `rink=None, host_name=None, days_from_now=None, status=None` | Generates a roller rink party booking with theme, guests, room, food, schedule, pricing and status. |
| **Generate Roller Rink Membership** | `rink=None, skater=None, tier=None, status=None` | Generates a roller rink membership with tier, price, benefits, usage, dates and status. |

### 70. Ice Rinks — `IceRinkDataGenerator`

Ice rinks, skates, skaters, session bookings, skating lessons, skate rentals, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/IceRinkDataGenerator.py`

**Example:**

```robot
    ${rink}=    Generate Ice Rink    city=Riyadh
    ${skater}=    Generate Ice Skater    city=Riyadh
    ${booking}=    Generate Ice Rink Session Booking    rink=${rink}    skater=${skater}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ice Rink Session Types** | — | Returns supported ice rink session types. |
| **Get Ice Rink Skate Types** | — | Returns supported ice skate types. |
| **Generate Ice Rink** | `name=None, city=None, status=None` | Generates an ice rink with surface, sessions, skate fleet, facilities, pricing and status. |
| **Generate Ice Skate** | `rink=None, skate_type=None, status=None` | Generates an ice skate inventory item with type, brand, size, blade, condition, rental and status. |
| **Generate Ice Skater** | `name=None, skill_level=None, city=None, status=None` | Generates an ice skater with level, discipline, gear, lessons, contacts, stats and status. |
| **Generate Ice Rink Session Booking** | `rink=None, skater=None, session_type=None, days_from_now=None, status=None` | Generates an ice rink session booking with schedule, skaters, rentals, gear, pricing and status. |
| **Generate Ice Skating Lesson** | `rink=None, skater=None, lesson_type=None, days_from_now=None, status=None` | Generates an ice skating lesson with coach, level, skills, schedule, pricing, progress and status. |
| **Generate Ice Skate Rental** | `rink=None, skater=None, skate_type=None, status=None` | Generates an ice skate rental with skate, size, deposit, fee, condition, return and status. |
| **Generate Ice Rink Membership** | `rink=None, skater=None, tier=None, status=None` | Generates an ice rink membership with tier, price, benefits, usage, dates and status. |
| **Generate Ice Rink Invoice** | `rink=None, skater=None, booking=None, discount_percent=None, status=None` | Generates an ice rink invoice with admission, rentals, lessons, discount, VAT, payment and status. |

### 71. Cooking Schools — `CookingSchoolDataGenerator`

Cooking schools, chefs, students, classes, class bookings, recipes, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/CookingSchoolDataGenerator.py`

**Example:**

```robot
    ${school}=    Generate Cooking School    city=Riyadh
    ${chef}=    Generate Cooking Chef    school=${school}
    ${booking}=    Generate Cooking Class Booking    school=${school}    student=${student}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cooking School Class Types** | — | Returns supported cooking school class types. |
| **Get Cooking School Cuisines** | — | Returns supported cuisines taught at cooking schools. |
| **Generate Cooking School** | `name=None, city=None, status=None` | Generates a cooking school with kitchens, chefs, classes, cuisines, pricing and status. |
| **Generate Cooking Chef** | `school=None, name=None, status=None` | Generates a cooking school chef with specialty, experience, classes, ratings and status. |
| **Generate Cooking Student** | `name=None, city=None, status=None` | Generates a cooking school student with level, interests, dietary needs, history and status. |
| **Generate Cooking Class** | `school=None, chef=None, cuisine=None, class_type=None, days_from_now=None, status=None` | Generates a cooking class with chef, cuisine, menu, schedule, seats, pricing and status. |
| **Generate Cooking Class Booking** | `school=None, student=None, cooking_class=None, days_from_now=None, status=None` | Generates a cooking class booking with student, seats, dietary needs, pricing, payment and status. |
| **Generate Cooking School Recipe** | `school=None, chef=None, recipe_name=None, cuisine=None` | Generates a recipe with ingredients, steps, allergens, nutrition, timing, difficulty and status. |
| **Generate Cooking School Membership** | `school=None, student=None, tier=None, status=None` | Generates a cooking school membership with tier, price, benefits, usage, dates and status. |
| **Generate Cooking School Invoice** | `school=None, student=None, booking=None, membership=None, discount_percent=None, status=None` | Generates a cooking school invoice with class, package or membership lines, discount, VAT and status. |

### 72. Mini Golf Courses — `MiniGolfDataGenerator`

Mini-golf courses, holes, players, bookings, games, equipment rentals, tournaments and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/MiniGolfDataGenerator.py`

**Example:**

```robot
    ${course}=    Generate Mini Golf Course    city=Riyadh
    ${hole}=    Generate Mini Golf Hole    course=${course}
    ${booking}=    Generate Mini Golf Booking    course=${course}    player=${player}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Mini Golf Course Themes** | — | Returns supported mini-golf course themes. |
| **Get Mini Golf Hole Types** | — | Returns supported mini-golf hole types. |
| **Generate Mini Golf Course** | `name=None, city=None, status=None` | Generates a mini-golf course with theme, holes, obstacles, pricing, amenities and status. |
| **Generate Mini Golf Hole** | `course=None, hole_type=None, status=None` | Generates a mini-golf hole with number, par, obstacle, dimensions, difficulty and status. |
| **Generate Mini Golf Player** | `name=None, skill_level=None, city=None, status=None` | Generates a mini-golf player with level, stats, preferences, contacts and status. |
| **Generate Mini Golf Booking** | `course=None, player=None, days_from_now=None, status=None` | Generates a mini-golf booking with date, players, rentals, price, payment and status. |
| **Generate Mini Golf Game** | `booking=None, course=None, player=None` | Generates a mini-golf game scorecard with players, hole scores, totals, winner and status. |
| **Generate Mini Golf Equipment Rental** | `course=None, player=None, club_type=None, status=None` | Generates mini-golf equipment rental with putter/ball, size, deposit, fee, return and status. |
| **Generate Mini Golf Tournament** | `course=None, days_from_now=None, status=None` | Generates a mini-golf tournament with format, schedule, players, prizes, results and status. |
| **Generate Mini Golf Membership** | `course=None, player=None, tier=None, status=None` | Generates a mini-golf membership with tier, price, benefits, usage, dates and status. |

### 73. Water Parks — `WaterParkDataGenerator`

Water parks, slides, visitors, ticket bookings, cabana bookings, locker rentals, memberships and party bookings.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/WaterParkDataGenerator.py`

**Example:**

```robot
    ${park}=    Generate Water Park    city=Riyadh
    ${slide}=    Generate Water Park Slide    park=${park}
    ${booking}=    Generate Water Park Ticket Booking    park=${park}    visitor=${visitor}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Water Park Slide Types** | — | Returns supported water park slide types. |
| **Get Water Park Attraction Types** | — | Returns supported water park attraction types. |
| **Generate Water Park** | `name=None, city=None, status=None` | Generates a water park with slides, pools, capacities, pricing, facilities and status. |
| **Generate Water Park Slide** | `park=None, slide_type=None, status=None` | Generates a water slide with height, speed, restrictions, safety, capacity and status. |
| **Generate Water Park Visitor** | `name=None, visitor_type=None, city=None, status=None` | Generates a water park visitor with age, height, swimming ability, contacts, history and status. |
| **Generate Water Park Ticket Booking** | `park=None, visitor=None, days_from_now=None, status=None` | Generates a water park ticket booking with tickets, pricing, rentals, payment and status. |
| **Generate Water Park Cabana Booking** | `park=None, visitor=None, cabana_type=None, days_from_now=None, status=None` | Generates a water park cabana booking with type, location, amenities, guests, pricing and status. |
| **Generate Water Park Locker Rental** | `park=None, visitor=None, status=None` | Generates a water park locker rental with locker size, key, deposit, fee, return and status. |
| **Generate Water Park Membership** | `park=None, visitor=None, tier=None, status=None` | Generates a water park membership with tier, price, benefits, usage, dates and status. |
| **Generate Water Park Party Booking** | `park=None, host_name=None, days_from_now=None, status=None` | Generates a water park party booking with theme, guests, package, catering, timing, pricing and status. |

### 74. Tennis Clubs — `TennisClubDataGenerator`

Tennis clubs, courts, players, court bookings, coaching sessions, tournaments, equipment rentals and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/TennisClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Tennis Club    city=Riyadh
    ${court}=    Generate Tennis Court    club=${club}
    ${booking}=    Generate Tennis Court Booking    club=${club}    court=${court}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Tennis Club Court Types** | — | Returns supported tennis court types. |
| **Get Tennis Club Skill Levels** | — | Returns supported tennis skill levels. |
| **Generate Tennis Club** | `name=None, city=None, status=None` | Generates a tennis club with courts, coaches, programs, facilities, pricing and status. |
| **Generate Tennis Court** | `club=None, court_type=None, status=None` | Generates a tennis court with surface, dimensions, lighting, condition, rates and status. |
| **Generate Tennis Player** | `name=None, skill_level=None, city=None, status=None` | Generates a tennis player with level, playing hand, style, equipment, stats, contacts and status. |
| **Generate Tennis Court Booking** | `club=None, court=None, player=None, days_from_now=None, status=None` | Generates a tennis court booking with schedule, players, court, pricing, payment and status. |
| **Generate Tennis Coaching Session** | `club=None, player=None, coach_name=None, specialty=None, days_from_now=None, status=None` | Generates a tennis coaching session with coach, focus, drills, schedule, pricing and progress. |
| **Generate Tennis Tournament** | `club=None, days_from_now=None, status=None` | Generates a tennis tournament with categories, format, entries, schedule, prizes and status. |
| **Generate Tennis Equipment Rental** | `club=None, player=None, item_type=None, status=None` | Generates tennis equipment rental with racket/ball machine, condition, deposit, fee and status. |
| **Generate Tennis Club Membership** | `club=None, player=None, tier=None, status=None` | Generates a tennis club membership with tier, price, benefits, usage, dates and status. |

### 75. Cricket Clubs — `CricketClubDataGenerator`

Cricket clubs, pitches, players, matches, practice sessions, equipment rentals, tournaments and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/CricketClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Cricket Club    city=Riyadh
    ${pitch}=    Generate Cricket Pitch    club=${club}
    ${match}=    Generate Cricket Match    club=${club}    pitch=${pitch}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cricket Club Match Formats** | — | Returns supported cricket match formats. |
| **Get Cricket Club Player Roles** | — | Returns supported cricket player roles. |
| **Generate Cricket Club** | `name=None, city=None, status=None` | Generates a cricket club with pitches, teams, coaches, facilities, fees and status. |
| **Generate Cricket Pitch** | `club=None, pitch_type=None, status=None` | Generates a cricket pitch with surface, dimensions, condition, bounce, maintenance and status. |
| **Generate Cricket Player** | `name=None, role=None, skill_level=None, city=None, status=None` | Generates a cricket player with role, batting/bowling styles, stats, equipment, contacts and status. |
| **Generate Cricket Match** | `club=None, pitch=None, team_a=None, team_b=None, match_format=None, days_from_now=None, status=None` | Generates a cricket match with teams, toss, scorecard, innings, result, awards and status. |
| **Generate Cricket Practice Session** | `club=None, player=None, coach_name=None, days_from_now=None, status=None` | Generates a cricket practice session with nets, coach, drills, schedule, pricing and status. |
| **Generate Cricket Equipment Rental** | `club=None, player=None, item_type=None, status=None` | Generates cricket equipment rental with item, condition, deposit, fee, return and status. |
| **Generate Cricket Tournament** | `club=None, days_from_now=None, status=None` | Generates a cricket tournament with format, teams, schedule, prizes, standings and status. |
| **Generate Cricket Club Membership** | `club=None, player=None, membership_type=None, status=None` | Generates a cricket club membership with type, price, benefits, usage, dates and status. |

### 76. Haunted Houses — `HauntedHouseDataGenerator`

Haunted houses, rooms, guests, ticket bookings, scare actors, event nights, group bookings and reviews.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/HauntedHouseDataGenerator.py`

**Example:**

```robot
    ${house}=    Generate Haunted House    city=Riyadh
    ${room}=    Generate Haunted House Room    house=${house}
    ${booking}=    Generate Haunted House Ticket Booking    house=${house}    guest=${guest}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Haunted House Themes** | — | Returns supported haunted house themes. |
| **Get Haunted House Room Types** | — | Returns supported haunted house room types. |
| **Generate Haunted House** | `name=None, city=None, status=None` | Generates a haunted house attraction with theme, rooms, actors, scare level, pricing and status. |
| **Generate Haunted House Room** | `house=None, room_type=None, status=None` | Generates a haunted house room with theme, scare elements, effects, lighting, floor plan and status. |
| **Generate Haunted House Guest** | `name=None, guest_type=None, city=None, status=None` | Generates a haunted house guest with age, fear tolerance, preferences, contacts and status. |
| **Generate Haunted House Ticket Booking** | `house=None, guest=None, days_from_now=None, status=None` | Generates a haunted house ticket booking with ticket type, time slot, guests, pricing and status. |
| **Generate Haunted House Actor** | `house=None, name=None, role=None, status=None` | Generates a scare actor with character, makeup, room assignment, performance stats and status. |
| **Generate Haunted House Event Night** | `house=None, event_date=None, theme=None, status=None` | Generates a haunted house event night with sessions, actors, capacity, tickets, revenue and status. |
| **Generate Haunted House Group Booking** | `house=None, organizer_name=None, group_size=None, days_from_now=None, status=None` | Generates a haunted house group booking with group size, tickets, private slot, add-ons, pricing and status. |
| **Generate Haunted House Review** | `house=None, booking=None, rating=None` | Generates a haunted house review with ratings, scare factor, actors, effects, comment and status. |

### 77. Aquariums — `AquariumDataGenerator`

Aquariums, exhibits, animals, visitors, ticket bookings, memberships, feeding sessions and event bookings.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/AquariumDataGenerator.py`

**Example:**

```robot
    ${aquarium}=    Generate Aquarium    city=Jeddah
    ${exhibit}=    Generate Aquarium Exhibit    aquarium=${aquarium}
    ${booking}=    Generate Aquarium Ticket Booking    aquarium=${aquarium}    visitor=${visitor}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Aquarium Exhibit Types** | — | Returns supported aquarium exhibit types. |
| **Get Aquarium Animal Types** | — | Returns supported aquarium animal types. |
| **Generate Aquarium** | `name=None, city=None, status=None` | Generates an aquarium with exhibits, animals, tanks, capacities, pricing, facilities and status. |
| **Generate Aquarium Exhibit** | `aquarium=None, exhibit_type=None, status=None` | Generates an aquarium exhibit with tank specs, animals, feeding, lighting, accessibility and status. |
| **Generate Aquarium Animal** | `exhibit=None, animal_type=None, status=None` | Generates an aquarium animal record with species, age, size, health, diet, training and status. |
| **Generate Aquarium Visitor** | `name=None, visitor_type=None, city=None, status=None` | Generates an aquarium visitor with type, preferences, history, membership, contacts and status. |
| **Generate Aquarium Ticket Booking** | `aquarium=None, visitor=None, days_from_now=None, status=None` | Generates an aquarium ticket booking with tickets, extras, schedule, pricing, payment and status. |
| **Generate Aquarium Membership** | `aquarium=None, visitor=None, tier=None, status=None` | Generates an aquarium membership with tier, price, benefits, usage, dates and status. |
| **Generate Aquarium Feeding Session** | `aquarium=None, exhibit=None, keeper_name=None, days_from_now=None, status=None` | Generates an aquarium feeding session with exhibit, keeper, food, schedule, capacity and status. |
| **Generate Aquarium Event Booking** | `aquarium=None, host_name=None, event_type=None, days_from_now=None, status=None` | Generates an aquarium private event booking with venue, guests, catering, schedule, pricing and status. |

### 78. EV Charging — `EvChargingDataGenerator`

EV charging stations, chargers, customers, charging sessions, reservations, memberships, maintenance records and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/EvChargingDataGenerator.py`

**Example:**

```robot
    ${station}=    Generate EV Charging Station    city=Riyadh
    ${charger}=    Generate EV Charger    station=${station}
    ${session}=    Generate EV Charging Session    station=${station}    charger=${charger}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get EV Charging Connector Types** | — | Returns supported EV charging connector types. |
| **Get EV Charging Station Types** | — | Returns supported EV charging station types. |
| **Generate EV Charging Station** | `name=None, city=None, status=None` | Generates an EV charging station with chargers, connectors, power, pricing, amenities and status. |
| **Generate EV Charger** | `station=None, charger_level=None, status=None` | Generates an EV charger with model, connectors, power, pricing, availability, telemetry and status. |
| **Generate EV Charging Customer** | `name=None, city=None, status=None` | Generates an EV charging customer with vehicle, connector, wallet, membership, history and status. |
| **Generate EV Charging Session** | `station=None, charger=None, customer=None, status=None` | Generates an EV charging session with energy, duration, power, SoC, cost, payment and status. |
| **Generate EV Charging Reservation** | `station=None, charger=None, customer=None, days_from_now=None, status=None` | Generates an EV charger reservation with slot, connector, fee, check-in, vehicle and status. |
| **Generate EV Charging Membership** | `customer=None, tier=None, status=None` | Generates an EV charging membership with tier, price, benefits, usage, dates and status. |
| **Generate EV Charging Maintenance Record** | `station=None, charger=None, maintenance_type=None, status=None` | Generates an EV charging maintenance record with tasks, parts, technician, downtime, cost and status. |
| **Generate EV Charging Invoice** | `customer=None, session=None, sessions_count=None, discount_percent=None, status=None` | Generates an EV charging invoice with session lines, energy, fees, discount, VAT, payment and status. |

### 79. Wineries — `WineryDataGenerator`

Wineries, wines, visitors, tasting bookings, tour bookings, wine club memberships, orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/WineryDataGenerator.py`

**Example:**

```robot
    ${winery}=    Generate Winery    city=Riyadh
    ${wine}=    Generate Winery Wine    winery=${winery}
    ${booking}=    Generate Wine Tasting Booking    winery=${winery}    visitor=${visitor}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Winery Wine Types** | — | Returns supported winery wine types. |
| **Get Winery Grape Varieties** | — | Returns supported wine grape varieties. |
| **Generate Winery** | `name=None, city=None, status=None` | Generates a winery estate with vineyard, wines, facilities, tours, pricing and status. |
| **Generate Winery Wine** | `winery=None, wine_type=None, status=None` | Generates a winery wine with vintage, grapes, tasting notes, stock, price, awards and status. |
| **Generate Winery Visitor** | `name=None, city=None, status=None` | Generates a winery visitor with preferences, group details, history, membership and status. |
| **Generate Wine Tasting Booking** | `winery=None, visitor=None, days_from_now=None, status=None` | Generates a wine tasting booking with tasting type, wines, guests, schedule, pricing and status. |
| **Generate Winery Tour Booking** | `winery=None, visitor=None, tour_type=None, days_from_now=None, status=None` | Generates a winery tour booking with tour type, schedule, guide, group, pricing and status. |
| **Generate Winery Wine Club Membership** | `winery=None, visitor=None, tier=None, status=None` | Generates a winery wine club membership with tier, allocation, benefits, dates, payment and status. |
| **Generate Winery Order** | `winery=None, visitor=None, wines_count=None, status=None` | Generates a winery wine order with items, bottles, discounts, VAT, fulfillment, payment and status. |
| **Generate Winery Invoice** | `winery=None, order=None, visitor=None, discount_percent=None, status=None` | Generates a winery invoice with wine lines, shipping, discount, VAT, payment and status. |

### 80. Distilleries — `DistilleryDataGenerator`

Distilleries, spirits, visitors, tasting bookings, tour bookings, barrel records, club memberships and orders.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/DistilleryDataGenerator.py`

**Example:**

```robot
    ${distillery}=    Generate Distillery    city=Riyadh
    ${spirit}=    Generate Distillery Spirit    distillery=${distillery}
    ${booking}=    Generate Distillery Tasting Booking    distillery=${distillery}    visitor=${visitor}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Distillery Spirit Types** | — | Returns supported distillery spirit types. |
| **Get Distillery Barrel Types** | — | Returns supported distillery barrel types. |
| **Generate Distillery** | `name=None, city=None, status=None` | Generates a distillery with stills, barrel warehouse, spirits, tours, pricing and status. |
| **Generate Distillery Spirit** | `distillery=None, spirit_type=None, status=None` | Generates a distillery spirit with aging, cask, ABV, tasting notes, stock, price and status. |
| **Generate Distillery Visitor** | `name=None, city=None, status=None` | Generates a distillery visitor with preferences, group details, membership, contacts and status. |
| **Generate Distillery Tasting Booking** | `distillery=None, visitor=None, days_from_now=None, status=None` | Generates a distillery tasting booking with tasting flights, guests, guide, schedule, pricing and status. |
| **Generate Distillery Tour Booking** | `distillery=None, visitor=None, tour_type=None, days_from_now=None, status=None` | Generates a distillery tour booking with tour type, guide, stops, schedule, pricing and status. |
| **Generate Distillery Barrel Record** | `distillery=None, spirit_type=None, status=None` | Generates a barrel/cask record with cask details, fill, angel's share, samples, location and status. |
| **Generate Distillery Club Membership** | `distillery=None, visitor=None, tier=None, status=None` | Generates a distillery club membership with tier, allocation, benefits, dates, payment and status. |
| **Generate Distillery Order** | `distillery=None, visitor=None, bottles_count=None, status=None` | Generates a distillery order with bottles, pricing, discount, shipping, VAT, payment and status. |

### 81. Boxing Gyms — `BoxingGymDataGenerator`

Boxing gyms, rings, boxers, coaches, class bookings, sparring sessions, fights and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/BoxingGymDataGenerator.py`

**Example:**

```robot
    ${gym}=    Generate Boxing Gym    city=Riyadh
    ${boxer}=    Generate Boxer    gym=${gym}
    ${booking}=    Generate Boxing Class Booking    gym=${gym}    boxer=${boxer}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Boxing Gym Class Types** | — | Returns supported boxing gym class types. |
| **Get Boxing Weight Classes** | — | Returns supported boxing weight classes. |
| **Generate Boxing Gym** | `name=None, city=None, status=None` | Generates a boxing gym with rings, bags, coaches, classes, pricing, facilities and status. |
| **Generate Boxing Ring** | `gym=None, ring_type=None, status=None` | Generates a boxing ring with dimensions, canvas, ropes, equipment, schedule, condition and status. |
| **Generate Boxer** | `gym=None, name=None, weight_class=None, status=None` | Generates a boxer with record, weight class, stance, stats, training, contacts and status. |
| **Generate Boxing Coach** | `gym=None, name=None, specialty=None, status=None` | Generates a boxing coach with certifications, record, specialties, schedule, rates and status. |
| **Generate Boxing Class Booking** | `gym=None, boxer=None, class_type=None, days_from_now=None, status=None` | Generates a boxing class booking with coach, schedule, capacity, pricing, payment and status. |
| **Generate Sparring Session** | `gym=None, boxer=None, coach=None, rounds_count=None, days_from_now=None, status=None` | Generates a sparring session with rounds, partners, protective gear, intensity, notes and status. |
| **Generate Boxing Match** | `gym=None, boxer=None, opponent_name=None, status=None` | Generates a boxing match with weight class, rounds, result, method, scorecards and status. |
| **Generate Boxing Gym Membership** | `gym=None, boxer=None, tier=None, status=None` | Generates a boxing gym membership with tier, price, benefits, usage, dates, payment and status. |

### 82. Fencing Clubs — `FencingClubDataGenerator`

Fencing clubs, pistes, fencers, lesson bookings, bouts, tournaments, equipment rentals and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/FencingClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Fencing Club    city=Riyadh
    ${fencer}=    Generate Fencer    club=${club}
    ${bout}=    Generate Fencing Bout    club=${club}    piste=${piste}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fencing Weapon Types** | — | Returns supported fencing weapon types. |
| **Get Fencing Skill Levels** | — | Returns supported fencing skill levels. |
| **Generate Fencing Club** | `name=None, city=None, status=None` | Generates a fencing club with pistes, coaches, programs, facilities, pricing and status. |
| **Generate Fencing Piste** | `club=None, piste_type=None, status=None` | Generates a fencing piste with dimensions, surface, scoring, condition, equipment and status. |
| **Generate Fencer** | `club=None, name=None, weapon=None, status=None` | Generates a fencer with weapon, hand, level, ratings, equipment, history, contacts and status. |
| **Generate Fencing Lesson Booking** | `club=None, fencer=None, lesson_type=None, days_from_now=None, status=None` | Generates a fencing lesson booking with weapon, coach, schedule, pricing, payment and status. |
| **Generate Fencing Bout** | `club=None, piste=None, fencer=None, opponent_name=None` | Generates a fencing bout with weapon, score, touches, cards, duration, winner and notes. |
| **Generate Fencing Tournament** | `club=None, days_from_now=None, status=None` | Generates a fencing tournament with weapons, categories, format, entries, prizes and status. |
| **Generate Fencing Equipment Rental** | `club=None, fencer=None, item_type=None, status=None` | Generates fencing equipment rental with item, size, condition, deposit, fee, return and status. |
| **Generate Fencing Club Membership** | `club=None, fencer=None, tier=None, status=None` | Generates a fencing club membership with tier, price, benefits, usage, dates and status. |

### 83. Skydiving Centers — `SkydivingCenterDataGenerator`

Skydiving centers, instructors, skydivers, jump bookings, jump logs, equipment rigs, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SkydivingCenterDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Skydiving Center    city=Riyadh
    ${instructor}=    Generate Skydiving Instructor    center=${center}
    ${booking}=    Generate Skydiving Jump Booking    center=${center}    skydiver=${skydiver}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Skydiving Jump Types** | — | Returns supported skydiving jump types. |
| **Get Skydiving License Levels** | — | Returns supported skydiving license levels. |
| **Generate Skydiving Center** | `name=None, city=None, status=None` | Generates a skydiving center with drop zone, aircraft, instructors, rigs, pricing and status. |
| **Generate Skydiving Instructor** | `center=None, name=None, status=None` | Generates a skydiving instructor with ratings, experience, jump stats, languages and status. |
| **Generate Skydiver** | `name=None, license_level=None, city=None, status=None` | Generates a skydiver with license, jump history, goals, preferences, contacts and status. |
| **Generate Skydiving Jump Booking** | `center=None, skydiver=None, instructor=None, jump_type=None, days_from_now=None, status=None` | Generates a skydiving jump booking with jump type, instructor, schedule, weather, pricing and status. |
| **Generate Skydiving Jump Log** | `skydiver=None, center=None, instructor=None, status=None` | Generates a skydiving jump log entry with altitude, freefall, canopy, landing, video and status. |
| **Generate Skydiving Equipment Rig** | `center=None, rig_type=None, status=None` | Generates a parachute rig with containers, canopies, AAD, repack dates, condition and status. |
| **Generate Skydiving Membership** | `center=None, skydiver=None, tier=None, status=None` | Generates a skydiving membership with tier, price, jump credits, benefits, dates and status. |
| **Generate Skydiving Invoice** | `center=None, booking=None, skydiver=None, discount_percent=None, status=None` | Generates a skydiving invoice with jump, video, extras, discount, VAT, payment and status. |

### 84. Hot Air Balloons — `HotAirBalloonDataGenerator`

Hot air balloon operators, balloons, pilots, passengers, flight bookings, flight logs, maintenance records and memberships.

**Import:** `Library    Libraries/Utilities/DataGenerators/Travel/HotAirBalloonDataGenerator.py`

**Example:**

```robot
    ${operator}=    Generate Balloon Operator    city=AlUla
    ${balloon}=    Generate Hot Air Balloon    operator=${operator}
    ${booking}=    Generate Balloon Flight Booking    operator=${operator}    balloon=${balloon}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Hot Air Balloon Flight Types** | — | Returns supported hot air balloon flight types. |
| **Get Hot Air Balloon Pilot Licenses** | — | Returns supported hot air balloon pilot license types. |
| **Generate Balloon Operator** | `name=None, city=None, status=None` | Generates a balloon operator with fleet, pilots, launch sites, flights, pricing and status. |
| **Generate Hot Air Balloon** | `operator=None, size=None, status=None` | Generates a hot air balloon with envelope, basket, burner, equipment, certification and status. |
| **Generate Balloon Pilot** | `operator=None, name=None, status=None` | Generates a balloon pilot with license, ratings, flight hours, experience, schedule and status. |
| **Generate Balloon Passenger** | `name=None, city=None, status=None` | Generates a balloon passenger with preferences, group, health info, history, contacts and status. |
| **Generate Balloon Flight Booking** | `operator=None, balloon=None, passenger=None, flight_type=None, days_from_now=None, status=None` | Generates a balloon flight booking with schedule, launch site, pilot, weather, pricing and status. |
| **Generate Balloon Flight Log** | `booking=None, balloon=None, pilot=None, status=None` | Generates a balloon flight log with launch/landing, altitude, duration, passengers and status. |
| **Generate Balloon Maintenance Record** | `balloon=None, maintenance_type=None, status=None` | Generates a balloon maintenance record with envelope, burner, basket tasks, parts, cost and status. |
| **Generate Balloon Membership** | `operator=None, passenger=None, tier=None, status=None` | Generates a balloon flight membership with tier, price, flight credits, benefits, dates and status. |

### 85. Board Game Cafes — `BoardGameCafeDataGenerator`

Board-game cafes, game libraries, tables, players, table bookings, game rentals, events, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BoardGameCafeDataGenerator.py`

**Example:**

```robot
    ${cafe}=    Generate Board Game Cafe    city=Riyadh
    ${game}=    Generate Board Game    cafe=${cafe}    category=Strategy
    ${booking}=    Generate Board Game Table Booking    cafe=${cafe}    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Board Game Categories** | — | Returns supported board-game categories. |
| **Get Board Game Titles** | — | Returns supported board-game titles for the demo library. |
| **Generate Board Game Cafe** | `name=None, city=None, status=None, overrides=None` | Generates a board-game cafe with tables, library size, pricing and services. |
| **Generate Board Game** | `cafe=None, title=None, category=None, players_min=None, players_max=None, status=None, overrides=None` | Generates a board game copy with players, play time, condition and shelf details. |
| **Generate Board Game Table** | `cafe=None, table_type=None, seats=None, status=None, overrides=None` | Generates a table inside a board-game cafe with seats and hourly rate. |
| **Generate Board Game Player** | `name=None, city=None, tier=None, status=None, overrides=None` | Generates a board-game cafe player profile with membership and preferences. |
| **Generate Board Game Table Booking** | `cafe=None, player=None, table=None, game=None, party_size=None, hours=None, days_from_now=None, status=None, overrides=None` | Generates a table booking with dynamic time slot, party size and reconciled total. |
| **Generate Board Game Rental** | `cafe=None, player=None, game=None, hours=None, status=None, overrides=None` | Generates a game rental with fee, deposit, due time and late fee. |
| **Generate Board Game Event** | `cafe=None, event_type=None, capacity=None, days_from_now=None, status=None, overrides=None` | Generates a board-game event with schedule, capacity and entry fee. |
| **Generate Board Game Membership** | `cafe=None, player=None, tier=None, months=None, status=None, overrides=None` | Generates a membership record with tier fee, discount and validity dates. |
| **Generate Board Game Cafe Invoice** | `cafe=None, booking=None, rental=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled invoice from a booking, rental and/or membership. |

### 86. Planetariums — `PlanetariumDataGenerator`

Planetariums, shows, dome sessions, presenters, tickets, school bookings, telescope viewing events, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Science/PlanetariumDataGenerator.py`

**Example:**

```robot
    ${planetarium}=    Generate Planetarium    city=Riyadh
    ${show}=    Generate Planetarium Show    planetarium=${planetarium}
    ${session}=    Generate Planetarium Dome Session    show=${show}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Planetarium Show Types** | — | Returns supported planetarium show types. |
| **Get Planetarium Show Titles** | — | Returns supported planetarium show titles. |
| **Get Telescope Targets** | — | Returns supported telescope viewing targets. |
| **Generate Planetarium** | `name=None, city=None, status=None, overrides=None` | Generates a planetarium venue with dome, seating, equipment and prices. |
| **Generate Planetarium Show** | `planetarium=None, title=None, show_type=None, duration_minutes=None, status=None, overrides=None` | Generates a planetarium show with type, duration, language and pricing. |
| **Generate Planetarium Presenter** | `planetarium=None, name=None, specialization=None, status=None, overrides=None` | Generates a planetarium presenter with languages and certifications. |
| **Generate Planetarium Dome Session** | `planetarium=None, show=None, presenter=None, start_date=None, show_time=None, capacity=None, status=None, overrides=None` | Generates a scheduled dome session with seats, language and dynamic price. |
| **Generate Planetarium Visitor** | `name=None, city=None, visitor_type=None, status=None, overrides=None` | Generates a planetarium visitor profile with interests and membership. |
| **Generate Planetarium Ticket** | `session=None, show=None, visitor=None, ticket_type=None, quantity=None, status=None, overrides=None` | Generates a planetarium ticket order with quantity, fees, VAT and total. |
| **Generate Planetarium School Booking** | `planetarium=None, show=None, school_name=None, students=None, teachers=None, start_date=None, status=None, overrides=None` | Generates a school group booking with students, teachers, price and schedule. |
| **Generate Telescope Viewing Event** | `planetarium=None, target=None, start_date=None, weather=None, status=None, overrides=None` | Generates an outdoor telescope viewing event with target, weather and capacity. |
| **Generate Planetarium Membership** | `planetarium=None, visitor=None, tier=None, months=None, status=None, overrides=None` | Generates a planetarium membership with tier benefits and validity dates. |
| **Generate Planetarium Invoice** | `planetarium=None, ticket=None, school_booking=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled planetarium invoice from tickets, bookings and memberships. |

### 87. Glassblowing Studios — `GlassblowingStudioDataGenerator`

Glassblowing studios, artists, glass pieces, classes, kiln firings, studio rentals, commissions and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/ArtsAndMedia/GlassblowingStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Glassblowing Studio    city=Riyadh
    ${piece}=    Generate Glass Piece    product_type=Vase
    ${class}=    Generate Glassblowing Class    class_type=Beginner
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Glass Product Types** | — | Returns supported glass product types. |
| **Get Glass Techniques** | — | Returns supported glassblowing and kiln-forming techniques. |
| **Get Glass Class Types** | — | Returns supported glassblowing class types. |
| **Generate Glassblowing Studio** | `name=None, city=None, status=None, overrides=None` | Generates a glassblowing studio with equipment, capacity, classes and pricing. |
| **Generate Glass Artist** | `studio=None, name=None, specialty=None, status=None, overrides=None` | Generates a glass artist or instructor profile with specialty and experience. |
| **Generate Glass Piece** | `studio=None, artist=None, product_type=None, technique=None, color=None, status=None, overrides=None` | Generates a glass piece with dimensions, weight, technique and dynamic price. |
| **Generate Glassblowing Class** | `studio=None, instructor=None, class_type=None, capacity=None, start_date=None, hours=None, status=None, overrides=None` | Generates a glassblowing class with schedule, capacity, fees and availability. |
| **Generate Studio Kiln Firing** | `studio=None, load_type=None, duration_hours=None, temperature_c=None, status=None, overrides=None` | Generates a kiln firing record with temperature, energy, cost and cycle details. |
| **Generate Studio Equipment Maintenance** | `studio=None, equipment_type=None, technician=None, start_date=None, status=None, overrides=None` | Generates an equipment maintenance record with cost, parts and next service. |
| **Generate Glass Studio Rental** | `studio=None, artist=None, start_date=None, hours=None, status=None, overrides=None` | Generates a studio rental session with bench, equipment and reconciled total. |
| **Generate Glass Commission** | `studio=None, artist=None, customer_name=None, product_type=None, budget=None, status=None, overrides=None` | Generates a custom glass commission with budget, deposit, milestones and due date. |
| **Generate Glass Studio Invoice** | `studio=None, class_booking=None, rental=None, commission=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled studio invoice from a class, rental or commission. |

### 88. Makerspaces — `MakerspaceDataGenerator`

Makerspaces, members, machines, machine bookings, projects, workshops, maintenance records, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/MakerspaceDataGenerator.py`

**Example:**

```robot
    ${space}=    Generate Makerspace    city=Riyadh
    ${machine}=    Generate Makerspace Machine    machine_type="Laser Cutter"
    ${booking}=    Generate Makerspace Machine Booking    hours=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Makerspace Machine Types** | — | Returns supported makerspace machine types. |
| **Get Makerspace Membership Plans** | — | Returns supported makerspace membership plan names. |
| **Get Makerspace Workshop Categories** | — | Returns supported makerspace workshop categories. |
| **Generate Makerspace** | `name=None, city=None, status=None, overrides=None` | Generates a makerspace with machine inventory, plans, hours and capacity. |
| **Generate Makerspace Member** | `makerspace=None, name=None, plan=None, status=None, overrides=None` | Generates a maker member profile with plan, skills and certifications. |
| **Generate Makerspace Machine** | `makerspace=None, machine_type=None, status=None, overrides=None` | Generates a makerspace machine with specs, hourly rate, certification and availability. |
| **Generate Makerspace Machine Booking** | `makerspace=None, member=None, machine=None, hours=None, days_from_now=None, status=None, overrides=None` | Generates a machine booking with time slot, rate, materials and reconciled total. |
| **Generate Makerspace Project** | `makerspace=None, member=None, project_type=None, budget=None, status=None, overrides=None` | Generates a maker project with stage, budget, materials and target deadline. |
| **Generate Makerspace Workshop** | `makerspace=None, title=None, category=None, instructor=None, seats=None, start_date=None, status=None, overrides=None` | Generates a makerspace workshop with schedule, seats, fees and materials. |
| **Generate Makerspace Equipment Maintenance** | `makerspace=None, machine=None, technician=None, start_date=None, status=None, overrides=None` | Generates a maintenance ticket for makerspace equipment with cost and downtime. |
| **Generate Makerspace Membership** | `makerspace=None, member=None, plan=None, months=None, status=None, overrides=None` | Generates a makerspace membership with plan, fees and validity dates. |
| **Generate Makerspace Invoice** | `makerspace=None, booking=None, workshop=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled makerspace invoice from bookings, workshops or memberships. |

### 89. Community Centers — `CommunityCenterDataGenerator`

Community centers, members, programs, rooms, room bookings, program registrations, volunteers, events, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/PublicServices/CommunityCenterDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Community Center    city=Riyadh
    ${program}=    Generate Community Center Program    category=Education
    ${booking}=    Generate Community Center Room Booking    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Community Center Program Categories** | — | Returns supported community-center program categories. |
| **Get Community Center Room Types** | — | Returns supported community-center room types. |
| **Get Community Center Membership Types** | — | Returns supported community-center membership types. |
| **Generate Community Center** | `name=None, city=None, status=None, overrides=None` | Generates a community center with rooms, programs, amenities and operating hours. |
| **Generate Community Center Member** | `center=None, name=None, membership_type=None, status=None, overrides=None` | Generates a community-center member profile with membership and interests. |
| **Generate Community Center Program** | `center=None, title=None, category=None, sessions=None, capacity=None, fee=None, status=None, overrides=None` | Generates a community-center program with schedule, capacity, instructor and fees. |
| **Generate Community Center Room** | `center=None, room_type=None, capacity=None, status=None, overrides=None` | Generates a bookable community-center room with capacity, rate and equipment. |
| **Generate Community Center Room Booking** | `center=None, room=None, member=None, hours=None, days_from_now=None, status=None, overrides=None` | Generates a room booking with time slot, rate, discount and reconciled total. |
| **Generate Community Center Program Registration** | `center=None, program=None, member=None, status=None, overrides=None` | Generates a program registration with fees, discount, payment and confirmation. |
| **Generate Community Center Volunteer** | `center=None, name=None, skill=None, status=None, overrides=None` | Generates a community-center volunteer profile with skills and availability. |
| **Generate Community Center Event** | `center=None, event_type=None, start_date=None, capacity=None, status=None, overrides=None` | Generates a community-center event with schedule, capacity and fee. |
| **Generate Community Center Membership** | `center=None, member=None, membership_type=None, months=None, status=None, overrides=None` | Generates a community-center membership with type, fee and validity dates. |
| **Generate Community Center Invoice** | `center=None, room_booking=None, registration=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled community-center invoice from bookings, registrations or memberships. |

### 90. Warehouses — `WarehouseDataGenerator`

Warehouses, zones, products, inventory records, inbound shipments, outbound orders, equipment, inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/WarehouseDataGenerator.py`

**Example:**

```robot
    ${warehouse}=    Generate Warehouse    city=Riyadh
    ${zone}=    Generate Warehouse Zone    zone_type="Cold Storage"
    ${order}=    Generate Outbound Order    lines=4    priority=High
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Warehouse Zone Types** | — | Returns supported warehouse zone types. |
| **Get Warehouse Equipment Types** | — | Returns supported warehouse equipment types. |
| **Get Warehouse Product Categories** | — | Returns supported warehouse product categories. |
| **Generate Warehouse** | `name=None, city=None, status=None, overrides=None` | Generates a warehouse facility with zones, docks, capacity and staffing. |
| **Generate Warehouse Zone** | `warehouse=None, zone_type=None, capacity=None, status=None, overrides=None` | Generates a warehouse zone with capacity, occupancy, temperature and equipment. |
| **Generate Warehouse Product** | `warehouse=None, sku=None, category=None, status=None, overrides=None` | Generates a warehouse product with SKU, dimensions, weights, stock and costs. |
| **Generate Warehouse Inventory Record** | `warehouse=None, product=None, zone=None, quantity=None, status=None, overrides=None` | Generates an inventory record with batch, bin location, quantities and value. |
| **Generate Inbound Shipment** | `warehouse=None, supplier_name=None, pallets=None, days_from_now=None, status=None, overrides=None` | Generates an inbound shipment with supplier, pallets, dock, dates and inspection. |
| **Generate Outbound Order** | `warehouse=None, customer_name=None, lines=None, priority=None, status=None, overrides=None` | Generates an outbound order with customer, lines, pick status, shipping and total. |
| **Generate Warehouse Equipment** | `warehouse=None, equipment_type=None, status=None, overrides=None` | Generates warehouse equipment with capacity, battery/usage, service and status. |
| **Generate Warehouse Inspection** | `warehouse=None, zone=None, inspector=None, start_date=None, status=None, overrides=None` | Generates a warehouse inspection with score, findings and corrective actions. |
| **Generate Warehouse Shipment Invoice** | `warehouse=None, order=None, inbound=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled invoice for outbound orders and/or inbound handling. |

### 91. Scuba Diving Centers — `ScubaDivingCenterDataGenerator`

Scuba diving centers, instructors, divers, dive sites, trips, equipment, courses, bookings, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/ScubaDivingCenterDataGenerator.py`

**Example:**

```robot
    ${center}=    Generate Scuba Diving Center    city=Jeddah
    ${site}=    Generate Scuba Dive Site    max_depth_m=18
    ${trip}=    Generate Scuba Dive Trip    capacity=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Scuba Diving Sites** | — | Returns supported scuba dive site names. |
| **Get Scuba Diving Equipment Types** | — | Returns supported scuba equipment types. |
| **Get Scuba Diving Course Types** | — | Returns supported scuba diving course types. |
| **Generate Scuba Diving Center** | `name=None, city=None, status=None, overrides=None` | Generates a scuba diving center with boats, tanks, instructors, prices and services. |
| **Generate Scuba Diving Instructor** | `center=None, name=None, certification_agency=None, status=None, overrides=None` | Generates a scuba instructor profile with certifications, languages and experience. |
| **Generate Scuba Diver** | `center=None, name=None, certification_level=None, status=None, overrides=None` | Generates a diver profile with certification, logged dives and preferences. |
| **Generate Scuba Dive Site** | `center=None, site_name=None, difficulty=None, max_depth_m=None, status=None, overrides=None` | Generates a dive site with depth, difficulty, marine life and conditions. |
| **Generate Scuba Dive Trip** | `center=None, site=None, instructor=None, start_date=None, capacity=None, trip_type=None, status=None, overrides=None` | Generates a dive trip with boat, schedule, capacity, booked seats and price. |
| **Generate Scuba Dive Equipment** | `center=None, equipment_type=None, size=None, status=None, overrides=None` | Generates a rental scuba equipment item with size, condition, rate and deposit. |
| **Generate Scuba Diving Course** | `center=None, instructor=None, course_type=None, capacity=None, start_date=None, status=None, overrides=None` | Generates a diving course with level, dives required, schedule, capacity and fees. |
| **Generate Scuba Diving Booking** | `center=None, trip=None, diver=None, equipment=None, participants=None, status=None, overrides=None` | Generates a dive trip booking with participants, gear rental, fees, VAT and total. |
| **Generate Scuba Diving Membership** | `center=None, diver=None, tier=None, months=None, status=None, overrides=None` | Generates a diving club membership with tier, benefits, fees and validity dates. |
| **Generate Scuba Center Invoice** | `center=None, booking=None, course=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled scuba center invoice from a booking, course and/or membership. |

### 92. Indoor Playgrounds — `IndoorPlaygroundDataGenerator`

Indoor playgrounds, play zones, visitors, passes, birthday party bookings, events, staff, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/IndoorPlaygroundDataGenerator.py`

**Example:**

```robot
    ${playground}=    Generate Indoor Playground    city=Riyadh
    ${zone}=    Generate Play Zone    zone_type="Soft Play"
    ${party}=    Generate Birthday Party Booking    guests=12    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Indoor Playground Zone Types** | — | Returns supported indoor playground zone types. |
| **Get Indoor Playground Party Packages** | — | Returns supported birthday party package names. |
| **Generate Indoor Playground** | `name=None, city=None, status=None, overrides=None` | Generates an indoor playground with zones, capacity, pass prices and amenities. |
| **Generate Play Zone** | `playground=None, zone_type=None, capacity=None, status=None, overrides=None` | Generates a playground zone with capacity, age range, safety rules and rate. |
| **Generate Playground Visitor** | `playground=None, name=None, age=None, guardian_name=None, status=None, overrides=None` | Generates a child visitor profile with guardian contact, age group and visits. |
| **Generate Play Pass** | `playground=None, visitor=None, pass_type=None, duration_hours=None, status=None, overrides=None` | Generates an admission pass with duration, entry/exit times, add-ons and total. |
| **Generate Birthday Party Booking** | `playground=None, visitor=None, package=None, guests=None, hours=None, days_from_now=None, status=None, overrides=None` | Generates a birthday party booking with package, guests, extras, deposit and total. |
| **Generate Playground Event** | `playground=None, event_type=None, start_date=None, capacity=None, status=None, overrides=None` | Generates a playground event with schedule, capacity, fee and staffing. |
| **Generate Playground Membership** | `playground=None, visitor=None, tier=None, months=None, status=None, overrides=None` | Generates a playground membership with tier, fees, discounts and validity. |
| **Generate Playground Staff** | `playground=None, name=None, role=None, status=None, overrides=None` | Generates a playground staff member with role, certifications and shift info. |
| **Generate Indoor Playground Invoice** | `playground=None, pass_record=None, party_booking=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled invoice from passes, party bookings and/or memberships. |

### 93. Leathercraft Studios — `LeathercraftStudioDataGenerator`

Leathercraft studios, artisans, leather hides, finished pieces, classes, tool rentals, commissions, material orders, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/ArtsAndMedia/LeathercraftStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Leathercraft Studio    city=Riyadh
    ${hide}=    Generate Leather Hide    leather_type="Full-grain"
    ${piece}=    Generate Leathercraft Piece    product_type=Wallet
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Leather Product Types** | — | Returns supported leather product types. |
| **Get Leather Techniques** | — | Returns supported leathercraft techniques. |
| **Generate Leathercraft Studio** | `name=None, city=None, status=None, overrides=None` | Generates a leathercraft studio with workbenches, tools, classes and services. |
| **Generate Leathercraft Artisan** | `studio=None, name=None, specialty=None, status=None, overrides=None` | Generates a leathercraft artisan/instructor profile with specialty and experience. |
| **Generate Leather Hide** | `studio=None, leather_type=None, animal=None, area_sqft=None, status=None, overrides=None` | Generates a leather hide record with type, animal, size, color and cost. |
| **Generate Leathercraft Piece** | `studio=None, artisan=None, product_type=None, technique=None, leather=None, status=None, overrides=None` | Generates a finished leather piece with dimensions, labor, price and stock. |
| **Generate Leathercraft Class** | `studio=None, instructor=None, class_type=None, capacity=None, start_date=None, hours=None, status=None, overrides=None` | Generates a leathercraft class with schedule, seats, materials and fee totals. |
| **Generate Leather Tool Rental** | `studio=None, artisan=None, tool_set=None, days=None, start_date=None, status=None, overrides=None` | Generates a tool rental with daily rate, deposit, duration and reconciled total. |
| **Generate Leathercraft Commission** | `studio=None, artisan=None, customer_name=None, product_type=None, budget=None, status=None, overrides=None` | Generates a custom leather commission with budget, deposit, progress and due date. |
| **Generate Leather Material Order** | `studio=None, supplier_name=None, hides=None, days_from_now=None, status=None, overrides=None` | Generates a leather material order with hides, area, cost and delivery dates. |
| **Generate Leather Studio Membership** | `studio=None, artisan=None, tier=None, months=None, status=None, overrides=None` | Generates a studio membership with tier, fees, benefits and validity dates. |
| **Generate Leather Studio Invoice** | `studio=None, class_booking=None, commission=None, material_order=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled invoice from classes, commissions, material orders and memberships. |

### 94. Payment Gateways — `PaymentGatewayDataGenerator`

Payment gateways, merchants, payment intents, refunds, settlements, webhooks, disputes, payouts and gateway invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Finance/PaymentGatewayDataGenerator.py`

**Example:**

```robot
    ${gateway}=    Generate Payment Gateway    gateway_name=HyperPay
    ${merchant}=    Generate Merchant    gateway=${gateway}
    ${intent}=    Generate Gateway Payment Intent    amount=250    currency=SAR
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Payment Gateway Names** | — | Returns supported payment gateway names. |
| **Get Gateway Payment Methods** | — | Returns supported payment methods. |
| **Generate Payment Gateway** | `gateway_name=None, environment=None, status=None, overrides=None` | Generates a payment gateway configuration with methods, fees, limits and features. |
| **Generate Merchant** | `gateway=None, merchant_name=None, category=None, status=None, overrides=None` | Generates a merchant account with fees, limits, settlement cycle and API keys. |
| **Generate Gateway Payment Intent** | `gateway=None, merchant=None, amount=None, currency=None, payment_method=None, status=None, overrides=None` | Generates a payment intent with amount, fee, net amount, auth details and status. |
| **Generate Payment Refund** | `intent=None, amount=None, reason=None, status=None, overrides=None` | Generates a full or partial refund linked to a payment intent. |
| **Generate Payment Settlement** | `gateway=None, merchant=None, days_from_now=None, transaction_count=None, status=None, overrides=None` | Generates a settlement batch with transactions, fees, refunds and net payout. |
| **Generate Payment Webhook** | `gateway=None, intent=None, event_type=None, status=None, overrides=None` | Generates a payment webhook delivery with payload metadata and retries. |
| **Generate Payment Dispute** | `intent=None, reason=None, amount=None, status=None, overrides=None` | Generates a payment dispute/chargeback with reason, evidence deadline and stage. |
| **Generate Payment Payout** | `merchant=None, settlement=None, amount=None, status=None, overrides=None` | Generates a payout to a merchant bank account with fee and net amount. |
| **Generate Payment Gateway Invoice** | `merchant=None, settlement=None, gateway=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled gateway fee invoice from settlement records. |

### 95. Security Services — `SecurityServicesDataGenerator`

Security firms, clients, guards, sites, shifts, patrols, incidents, alarm events, contracts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Business/SecurityServicesDataGenerator.py`

**Example:**

```robot
    ${firm}=    Generate Security Firm    city=Riyadh
    ${site}=    Generate Security Site    site_name="Head Office"
    ${incident}=    Generate Security Guard Incident    incident_type=Theft
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Security Service Types** | — | Returns supported security service types. |
| **Get Security Incident Types** | — | Returns supported security incident types. |
| **Generate Security Firm** | `name=None, city=None, status=None, overrides=None` | Generates a security services firm with licenses, staff, vehicles and coverage. |
| **Generate Security Client** | `firm=None, company_name=None, industry=None, status=None, overrides=None` | Generates a security client company with industry, contact and billing details. |
| **Generate Security Guard** | `firm=None, name=None, license_type=None, status=None, overrides=None` | Generates a security guard profile with license, training, shift and site assignment. |
| **Generate Security Site** | `firm=None, client=None, site_name=None, site_type=None, status=None, overrides=None` | Generates a guarded security site with access points, risk level and staffing requirements. |
| **Generate Security Shift** | `firm=None, guard=None, site=None, shift_type=None, start_date=None, status=None, overrides=None` | Generates a guard shift with schedule, hours, patrols, overtime and total pay. |
| **Generate Security Patrol** | `firm=None, guard=None, site=None, shift=None, start_time=None, route=None, status=None, overrides=None` | Generates a patrol record with route, checkpoints, duration and incidents. |
| **Generate Security Guard Incident** | `firm=None, site=None, guard=None, incident_type=None, days_from_now=None, status=None, overrides=None` | Generates a security incident report with severity, timeline, report and follow-up. |
| **Generate Alarm Event** | `firm=None, site=None, alarm_type=None, response_minutes=None, status=None, overrides=None` | Generates an alarm event with trigger, response timing, guard dispatch and resolution. |
| **Generate Security Contract** | `firm=None, client=None, service_type=None, guards=None, months=None, status=None, overrides=None` | Generates a security services contract with staffing, rates, SLA and total value. |
| **Generate Security Services Invoice** | `firm=None, contract=None, incident=None, extra_hours=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled security services invoice for a contract and extra hours. |

### 96. Language Schools — `LanguageSchoolDataGenerator`

Language schools, teachers, students, courses, class sessions, enrollments, placement tests, certificates and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/LanguageSchoolDataGenerator.py`

**Example:**

```robot
    ${school}=    Generate Language School    city=Riyadh
    ${course}=    Generate Language Course    language=English    level=B1
    ${enrollment}=    Generate Language Student Enrollment    course=${course}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Language School Languages** | — | Returns supported languages offered by the school. |
| **Get Language School Course Types** | — | Returns supported language course types. |
| **Get Language School Levels** | — | Returns supported language proficiency levels. |
| **Generate Language School** | `name=None, city=None, status=None, overrides=None` | Generates a language school with languages, courses, teachers, classrooms and pricing. |
| **Generate Language Teacher** | `school=None, name=None, language=None, status=None, overrides=None` | Generates a language teacher profile with languages, certifications and schedule. |
| **Generate Language Student** | `school=None, name=None, language=None, level=None, status=None, overrides=None` | Generates a language student profile with language, level, goal and enrollment history. |
| **Generate Language Course** | `school=None, language=None, course_type=None, level=None, sessions=None, capacity=None, fee=None, status=None, overrides=None` | Generates a language course with schedule, sessions, capacity and pricing. |
| **Generate Language Class Session** | `school=None, course=None, teacher=None, start_date=None, start_time=None, duration_minutes=None, status=None, overrides=None` | Generates a class session with schedule, teacher, room, capacity and attendance. |
| **Generate Language Student Enrollment** | `school=None, course=None, student=None, status=None, overrides=None` | Generates a course enrollment with discount, materials, VAT, total and payment status. |
| **Generate Language Placement Test** | `school=None, student=None, language=None, score=None, status=None, overrides=None` | Generates a placement test result with score, assigned level, duration and recommendations. |
| **Generate Language Certificate** | `school=None, student=None, course=None, status=None, overrides=None` | Generates a course completion certificate with grade, issue date and verification. |
| **Generate Language School Invoice** | `school=None, enrollment=None, placement_test=None, certificate_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled language-school invoice from enrollments and optional fees. |

### 97. Surf Schools — `SurfSchoolDataGenerator`

Surf schools, instructors, students, surfboards, lessons, camps, surf condition reports, bookings, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SurfSchoolDataGenerator.py`

**Example:**

```robot
    ${school}=    Generate Surf School    city=Jeddah
    ${board}=    Generate Surf Board    board_type=Longboard
    ${lesson}=    Generate Surf Lesson    capacity=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Surf School Levels** | — | Returns supported surf skill levels. |
| **Get Surf School Board Types** | — | Returns supported surfboard types. |
| **Get Surf School Class Types** | — | Returns supported surf class types. |
| **Generate Surf School** | `name=None, city=None, status=None, overrides=None` | Generates a surf school with beaches, boards, instructors, classes and prices. |
| **Generate Surf Instructor** | `school=None, name=None, level=None, status=None, overrides=None` | Generates a surf instructor profile with certification, levels taught and experience. |
| **Generate Surf Student** | `school=None, name=None, level=None, status=None, overrides=None` | Generates a surf student profile with level, goals, visits and skills. |
| **Generate Surf Board** | `school=None, board_type=None, length_ft=None, status=None, overrides=None` | Generates a surfboard inventory item with dimensions, volume, rental rate and condition. |
| **Generate Surf Lesson** | `school=None, instructor=None, class_type=None, start_date=None, start_time=None, duration_minutes=None, capacity=None, status=None, overrides=None` | Generates a surf lesson with schedule, instructor, capacity, equipment and price. |
| **Generate Surf Camp** | `school=None, instructor=None, start_date=None, days=None, capacity=None, status=None, overrides=None` | Generates a surf camp with duration, schedule, accommodation, meals and pricing. |
| **Generate Surf Condition Report** | `school=None, beach=None, report_date=None, wave_height_m=None, wind=None, status=None, overrides=None` | Generates a surf condition report with waves, wind, tide, temperature and rating. |
| **Generate Surf Lesson Booking** | `school=None, lesson=None, student=None, board=None, participants=None, status=None, overrides=None` | Generates a surf lesson booking with participants, board rental, fees, VAT and total. |
| **Generate Surf School Membership** | `school=None, student=None, tier=None, months=None, status=None, overrides=None` | Generates a surf school membership with tier, fees, benefits and validity dates. |
| **Generate Surf School Invoice** | `school=None, booking=None, camp=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled surf-school invoice from bookings, camps and memberships. |

### 98. Butterfly Gardens — `ButterflyGardenDataGenerator`

Butterfly gardens, species population records, zones, visitors, tickets, guided tours, release events, school programs, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ButterflyGardenDataGenerator.py`

**Example:**

```robot
    ${garden}=    Generate Butterfly Garden    city=Riyadh
    ${species}=    Generate Butterfly Species Record    count=120
    ${ticket}=    Generate Butterfly Garden Ticket    quantity=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Butterfly Species** | — | Returns supported butterfly species names. |
| **Get Butterfly Garden Zones** | — | Returns supported butterfly garden zone types. |
| **Get Butterfly Garden Tour Types** | — | Returns supported guided tour types. |
| **Generate Butterfly Garden** | `name=None, city=None, status=None, overrides=None` | Generates a butterfly garden with zones, species, capacity, prices and amenities. |
| **Generate Butterfly Species Record** | `garden=None, species=None, count=None, status=None, overrides=None` | Generates a species population record with wingspan, lifespan, host plants and status. |
| **Generate Butterfly Garden Zone** | `garden=None, zone_type=None, capacity=None, status=None, overrides=None` | Generates a garden zone with area, climate settings, plant and species counts. |
| **Generate Butterfly Garden Visitor** | `garden=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a visitor profile with type, interests, visits and contact details. |
| **Generate Butterfly Garden Ticket** | `garden=None, visitor=None, ticket_type=None, quantity=None, date=None, status=None, overrides=None` | Generates a ticket order with quantity, pricing, booking fee, VAT and total. |
| **Generate Butterfly Guided Tour** | `garden=None, guide=None, tour_type=None, start_date=None, start_time=None, capacity=None, status=None, overrides=None` | Generates a guided tour with guide, schedule, capacity, price and availability. |
| **Generate Butterfly Release Event** | `garden=None, species=None, butterflies_count=None, date=None, status=None, overrides=None` | Generates a butterfly release event with species, quantity, schedule and price. |
| **Generate Butterfly Garden School Program** | `garden=None, school_name=None, students=None, date=None, status=None, overrides=None` | Generates a school program booking with students, schedule, fee and education extras. |
| **Generate Butterfly Garden Membership** | `garden=None, visitor=None, tier=None, months=None, status=None, overrides=None` | Generates a garden membership with tier, benefits, fees and validity dates. |
| **Generate Butterfly Garden Invoice** | `garden=None, ticket=None, tour_booking=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled garden invoice from tickets, tours and/or memberships. |

### 99. Blacksmith Forges — `BlacksmithForgeDataGenerator`

Blacksmith forges, blacksmiths, metal stock, forged pieces, classes, tool rentals, commissions, material orders, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/ArtsAndMedia/BlacksmithForgeDataGenerator.py`

**Example:**

```robot
    ${forge}=    Generate Blacksmith Forge    city=Riyadh
    ${metal}=    Generate Forge Metal Stock    metal_type="Damascus Steel"
    ${piece}=    Generate Forged Piece    product_type=Knife
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Forge Product Types** | — | Returns supported forged product types. |
| **Get Forge Techniques** | — | Returns supported blacksmithing techniques. |
| **Generate Blacksmith Forge** | `name=None, city=None, status=None, overrides=None` | Generates a blacksmith forge with stations, hammers, fuel, classes and services. |
| **Generate Blacksmith** | `forge=None, name=None, specialty=None, status=None, overrides=None` | Generates a blacksmith/artisan profile with specialty, certifications and experience. |
| **Generate Forge Metal Stock** | `forge=None, metal_type=None, weight_kg=None, status=None, overrides=None` | Generates a metal stock record with form, grade, dimensions, weight and cost. |
| **Generate Forged Piece** | `forge=None, blacksmith=None, product_type=None, technique=None, metal=None, status=None, overrides=None` | Generates a forged piece with dimensions, weight, labor, price and inventory. |
| **Generate Forge Class** | `forge=None, instructor=None, class_type=None, capacity=None, start_date=None, hours=None, status=None, overrides=None` | Generates a forge class with schedule, capacity, fees, materials and safety rules. |
| **Generate Forge Tool Rental** | `forge=None, blacksmith=None, tool_set=None, days=None, start_date=None, status=None, overrides=None` | Generates a tool rental with daily rate, deposit, duration, discount and total. |
| **Generate Forge Commission** | `forge=None, blacksmith=None, customer_name=None, product_type=None, budget=None, status=None, overrides=None` | Generates a custom forge commission with budget, deposit, progress and due date. |
| **Generate Forge Material Order** | `forge=None, supplier_name=None, metal_type=None, weight_kg=None, days_from_now=None, status=None, overrides=None` | Generates a metal material order with weight, cost, shipping, VAT and delivery. |
| **Generate Forge Membership** | `forge=None, blacksmith=None, tier=None, months=None, status=None, overrides=None` | Generates a forge membership with tier, fees, benefits and validity dates. |
| **Generate Forge Invoice** | `forge=None, class_booking=None, commission=None, material_order=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled forge invoice from classes, commissions, orders and memberships. |

### 100. Cable Cars — `CableCarDataGenerator`

Cable car systems, stations, cabins, rides, tickets, operators, maintenance records, safety inspections, passes and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/CableCarDataGenerator.py`

**Example:**

```robot
    ${system}=    Generate Cable Car System    city=AlUla
    ${station}=    Generate Cable Car Station    elevation_m=1200
    ${ride}=    Generate Cable Car Ride    passengers=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cable Car Routes** | — | Returns supported cable car route types. |
| **Get Cable Car Cabin Types** | — | Returns supported cable car cabin types. |
| **Get Cable Car Pass Types** | — | Returns supported passenger pass types. |
| **Generate Cable Car System** | `name=None, city=None, route=None, status=None, overrides=None` | Generates a cable car system with route, stations, cabins, capacity and ticket prices. |
| **Generate Cable Car Station** | `system=None, station_name=None, elevation_m=None, status=None, overrides=None` | Generates a cable car station with elevation, platforms, amenities and operating status. |
| **Generate Cable Car Cabin** | `system=None, cabin_code=None, cabin_type=None, capacity=None, status=None, overrides=None` | Generates a cable car cabin with type, capacity, specs, condition and inspection dates. |
| **Generate Cable Car Ride** | `system=None, cabin=None, operator=None, start_station=None, end_station=None, trip_date=None, departure_time=None, passengers=None, status=None, overrides=None` | Generates a cable car ride with stations, departure/arrival, duration, passengers and operator. |
| **Generate Cable Car Ticket** | `system=None, ticket_type=None, quantity=None, trip_date=None, start_station=None, end_station=None, status=None, overrides=None` | Generates a cable car ticket order with ticket type, quantity, fees, VAT and total. |
| **Generate Cable Car Operator** | `system=None, name=None, shift=None, license_type=None, status=None, overrides=None` | Generates a cable car operator/staff profile with license, shift and experience. |
| **Generate Cable Car Maintenance** | `system=None, cabin=None, maintenance_type=None, technician=None, start_date=None, status=None, overrides=None` | Generates a maintenance record with type, technician, cost, downtime and next due date. |
| **Generate Cable Car Safety Inspection** | `system=None, cabin=None, inspector=None, start_date=None, status=None, overrides=None` | Generates a safety inspection with score, findings, certificate and next due date. |
| **Generate Cable Car Pass** | `system=None, pass_holder=None, pass_type=None, days=None, start_date=None, status=None, overrides=None` | Generates a reusable cable car pass with validity, holder, price and QR code. |
| **Generate Cable Car Invoice** | `system=None, ticket=None, pass_record=None, group_booking=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cable car invoice from tickets, passes and group bookings. |

### 101. Coding Bootcamps — `CodingBootcampDataGenerator`

Coding bootcamps, instructors, students, cohorts, course modules, projects, enrollments, certificates, demo days and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Education/CodingBootcampDataGenerator.py`

**Example:**

```robot
    ${bootcamp}=    Generate Coding Bootcamp    city=Riyadh
    ${cohort}=    Generate Bootcamp Cohort    track="Web Development"
    ${enrollment}=    Generate Bootcamp Enrollment    cohort=${cohort}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Coding Bootcamp Tracks** | — | Returns supported coding bootcamp tracks. |
| **Get Coding Bootcamp Formats** | — | Returns supported bootcamp delivery formats. |
| **Generate Coding Bootcamp** | `name=None, city=None, status=None, overrides=None` | Generates a coding bootcamp with tracks, cohorts, instructors, career services and pricing. |
| **Generate Bootcamp Instructor** | `bootcamp=None, name=None, track=None, status=None, overrides=None` | Generates a bootcamp instructor profile with track, skills, experience and rating. |
| **Generate Bootcamp Student** | `bootcamp=None, name=None, track=None, status=None, overrides=None` | Generates a bootcamp student profile with track, background, goals and progress. |
| **Generate Bootcamp Cohort** | `bootcamp=None, track=None, format=None, instructor=None, start_date=None, capacity=None, status=None, overrides=None` | Generates a cohort with track, format, schedule, instructor, capacity, dates and price. |
| **Generate Bootcamp Course Module** | `bootcamp=None, cohort=None, title=None, week=None, hours=None, status=None, overrides=None` | Generates a course module with week number, topics, hours and delivery mode. |
| **Generate Bootcamp Project** | `bootcamp=None, student=None, cohort=None, title=None, stack=None, status=None, overrides=None` | Generates a capstone/student project with stack, sprint, grade and repository metadata. |
| **Generate Bootcamp Enrollment** | `bootcamp=None, cohort=None, student=None, status=None, overrides=None` | Generates an enrollment with tuition, discount, deposit, VAT, paid amount and balance. |
| **Generate Bootcamp Certificate** | `bootcamp=None, student=None, cohort=None, status=None, overrides=None` | Generates a graduation certificate with track, grade, credential URL and verification. |
| **Generate Bootcamp Demo Day** | `bootcamp=None, cohort=None, start_date=None, capacity=None, status=None, overrides=None` | Generates a demo day event with schedule, venue, presenters, partners and capacity. |
| **Generate Coding Bootcamp Invoice** | `bootcamp=None, enrollment=None, certificate_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled bootcamp invoice from enrollments and optional fees. |

### 102. Farmers Markets — `FarmersMarketDataGenerator`

Farmers markets, vendors, stalls, products, stall bookings, visitors, events, vendor permits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Commerce/FarmersMarketDataGenerator.py`

**Example:**

```robot
    ${market}=    Generate Farmers Market    city=Riyadh    day_of_week=Friday
    ${vendor}=    Generate Market Vendor    stall_type=Honey
    ${booking}=    Generate Stall Booking    weeks=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Farmers Market Stall Types** | — | Returns supported market stall types. |
| **Get Farmers Market Product Categories** | — | Returns supported market product categories. |
| **Get Farmers Market Event Types** | — | Returns supported market event types. |
| **Generate Farmers Market** | `name=None, city=None, day_of_week=None, status=None, overrides=None` | Generates a farmers market with location, days, stalls, vendors, services and fees. |
| **Generate Market Vendor** | `market=None, vendor_name=None, stall_type=None, status=None, overrides=None` | Generates a market vendor profile with stall type, products, certifications and rating. |
| **Generate Market Stall** | `market=None, vendor=None, stall_type=None, size_m=None, status=None, overrides=None` | Generates a market stall with size, location, amenities, weekly fee and status. |
| **Generate Market Product** | `market=None, vendor=None, category=None, price_per_kg=None, unit=None, status=None, overrides=None` | Generates a market product with category, unit, price, origin, stock and organic flag. |
| **Generate Stall Booking** | `market=None, stall=None, vendor=None, weeks=None, start_date=None, status=None, overrides=None` | Generates a stall booking with duration, fee, discount, VAT, total and deposit. |
| **Generate Market Visitor** | `market=None, name=None, status=None, overrides=None` | Generates a market visitor profile with preferences, visits and loyalty points. |
| **Generate Market Event** | `market=None, event_type=None, start_date=None, capacity=None, status=None, overrides=None` | Generates a market event with schedule, capacity, activities, entry fee and vendors. |
| **Generate Market Vendor Permit** | `market=None, vendor=None, permit_type=None, start_date=None, status=None, overrides=None` | Generates a market vendor permit with type, number, fees, expiry and requirements. |
| **Generate Farmers Market Invoice** | `market=None, booking=None, permit=None, penalty=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled farmers-market invoice from stall bookings, permits and penalties. |

### 103. Olive Oil Mills — `OliveOilMillDataGenerator`

Olive-oil mills, farmers, groves, olive batches, pressing runs, oil lots, tastings, certifications, orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/OliveOilMillDataGenerator.py`

**Example:**

```robot
    ${mill}=    Generate Olive Oil Mill    city=AlUla
    ${batch}=    Generate Olive Batch    variety=Nabali
    ${lot}=    Generate Olive Oil Lot    grade="Extra Virgin"
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Olive Oil Mill Grades** | — | Returns supported olive oil grades. |
| **Get Olive Oil Mill Press Methods** | — | Returns supported olive pressing methods. |
| **Generate Olive Oil Mill** | `name=None, city=None, status=None, overrides=None` | Generates an olive-oil mill with capacity, press lines, storage, services and prices. |
| **Generate Olive Farmer** | `mill=None, name=None, variety=None, status=None, overrides=None` | Generates an olive farmer/grower profile linked to a mill. |
| **Generate Olive Grove** | `mill=None, farmer=None, variety=None, status=None, overrides=None` | Generates an olive grove with area, trees, planting year, irrigation and yield. |
| **Generate Olive Batch** | `mill=None, farmer=None, grove=None, variety=None, weight_kg=None, oil_yield_percent=None, status=None, overrides=None` | Generates an olive batch with weight, variety, yield and estimated oil volume. |
| **Generate Olive Pressing Run** | `mill=None, batch=None, press_method=None, start_date=None, hours=None, status=None, overrides=None` | Generates a pressing run with input weight, output oil liters, yield and temperature. |
| **Generate Olive Oil Lot** | `mill=None, pressing=None, grade=None, bottle_size_liters=None, status=None, overrides=None` | Generates an oil lot with grade, acidity, volume, bottles, price and inventory status. |
| **Generate Olive Oil Tasting** | `mill=None, lot=None, guests=None, date=None, status=None, overrides=None` | Generates an olive-oil tasting session with guests, fee, flavors and rating. |
| **Generate Olive Oil Certification** | `mill=None, lot=None, certification_type=None, issue_date=None, status=None, overrides=None` | Generates a certification record with lab results, validity and fee. |
| **Generate Olive Oil Order** | `mill=None, lot=None, quantity_liters=None, status=None, overrides=None` | Generates an olive-oil order with quantity, unit price, shipping, VAT and total. |
| **Generate Olive Oil Mill Invoice** | `mill=None, order=None, tasting=None, certification=None, pressing_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled olive-mill invoice from orders, tastings, certifications and pressing fees. |

### 104. Sleep Clinics — `SleepClinicDataGenerator`

Sleep clinics, physicians, patients, sleep studies, CPAP devices, treatment plans, appointments, rentals, follow-ups and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/SleepClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Sleep Clinic    city=Riyadh
    ${study}=    Generate Sleep Study    duration_hours=7
    ${device}=    Generate CPAP Device    pressure_cmh2o=10
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Sleep Clinic Study Types** | — | Returns supported sleep-study types. |
| **Get Sleep Clinic Device Types** | — | Returns supported sleep-therapy device types. |
| **Generate Sleep Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a sleep clinic with rooms, beds, physicians, study types, equipment and prices. |
| **Generate Sleep Physician** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a sleep physician profile with specialty, certifications, languages and rating. |
| **Generate Sleep Patient** | `clinic=None, name=None, age_group=None, status=None, overrides=None` | Generates a sleep patient profile with symptoms, risk factors, BMI and referral. |
| **Generate Sleep Study** | `clinic=None, patient=None, physician=None, study_type=None, start_date=None, duration_hours=None, apnea_hypopnea_index=None, status=None, overrides=None` | Generates a sleep study with schedule, sleep metrics, diagnosis and cost. |
| **Generate CPAP Device** | `clinic=None, device_type=None, pressure_cmh2o=None, status=None, overrides=None` | Generates a CPAP/therapy device with serial, pressure, mask, rental rate and maintenance. |
| **Generate Sleep Treatment Plan** | `clinic=None, patient=None, physician=None, study=None, plan_type=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with type, duration, visits, monthly cost and total cost. |
| **Generate Sleep Clinic Appointment** | `clinic=None, patient=None, physician=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates a clinic appointment with schedule, duration, copay and status. |
| **Generate CPAP Rental** | `clinic=None, device=None, patient=None, months=None, start_date=None, status=None, overrides=None` | Generates a CPAP rental with duration, monthly rate, deposit, VAT and total. |
| **Generate Sleep Clinic Follow Up** | `clinic=None, patient=None, physician=None, plan=None, date=None, status=None, overrides=None` | Generates a follow-up visit with adherence, symptom score and next visit date. |
| **Generate Sleep Clinic Invoice** | `clinic=None, study=None, appointment=None, cpap_rental=None, plan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled sleep-clinic invoice from studies, appointments, rentals and plans. |

### 105. Septic Tank Services — `SepticTankDataGenerator`

Septic service companies, technicians, customers, tanks, drain fields, service calls, inspections, pump-outs, permits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/SepticTankDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Septic Service Company    city=Riyadh
    ${tank}=    Generate Septic Tank    capacity_gallons=1500
    ${pump}=    Generate Septic Pump Out    tank=${tank}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Septic Tank Types** | — | Returns supported septic tank types. |
| **Get Septic Service Types** | — | Returns supported septic service call types. |
| **Generate Septic Service Company** | `name=None, city=None, status=None, overrides=None` | Generates a septic service company with trucks, crews, services, licenses and pricing. |
| **Generate Septic Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a septic technician profile with certifications, truck assignment and experience. |
| **Generate Septic Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a septic customer profile with property type, address, contact and service plan. |
| **Generate Septic Tank** | `company=None, customer=None, tank_type=None, capacity_gallons=None, status=None, overrides=None` | Generates a septic tank with type, capacity, install date, last pump-out and next due date. |
| **Generate Septic Drain Field** | `company=None, tank=None, field_type=None, status=None, overrides=None` | Generates a drain field with type, area, lines, age, condition and last inspection. |
| **Generate Septic Service Call** | `company=None, technician=None, tank=None, service_type=None, start_date=None, hours=None, status=None, overrides=None` | Generates a service call with schedule, duration, labor, materials, VAT and total. |
| **Generate Septic Inspection** | `company=None, tank=None, drain_field=None, inspector=None, start_date=None, status=None, overrides=None` | Generates a septic inspection with score, findings, pass/fail result and next due date. |
| **Generate Septic Pump Out** | `company=None, tank=None, technician=None, gallons=None, start_date=None, status=None, overrides=None` | Generates a pump-out with gallons pumped, disposal fee, labor, VAT and total. |
| **Generate Septic Permit** | `company=None, tank=None, permit_type=None, issue_date=None, status=None, overrides=None` | Generates a septic permit with type, authority, fees, VAT, issue and expiry dates. |
| **Generate Septic Invoice** | `company=None, service_call=None, pump_out=None, inspection=None, permit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled septic invoice from service calls, pump-outs, inspections and permits. |

### 106. Foundries — `FoundryDataGenerator`

Metal foundries, furnaces, alloy batches, patterns, castings, orders, quality inspections, maintenance, certifications and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Industrial/FoundryDataGenerator.py`

**Example:**

```robot
    ${foundry}=    Generate Foundry    city=Riyadh
    ${casting}=    Generate Foundry Casting    quantity=100
    ${inspection}=    Generate Foundry Inspection    casting=${casting}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Foundry Alloys** | — | Returns supported foundry alloys. |
| **Get Foundry Casting Processes** | — | Returns supported metal casting processes. |
| **Generate Foundry** | `name=None, city=None, status=None, overrides=None` | Generates a metal foundry with furnaces, capacity, processes, alloys, certifications and services. |
| **Generate Foundry Furnace** | `foundry=None, furnace_type=None, capacity_kg=None, status=None, overrides=None` | Generates a foundry furnace with type, capacity, temperature, fuel, lining and service dates. |
| **Generate Foundry Alloy Batch** | `foundry=None, furnace=None, alloy=None, weight_kg=None, status=None, overrides=None` | Generates a melt/alloy batch with heat number, charge weight, temperature, cost and chemistry. |
| **Generate Foundry Pattern** | `foundry=None, part_type=None, pattern_material=None, status=None, overrides=None` | Generates a pattern/tooling record with material, cavities, dimensions, life cycles and cost. |
| **Generate Foundry Casting** | `foundry=None, batch=None, pattern=None, process=None, quantity=None, status=None, overrides=None` | Generates a casting production record with quantity, weights, yield, defects, scrap and price. |
| **Generate Foundry Order** | `foundry=None, casting=None, quantity=None, status=None, overrides=None` | Generates a customer order with quantity, unit price, shipping, VAT and total. |
| **Generate Foundry Inspection** | `foundry=None, casting=None, inspection_method=None, checked_units=None, status=None, overrides=None` | Generates a quality inspection with checked/passed/failed units, findings and result. |
| **Generate Foundry Maintenance** | `foundry=None, furnace=None, maintenance_type=None, start_date=None, status=None, overrides=None` | Generates furnace maintenance with downtime, labor, parts, total cost and next service date. |
| **Generate Foundry Certification** | `foundry=None, certification_type=None, issue_date=None, status=None, overrides=None` | Generates a foundry certification/audit record with scope, score, dates and fee. |
| **Generate Foundry Invoice** | `foundry=None, order=None, maintenance=None, certification=None, machining_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled foundry invoice from orders, maintenance, certifications and machining fees. |

### 107. Fire Departments — `FireDepartmentDataGenerator`

Fire departments, stations, firefighters, trucks, incidents, inspections, training, permits, hydrants and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/PublicServices/FireDepartmentDataGenerator.py`

**Example:**

```robot
    ${department}=    Generate Fire Department    city=Riyadh
    ${incident}=    Generate Fire Incident    incident_type=Fire
    ${truck}=    Generate Fire Truck    truck_type=Engine
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fire Department Incident Types** | — | Returns supported fire incident types. |
| **Get Fire Department Truck Types** | — | Returns supported fire truck types. |
| **Generate Fire Department** | `name=None, city=None, status=None, overrides=None` | Generates a fire department with stations, crews, fleet, coverage, services and ratings. |
| **Generate Fire Station** | `department=None, station_name=None, district=None, status=None, overrides=None` | Generates a fire station with district, bays, crew, equipment, coverage and response time. |
| **Generate Firefighter** | `department=None, station=None, name=None, rank=None, status=None, overrides=None` | Generates a firefighter profile with rank, certifications, shift, experience and contact. |
| **Generate Fire Truck** | `department=None, station=None, truck_type=None, year=None, status=None, overrides=None` | Generates a fire truck with type, capacity, mileage, maintenance dates and status. |
| **Generate Fire Incident** | `department=None, station=None, truck=None, incident_type=None, severity=None, incident_date=None, status=None, overrides=None` | Generates a fire incident with severity, response times, dispatched units, damage and status. |
| **Generate Fire Inspection** | `department=None, station=None, inspector=None, building_type=None, inspection_date=None, status=None, overrides=None` | Generates a fire-safety inspection with violations, score, result and re-inspection date. |
| **Generate Fire Training** | `department=None, station=None, instructor=None, topic=None, start_date=None, hours=None, attendees=None, status=None, overrides=None` | Generates a training session with topic, hours, attendees, pass rate and costs. |
| **Generate Fire Permit** | `department=None, permit_type=None, issue_date=None, status=None, overrides=None` | Generates a fire-safety permit with type, authority, fees, VAT and validity dates. |
| **Generate Fire Hydrant** | `department=None, station=None, flow_rate_gpm=None, status=None, overrides=None` | Generates a fire hydrant with location, type, flow, pressure, inspection and status. |
| **Generate Fire Department Invoice** | `department=None, permit=None, inspection=None, training=None, event_standby_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled fire-department invoice from permits, inspections, training and standby fees. |

### 108. Wind Farms — `WindFarmDataGenerator`

Wind farms, turbines, technicians, production reports, maintenance, inspections, power agreements, incidents, curtailment events and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Environment/WindFarmDataGenerator.py`

**Example:**

```robot
    ${farm}=    Generate Wind Farm    city=Tabuk
    ${turbine}=    Generate Wind Turbine    rated_mw=3.6
    ${report}=    Generate Wind Production Report    turbine=${turbine}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Wind Farm Turbine Models** | — | Returns supported wind turbine models. |
| **Get Wind Farm Maintenance Types** | — | Returns supported wind-turbine maintenance types. |
| **Generate Wind Farm** | `name=None, city=None, turbine_count=None, status=None, overrides=None` | Generates a wind farm with turbines, capacity, grid connection, PPA and revenue. |
| **Generate Wind Turbine** | `farm=None, model=None, rated_mw=None, status=None, overrides=None` | Generates a wind turbine with model, rating, location, hours, condition and service dates. |
| **Generate Wind Technician** | `farm=None, name=None, specialty=None, status=None, overrides=None` | Generates a wind technician profile with certifications, specialty, shift, experience and rating. |
| **Generate Wind Production Report** | `farm=None, turbine=None, report_date=None, wind_speed_ms=None, capacity_factor_percent=None, status=None, overrides=None` | Generates a daily production report with wind speed, capacity factor, output, availability and revenue. |
| **Generate Wind Maintenance** | `farm=None, turbine=None, technician=None, maintenance_type=None, start_date=None, duration_hours=None, status=None, overrides=None` | Generates a maintenance work order with downtime, cost, parts, lost generation and next due date. |
| **Generate Wind Inspection** | `farm=None, turbine=None, inspection_date=None, status=None, overrides=None` | Generates a turbine inspection with blade/gearbox scores, findings, result and next due date. |
| **Generate Wind Power Agreement** | `farm=None, buyer=None, tariff_sar_per_mwh=None, start_date=None, term_years=None, status=None, overrides=None` | Generates a wind power purchase agreement with tariff, term, guaranteed volume and annual value. |
| **Generate Wind Incident** | `farm=None, turbine=None, incident_type=None, occurred_date=None, severity=None, status=None, overrides=None` | Generates a wind-farm incident with severity, downtime, lost generation and repair estimate. |
| **Generate Wind Curtailment Event** | `farm=None, turbine=None, event_date=None, hours=None, reason=None, status=None, overrides=None` | Generates a curtailment event with hours, lost generation, compensation and grid status. |
| **Generate Wind Farm Invoice** | `farm=None, agreement=None, production_report=None, maintenance=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled wind-farm invoice from power agreements, production, maintenance and fees. |

### 109. Monorail Systems — `MonorailDataGenerator`

Monorail systems, lines, stations, trains, drivers, trips, tickets, maintenance, safety inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Transport/MonorailDataGenerator.py`

**Example:**

```robot
    ${system}=    Generate Monorail System    city=Riyadh
    ${line}=    Generate Monorail Line    stations=8
    ${ticket}=    Generate Monorail Ticket    quantity=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Monorail Line Types** | — | Returns supported monorail line types. |
| **Get Monorail Train Types** | — | Returns supported monorail train types. |
| **Generate Monorail System** | `name=None, city=None, status=None, overrides=None` | Generates a monorail system with lines, stations, trains, capacity and ticket pricing. |
| **Generate Monorail Line** | `system=None, line_type=None, stations=None, length_km=None, status=None, overrides=None` | Generates a monorail line with stations, length, travel time and headway. |
| **Generate Monorail Station** | `system=None, station_name=None, platforms=None, status=None, overrides=None` | Generates a monorail station with platforms, amenities, passenger flow and status. |
| **Generate Monorail Train** | `system=None, line=None, train_type=None, cars=None, year=None, status=None, overrides=None` | Generates a monorail train with cars, capacity, mileage, maintenance and status. |
| **Generate Monorail Driver** | `system=None, name=None, license_class=None, shift=None, status=None, overrides=None` | Generates a monorail driver/operator with license, certifications, shift and experience. |
| **Generate Monorail Trip** | `system=None, line=None, train=None, driver=None, trip_date=None, departure_time=None, passengers=None, status=None, overrides=None` | Generates a monorail trip with schedule, arrival time, passenger load and occupancy. |
| **Generate Monorail Ticket** | `system=None, ticket_type=None, quantity=None, travel_date=None, status=None, overrides=None` | Generates a monorail ticket order with type, quantity, fees, VAT and total. |
| **Generate Monorail Maintenance** | `system=None, train=None, maintenance_type=None, start_date=None, hours=None, status=None, overrides=None` | Generates train maintenance with type, downtime, labor, parts, cost and next due date. |
| **Generate Monorail Safety Inspection** | `system=None, train=None, inspection_date=None, status=None, overrides=None` | Generates a safety inspection with score, findings, result and next inspection date. |
| **Generate Monorail Invoice** | `system=None, ticket=None, maintenance=None, group_booking_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled monorail invoice from tickets, maintenance and group fees. |

### 110. Circuses — `CircusDataGenerator`

Circuses, performers, shows, seat sections, tickets, tours, training sessions, equipment, sponsorships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/CircusDataGenerator.py`

**Example:**

```robot
    ${circus}=    Generate Circus    city=Riyadh
    ${show}=    Generate Circus Show    duration_minutes=120
    ${ticket}=    Generate Circus Ticket    quantity=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Circus Show Types** | — | Returns supported circus show types. |
| **Get Circus Acts** | — | Returns supported circus acts. |
| **Generate Circus** | `name=None, city=None, status=None, overrides=None` | Generates a circus with tent capacity, performers, shows, acts and ticket pricing. |
| **Generate Circus Performer** | `circus=None, name=None, act=None, status=None, overrides=None` | Generates a circus performer profile with act, skills, experience, salary and rating. |
| **Generate Circus Show** | `circus=None, title=None, show_type=None, start_date=None, start_time=None, duration_minutes=None, capacity=None, status=None, overrides=None` | Generates a circus show with schedule, duration, capacity, seat prices and status. |
| **Generate Circus Seat Section** | `circus=None, section_name=None, rows=None, seats_per_row=None, status=None, overrides=None` | Generates a seating section with rows, seats, price multiplier and accessibility. |
| **Generate Circus Ticket** | `circus=None, show=None, section=None, quantity=None, status=None, overrides=None` | Generates a circus ticket order with quantity, fees, VAT and total. |
| **Generate Circus Tour** | `circus=None, city=None, venue=None, start_date=None, days=None, status=None, overrides=None` | Generates a circus tour stop with venue, dates, shows, tickets sold and revenue. |
| **Generate Circus Training Session** | `circus=None, performer=None, coach=None, discipline=None, start_date=None, hours=None, attendees=None, status=None, overrides=None` | Generates a training session with discipline, hours, attendees, cost and status. |
| **Generate Circus Equipment** | `circus=None, name=None, category=None, quantity=None, status=None, overrides=None` | Generates circus equipment with category, quantity, condition, inspection dates and replacement cost. |
| **Generate Circus Sponsorship** | `circus=None, sponsor_name=None, tier=None, amount=None, start_date=None, months=None, status=None, overrides=None` | Generates a sponsorship agreement with tier, amount, term, benefits and status. |
| **Generate Circus Invoice** | `circus=None, ticket=None, sponsorship=None, training=None, equipment_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled circus invoice from tickets, sponsorships, training and equipment fees. |

### 111. Polo Clubs — `PoloClubDataGenerator`

Polo clubs, players, ponies, fields, matches, tournaments, lessons, memberships, stable bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/PoloClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Polo Club    city=Riyadh
    ${match}=    Generate Polo Match    goals_home=8    goals_away=6
    ${membership}=    Generate Polo Membership    tier=Gold
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Polo Club Levels** | — | Returns supported polo playing levels. |
| **Get Polo Match Formats** | — | Returns supported polo match formats. |
| **Generate Polo Club** | `name=None, city=None, status=None, overrides=None` | Generates a polo club with fields, stables, ponies, members, facilities and fees. |
| **Generate Polo Player** | `club=None, name=None, handicap=None, position=None, status=None, overrides=None` | Generates a polo player profile with handicap, position, membership, experience and contact. |
| **Generate Polo Pony** | `club=None, name=None, breed=None, status=None, overrides=None` | Generates a polo pony with breed, age, handicap, value, health and stabling details. |
| **Generate Polo Field** | `club=None, field_name=None, surface=None, status=None, overrides=None` | Generates a polo field with dimensions, area, lighting, irrigation and condition. |
| **Generate Polo Match** | `club=None, field=None, home_team=None, away_team=None, match_format=None, match_date=None, start_time=None, goals_home=None, goals_away=None, status=None, overrides=None` | Generates a polo match with teams, schedule, field, score, result and attendance. |
| **Generate Polo Tournament** | `club=None, name=None, tournament_format=None, start_date=None, teams=None, status=None, overrides=None` | Generates a polo tournament with format, teams, dates, prizes, entry fees and status. |
| **Generate Polo Lesson** | `club=None, coach=None, lesson_date=None, duration_hours=None, participants=None, status=None, overrides=None` | Generates a polo lesson with coach, date, duration, participants, price and total. |
| **Generate Polo Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a polo club membership with tier, fees, benefits, validity dates and status. |
| **Generate Polo Stable Booking** | `club=None, pony=None, days=None, start_date=None, status=None, overrides=None` | Generates a stable booking with stall, duration, daily rate, VAT and total. |
| **Generate Polo Club Invoice** | `club=None, membership=None, lesson=None, stable_booking=None, field_booking_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled polo-club invoice from memberships, lessons, stable bookings and field fees. |

### 112. Hydroponic Farms — `HydroponicFarmDataGenerator`

Hydroponic farms, growers, greenhouses, nutrient batches, crop cycles, harvests, orders, water tests, certifications and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Agriculture/HydroponicFarmDataGenerator.py`

**Example:**

```robot
    ${farm}=    Generate Hydroponic Farm    city=Riyadh
    ${cycle}=    Generate Hydroponic Crop Cycle    crop=Lettuce
    ${harvest}=    Generate Hydroponic Harvest    cycle=${cycle}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Hydroponic System Types** | — | Returns supported hydroponic growing system types. |
| **Get Hydroponic Crop Types** | — | Returns supported hydroponic crop types. |
| **Generate Hydroponic Farm** | `name=None, city=None, status=None, overrides=None` | Generates a hydroponic farm with greenhouses, systems, crops, water use, certifications and pricing. |
| **Generate Hydroponic Grower** | `farm=None, name=None, specialty=None, status=None, overrides=None` | Generates a hydroponic grower profile with specialty, certifications, shift and experience. |
| **Generate Hydroponic Greenhouse** | `farm=None, greenhouse_name=None, system_type=None, area_sqm=None, status=None, overrides=None` | Generates a greenhouse with area, system, plant capacity, climate controls and status. |
| **Generate Hydroponic Nutrient Batch** | `farm=None, greenhouse=None, recipe_name=None, volume_liters=None, status=None, overrides=None` | Generates a nutrient solution batch with recipe, volume, pH, EC, nutrients and cost. |
| **Generate Hydroponic Crop Cycle** | `farm=None, greenhouse=None, crop=None, planted_date=None, harvest_days=None, plants_count=None, status=None, overrides=None` | Generates a crop cycle with planting date, harvest schedule, plant count and expected yield. |
| **Generate Hydroponic Harvest** | `farm=None, cycle=None, harvest_date=None, quantity_kg=None, status=None, overrides=None` | Generates a harvest record with quantity, grade, price, revenue and waste. |
| **Generate Hydroponic Order** | `farm=None, harvest=None, quantity_kg=None, status=None, overrides=None` | Generates a customer order with quantity, unit price, shipping, VAT and total. |
| **Generate Hydroponic Water Test** | `farm=None, greenhouse=None, test_date=None, ph=None, ec=None, status=None, overrides=None` | Generates a water quality test with pH, EC, temperature, dissolved oxygen and result. |
| **Generate Hydroponic Certification** | `farm=None, standard=None, issue_date=None, status=None, overrides=None` | Generates a farm certification with standard, audit score, validity dates and fee. |
| **Generate Hydroponic Farm Invoice** | `farm=None, order=None, certification=None, water_test_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled hydroponic-farm invoice from orders, certifications and lab fees. |

### 113. Chimney Sweep Services — `ChimneySweepDataGenerator`

Chimney sweep companies, technicians, properties, inspections, sweep services, repairs, liner installations, subscriptions, safety certificates and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/ChimneySweepDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Chimney Sweep Company    city=Riyadh
    ${property}=    Generate Chimney Property    chimney_type=Brick
    ${service}=    Generate Chimney Sweep Service    hours=1.5
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Chimney Types** | — | Returns supported chimney construction types. |
| **Get Chimney Sweep Service Types** | — | Returns supported chimney sweep service types. |
| **Generate Chimney Sweep Company** | `name=None, city=None, status=None, overrides=None` | Generates a chimney sweep company with crews, vans, services, certifications and pricing. |
| **Generate Chimney Sweep Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a chimney sweep technician with certifications, specialty, shift and experience. |
| **Generate Chimney Property** | `company=None, owner_name=None, chimney_type=None, status=None, overrides=None` | Generates a property with chimney details, flue info, age, last sweep and next due date. |
| **Generate Chimney Inspection** | `company=None, property=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a chimney inspection with score, findings, camera result, pass/fail and next due date. |
| **Generate Chimney Sweep Service** | `company=None, property=None, technician=None, service_type=None, service_date=None, hours=None, status=None, overrides=None` | Generates a sweep service visit with duration, labor, materials, VAT and total. |
| **Generate Chimney Repair** | `company=None, property=None, technician=None, repair_type=None, start_date=None, status=None, overrides=None` | Generates a chimney repair job with materials, labor, cost, warranty and status. |
| **Generate Chimney Liner Installation** | `company=None, property=None, technician=None, liner_type=None, length_m=None, start_date=None, status=None, overrides=None` | Generates a chimney liner installation with type, length, materials, cost and warranty. |
| **Generate Chimney Sweep Subscription** | `company=None, property=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a chimney maintenance subscription with plan, visits, fees, VAT and total. |
| **Generate Chimney Safety Certificate** | `company=None, property=None, inspection=None, issue_date=None, status=None, overrides=None` | Generates a chimney safety certificate with result, validity dates and certificate number. |
| **Generate Chimney Sweep Invoice** | `company=None, service=None, repair=None, liner=None, subscription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled chimney-sweep invoice from services, repairs, liners and subscriptions. |

### 114. Smart Homes — `SmartHomeDataGenerator`

Smart homes, rooms, devices, installers, installation jobs, automations, scenes, energy reports, service plans and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/SmartHomeDataGenerator.py`

**Example:**

```robot
    ${home}=    Generate Smart Home    city=Riyadh
    ${device}=    Generate Smart Home Device    device_type=Smart Lock
    ${job}=    Generate Smart Home Installation Job    duration_hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Smart Home Device Types** | — | Returns supported smart-home device types. |
| **Get Smart Home Protocols** | — | Returns supported smart-home connectivity protocols. |
| **Generate Smart Home** | `name=None, city=None, property_type=None, status=None, overrides=None` | Generates a smart home with rooms, devices, hub, network, automations and subscription. |
| **Generate Smart Home Room** | `home=None, room_name=None, floor=None, status=None, overrides=None` | Generates a room with floor, area, devices count, climate and occupancy. |
| **Generate Smart Home Device** | `home=None, room=None, device_type=None, protocol=None, status=None, overrides=None` | Generates a smart-home device with type, brand, protocol, firmware, power and status. |
| **Generate Smart Home Installer** | `name=None, specialty=None, status=None, overrides=None` | Generates a smart-home installer with specialty, certifications, experience and rating. |
| **Generate Smart Home Installation Job** | `home=None, device=None, installer=None, job_type=None, start_date=None, duration_hours=None, status=None, overrides=None` | Generates an installation job with schedule, duration, labor, materials, VAT and total. |
| **Generate Smart Home Automation** | `home=None, room=None, name=None, trigger_type=None, schedule=None, status=None, overrides=None` | Generates a home automation rule with trigger, conditions, actions, schedule and state. |
| **Generate Smart Home Scene** | `home=None, scene_name=None, status=None, overrides=None` | Generates a smart-home scene with trigger, actions, devices and activation count. |
| **Generate Smart Home Energy Report** | `home=None, report_date=None, total_kwh=None, tariff=None, status=None, overrides=None` | Generates a home energy report with consumption, cost, savings and device breakdown. |
| **Generate Smart Home Service Plan** | `home=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a smart-home service plan with tier, visits, fees, VAT and validity dates. |
| **Generate Smart Home Invoice** | `home=None, installation_job=None, service_plan=None, device=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled smart-home invoice from installation jobs, service plans and devices. |

### 115. Rowing Clubs — `RowingClubDataGenerator`

Rowing clubs, rowers, coaches, boats, training sessions, regattas, race entries, boat rentals, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/RowingClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Rowing Club    city=Riyadh
    ${boat}=    Generate Rowing Boat    boat_type=Eight
    ${rental}=    Generate Rowing Boat Rental    hours=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Rowing Club Boat Types** | — | Returns supported rowing boat types. |
| **Get Rowing Club Levels** | — | Returns supported rower skill levels. |
| **Generate Rowing Club** | `name=None, city=None, status=None, overrides=None` | Generates a rowing club with boats, coaches, members, facilities and pricing. |
| **Generate Rower** | `club=None, name=None, level=None, status=None, overrides=None` | Generates a rower profile with level, side preference, events, membership and contact. |
| **Generate Rowing Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a rowing coach profile with specialty, certifications, experience and rating. |
| **Generate Rowing Boat** | `club=None, boat_type=None, name=None, year=None, status=None, overrides=None` | Generates a rowing boat with type, seats, weight, maker, condition, rental rate and service dates. |
| **Generate Rowing Training Session** | `club=None, coach=None, boat=None, session_date=None, start_time=None, duration_minutes=None, status=None, overrides=None` | Generates a training session with coach, boat, schedule, distance, load and status. |
| **Generate Rowing Regatta** | `club=None, name=None, start_date=None, days=None, status=None, overrides=None` | Generates a regatta with schedule, events, entries, fees, prizes and status. |
| **Generate Rowing Race Entry** | `club=None, regatta=None, rower=None, boat=None, category=None, status=None, overrides=None` | Generates a race entry with crew, boat class, category, seed, fee and status. |
| **Generate Rowing Boat Rental** | `club=None, boat=None, renter_name=None, start_date=None, hours=None, status=None, overrides=None` | Generates a boat rental with duration, hourly rate, deposit, discount, VAT and total. |
| **Generate Rowing Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a rowing club membership with tier, fees, benefits, validity dates and status. |
| **Generate Rowing Club Invoice** | `club=None, rental=None, membership=None, race_entry=None, coaching_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled rowing-club invoice from rentals, memberships, race entries and coaching fees. |

### 116. Guide Dog Organizations — `GuideDogDataGenerator`

Guide-dog organizations, trainers, puppies, puppy raisers, handlers, training sessions, assessments, matches, placements and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Animals/GuideDogDataGenerator.py`

**Example:**

```robot
    ${org}=    Generate Guide Dog Organization    city=Riyadh
    ${puppy}=    Generate Guide Dog Puppy    breed=Labrador Retriever
    ${assessment}=    Generate Guide Dog Assessment    dog=${puppy}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Guide Dog Breeds** | — | Returns supported guide dog breeds. |
| **Get Guide Dog Training Stages** | — | Returns supported guide dog training stages. |
| **Generate Guide Dog Organization** | `name=None, city=None, status=None, overrides=None` | Generates a guide-dog organization with trainers, kennels, programs, partners and funding. |
| **Generate Guide Dog Trainer** | `organization=None, name=None, specialty=None, status=None, overrides=None` | Generates a guide-dog trainer with specialty, certifications, experience and caseload. |
| **Generate Guide Dog Puppy** | `organization=None, name=None, breed=None, birth_date=None, status=None, overrides=None` | Generates a guide-dog puppy with breed, age, litter, health, stage and current raiser. |
| **Generate Guide Dog Puppy Raiser** | `organization=None, name=None, city=None, status=None, overrides=None` | Generates a volunteer puppy raiser with home details, experience, training and contact. |
| **Generate Guide Dog Training Session** | `organization=None, dog=None, trainer=None, session_date=None, duration_minutes=None, status=None, overrides=None` | Generates a training session with dog, trainer, skills, duration, score and notes. |
| **Generate Guide Dog Assessment** | `organization=None, dog=None, trainer=None, assessment_date=None, status=None, overrides=None` | Generates a dog assessment with obedience, temperament, health and work scores and result. |
| **Generate Guide Dog Handler** | `organization=None, name=None, city=None, status=None, overrides=None` | Generates a guide-dog handler/client profile with vision needs, mobility goals and training status. |
| **Generate Guide Dog Matching** | `organization=None, dog=None, handler=None, matching_date=None, status=None, overrides=None` | Generates a dog-handler matching with compatibility score, trial dates and status. |
| **Generate Guide Dog Placement** | `organization=None, dog=None, handler=None, matching=None, placement_date=None, status=None, overrides=None` | Generates a guide-dog placement with graduation, follow-up dates, equipment and status. |
| **Generate Guide Dog Organization Invoice** | `organization=None, training=None, assessment=None, placement=None, sponsorship_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled organization invoice for training, assessment, placement and sponsorship services. |

### 117. Street Food Vendors — `StreetFoodDataGenerator`

Street-food vendors, carts, menu items, pitches, permits, inspections, orders, event bookings, reviews and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/StreetFoodDataGenerator.py`

**Example:**

```robot
    ${vendor}=    Generate Street Food Vendor    city=Riyadh
    ${item}=    Generate Street Food Menu Item    price=18
    ${order}=    Generate Street Food Order    quantity=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Street Food Stall Types** | — | Returns supported street-food stall types. |
| **Get Street Food Cuisine Types** | — | Returns supported street-food cuisine types. |
| **Generate Street Food Vendor** | `name=None, city=None, stall_type=None, cuisine=None, status=None, overrides=None` | Generates a street-food vendor with stall type, cuisine, permit, hygiene rating and prices. |
| **Generate Street Food Cart** | `vendor=None, cart_type=None, status=None, overrides=None` | Generates a food cart with equipment, dimensions, power, water, value and inspection dates. |
| **Generate Street Food Menu Item** | `vendor=None, name=None, cuisine=None, price=None, status=None, overrides=None` | Generates a menu item with category, cost, margin, prep time and popularity. |
| **Generate Street Food Pitch** | `city=None, area=None, pitch_type=None, status=None, overrides=None` | Generates a street-food pitch/location with size, fee, utilities, slots and status. |
| **Generate Street Food Permit** | `vendor=None, permit_type=None, issue_date=None, status=None, overrides=None` | Generates a street-food permit with type, authority, validity, fees, VAT and total. |
| **Generate Street Food Inspection** | `vendor=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a hygiene inspection with score, violations, result and next inspection date. |
| **Generate Street Food Order** | `vendor=None, item=None, quantity=None, order_date=None, status=None, overrides=None` | Generates a customer order with quantity, subtotal, discount, VAT and total. |
| **Generate Street Food Event Booking** | `vendor=None, event_name=None, event_date=None, hours=None, status=None, overrides=None` | Generates an event booking with hours, expected customers, fee, deposit, VAT and total. |
| **Generate Street Food Review** | `vendor=None, customer_name=None, rating=None, review_date=None, status=None, overrides=None` | Generates a customer review with rating, comment, order amount and date. |
| **Generate Street Food Vendor Invoice** | `vendor=None, booking=None, permit=None, pitch_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled street-food invoice from event bookings, permits and pitch fees. |

### 118. Adventure Tours — `AdventureTourDataGenerator`

Adventure-tour operators, guides, tours, departures, participants, bookings, equipment, safety briefings, incidents and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Travel/AdventureTourDataGenerator.py`

**Example:**

```robot
    ${operator}=    Generate Adventure Tour Operator    city=AlUla
    ${tour}=    Generate Adventure Tour    tour_type=Desert Trek
    ${booking}=    Generate Adventure Tour Booking    participants=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Adventure Tour Types** | — | Returns supported adventure tour types. |
| **Get Adventure Tour Difficulty Levels** | — | Returns supported adventure tour difficulty levels. |
| **Generate Adventure Tour Operator** | `name=None, city=None, status=None, overrides=None` | Generates an adventure-tour operator with activities, guides, fleet, insurance and ratings. |
| **Generate Adventure Tour Guide** | `operator=None, name=None, specialty=None, status=None, overrides=None` | Generates an adventure guide with specialties, certifications, experience and languages. |
| **Generate Adventure Tour** | `operator=None, title=None, tour_type=None, difficulty=None, duration_days=None, max_group_size=None, price_per_person=None, start_date=None, status=None, overrides=None` | Generates an adventure tour with type, difficulty, duration, group size, inclusions and price. |
| **Generate Adventure Tour Departure** | `tour=None, guide=None, start_date=None, start_time=None, capacity=None, booked_count=None, status=None, overrides=None` | Generates a tour departure with guide, schedule, capacity, booked seats and status. |
| **Generate Adventure Tour Participant** | `tour=None, departure=None, name=None, age=None, status=None, overrides=None` | Generates a tour participant with experience, fitness, waiver and emergency contact details. |
| **Generate Adventure Tour Booking** | `tour=None, departure=None, customer_name=None, participants=None, status=None, overrides=None` | Generates a tour booking with participants, pricing, discount, VAT and total. |
| **Generate Adventure Tour Equipment** | `operator=None, name=None, category=None, quantity=None, status=None, overrides=None` | Generates tour equipment with category, quantity, condition, inspections and replacement cost. |
| **Generate Adventure Tour Safety Briefing** | `tour=None, departure=None, guide=None, briefing_date=None, attendees=None, status=None, overrides=None` | Generates a safety briefing with topics, attendees, risks, completion and status. |
| **Generate Adventure Tour Incident** | `tour=None, departure=None, incident_type=None, severity=None, incident_date=None, status=None, overrides=None` | Generates an incident report with type, severity, injuries, response and status. |
| **Generate Adventure Tour Operator Invoice** | `operator=None, booking=None, equipment_fee=None, safety_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled operator invoice from bookings, equipment rental and safety fees. |

### 119. Coast Guard Units — `CoastGuardDataGenerator`

Coast-guard units, officers, vessels, missions, rescues, inspections, training, equipment, permits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/PublicServices/CoastGuardDataGenerator.py`

**Example:**

```robot
    ${unit}=    Generate Coast Guard Unit    city=Jeddah
    ${vessel}=    Generate Coast Guard Vessel    vessel_type=Patrol Boat
    ${mission}=    Generate Coast Guard Mission    hours=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Coast Guard Unit Types** | — | Returns supported coast-guard unit types. |
| **Get Coast Guard Vessel Types** | — | Returns supported coast-guard vessel and aircraft types. |
| **Generate Coast Guard Unit** | `name=None, city=None, unit_type=None, status=None, overrides=None` | Generates a coast-guard unit with personnel, vessels, coverage, readiness and contact details. |
| **Generate Coast Guard Officer** | `unit=None, name=None, rank=None, status=None, overrides=None` | Generates a coast-guard officer with rank, specialty, certifications, sea time and contact details. |
| **Generate Coast Guard Vessel** | `unit=None, vessel_type=None, name=None, year=None, status=None, overrides=None` | Generates a vessel/aircraft with type, crew, speed, fuel, maintenance and readiness. |
| **Generate Coast Guard Mission** | `unit=None, vessel=None, mission_type=None, mission_date=None, hours=None, status=None, overrides=None` | Generates a mission with schedule, hours, distance, people rescued, outcome and risk. |
| **Generate Coast Guard Rescue** | `unit=None, vessel=None, rescue_date=None, status=None, overrides=None` | Generates a rescue operation with persons rescued, vessels assisted, duration and outcome. |
| **Generate Coast Guard Inspection** | `unit=None, vessel=None, inspection_date=None, status=None, overrides=None` | Generates a vessel inspection with score, findings, result and next inspection date. |
| **Generate Coast Guard Training** | `unit=None, instructor=None, topic=None, start_date=None, hours=None, attendees=None, status=None, overrides=None` | Generates a training session with topic, instructor, hours, attendees, pass rate and status. |
| **Generate Coast Guard Equipment** | `unit=None, category=None, name=None, quantity=None, status=None, overrides=None` | Generates coast-guard equipment with category, quantity, condition, checks and replacement cost. |
| **Generate Coast Guard Permit** | `unit=None, permit_type=None, holder_name=None, issue_date=None, status=None, overrides=None` | Generates a maritime permit with type, holder, authority, validity, fees, VAT and total. |
| **Generate Coast Guard Invoice** | `unit=None, permit=None, training=None, inspection_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled coast-guard invoice from permits, training and inspection fees. |

### 120. Wastewater Treatment Plants — `WastewaterPlantDataGenerator`

Wastewater plants, treatment lines, pump stations, influent samples, effluent tests, sludge batches, operators, maintenance, compliance reports and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Environment/WastewaterPlantDataGenerator.py`

**Example:**

```robot
    ${plant}=    Generate Wastewater Plant    city=Riyadh
    ${sample}=    Generate Wastewater Influent Sample    flow_m3_day=5000
    ${effluent}=    Generate Wastewater Effluent Test    sample=${sample}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Wastewater Treatment Processes** | — | Returns supported wastewater treatment processes. |
| **Get Wastewater Water Quality Tests** | — | Returns supported wastewater quality test parameters. |
| **Generate Wastewater Plant** | `name=None, city=None, process=None, status=None, overrides=None` | Generates a wastewater treatment plant with capacity, process, service area, staff and compliance. |
| **Generate Wastewater Treatment Line** | `plant=None, name=None, process=None, capacity_m3_day=None, status=None, overrides=None` | Generates a treatment line with process, capacity, tanks, pumps and current load. |
| **Generate Wastewater Pump Station** | `plant=None, name=None, pumps_count=None, status=None, overrides=None` | Generates a pump station with pumps, capacity, head, wells, alarms and service dates. |
| **Generate Wastewater Influent Sample** | `plant=None, line=None, sample_date=None, flow_m3_day=None, bod_mg_l=None, cod_mg_l=None, tss_mg_l=None, status=None, overrides=None` | Generates an influent sample with flow, BOD, COD, TSS, pH, temperature and load. |
| **Generate Wastewater Effluent Test** | `plant=None, sample=None, test_date=None, bod_mg_l=None, cod_mg_l=None, tss_mg_l=None, status=None, overrides=None` | Generates an effluent quality test with removal efficiencies, limits, pass/fail and result. |
| **Generate Wastewater Sludge Batch** | `plant=None, line=None, batch_date=None, volume_m3=None, status=None, overrides=None` | Generates a sludge batch with volume, dry solids, disposal method, transport and cost. |
| **Generate Wastewater Operator** | `plant=None, name=None, license_class=None, status=None, overrides=None` | Generates a wastewater operator with license, certifications, shift, experience and contact. |
| **Generate Wastewater Maintenance** | `plant=None, pump_station=None, maintenance_type=None, start_date=None, hours=None, status=None, overrides=None` | Generates maintenance with equipment, downtime, labor, parts, cost and next service date. |
| **Generate Wastewater Compliance Report** | `plant=None, report_date=None, samples_count=None, exceedances=None, status=None, overrides=None` | Generates a compliance report with sample counts, exceedances, compliance percent and status. |
| **Generate Wastewater Plant Invoice** | `plant=None, sludge_batch=None, maintenance=None, lab_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled plant invoice from sludge disposal, maintenance and lab fees. |

### 121. Volleyball Clubs — `VolleyballClubDataGenerator`

Volleyball clubs, teams, players, coaches, courts, matches, tournaments, training sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/VolleyballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Volleyball Club    city=Riyadh
    ${player}=    Generate Volleyball Player    position=Setter
    ${match}=    Generate Volleyball Match    sets_home=3    sets_away=1
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Volleyball Club Positions** | — | Returns supported volleyball player positions. |
| **Get Volleyball Club Levels** | — | Returns supported volleyball skill levels. |
| **Generate Volleyball Club** | `name=None, city=None, status=None, overrides=None` | Generates a volleyball club with teams, courts, coaches, players, tiers and pricing. |
| **Generate Volleyball Team** | `club=None, name=None, category=None, level=None, status=None, overrides=None` | Generates a volleyball team with category, level, roster size, captain and home court. |
| **Generate Volleyball Player** | `club=None, team=None, name=None, position=None, level=None, jersey_number=None, status=None, overrides=None` | Generates a volleyball player with position, jersey, physical metrics, experience and contact. |
| **Generate Volleyball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a volleyball coach with specialty, certifications, experience and rating. |
| **Generate Volleyball Court** | `club=None, name=None, surface=None, status=None, overrides=None` | Generates a volleyball court with surface, dimensions, net height, capacity and hourly rate. |
| **Generate Volleyball Match** | `club=None, court=None, home_team=None, away_team=None, match_date=None, match_format=None, sets_home=None, sets_away=None, status=None, overrides=None` | Generates a volleyball match with teams, court, schedule, sets, winner and status. |
| **Generate Volleyball Tournament** | `club=None, name=None, tournament_format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a volleyball tournament with format, dates, teams, entry fees, prizes and status. |
| **Generate Volleyball Training Session** | `club=None, team=None, coach=None, court=None, session_date=None, duration_minutes=None, status=None, overrides=None` | Generates a training session with team, coach, court, schedule, focus and attendance. |
| **Generate Volleyball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a volleyball club membership with tier, fee, benefits, validity and status. |
| **Generate Volleyball Club Invoice** | `club=None, membership=None, tournament_entry=None, coaching_fee=None, court_booking_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled volleyball-club invoice from memberships, tournaments, coaching and court fees. |

### 122. Audiology Clinics — `AudiologyClinicDataGenerator`

Audiology clinics, audiologists, patients, hearing tests, hearing aids, fittings, appointments, follow-ups, repairs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/AudiologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Audiology Clinic    city=Riyadh
    ${test}=    Generate Hearing Test    test_type=Pure Tone Audiometry
    ${aid}=    Generate Hearing Aid    hearing_aid_type=Receiver-in-Canal
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Audiology Test Types** | — | Returns supported audiology hearing test types. |
| **Get Audiology Hearing Aid Types** | — | Returns supported hearing aid styles. |
| **Generate Audiology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an audiology clinic with rooms, booths, equipment, audiologists, services and prices. |
| **Generate Audiologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an audiologist profile with specialty, certifications, languages and rating. |
| **Generate Audiology Patient** | `clinic=None, name=None, age_group=None, status=None, overrides=None` | Generates an audiology patient profile with symptoms, history, referral and contact details. |
| **Generate Hearing Test** | `clinic=None, patient=None, audiologist=None, test_type=None, test_date=None, left_threshold_db=None, right_threshold_db=None, status=None, overrides=None` | Generates a hearing test with thresholds, hearing-loss grade, cost and status. |
| **Generate Hearing Aid** | `clinic=None, hearing_aid_type=None, brand=None, price=None, status=None, overrides=None` | Generates a hearing aid with style, brand, features, price, warranty and stock status. |
| **Generate Hearing Aid Fitting** | `clinic=None, patient=None, audiologist=None, hearing_aid=None, fitting_date=None, ear=None, status=None, overrides=None` | Generates a hearing aid fitting with ear selection, pricing, trial dates and status. |
| **Generate Audiology Appointment** | `clinic=None, patient=None, audiologist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates an audiology appointment with schedule, duration, fee, VAT and status. |
| **Generate Audiology Follow Up** | `clinic=None, patient=None, audiologist=None, fitting=None, follow_up_date=None, status=None, overrides=None` | Generates a follow-up visit with satisfaction, adjustments, recommendations and next visit. |
| **Generate Hearing Aid Repair** | `clinic=None, hearing_aid=None, patient=None, repair_date=None, status=None, overrides=None` | Generates a hearing aid repair with issue, labor, parts, VAT, total and warranty. |
| **Generate Audiology Clinic Invoice** | `clinic=None, hearing_test=None, fitting=None, appointment=None, repair=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled audiology invoice from hearing tests, fittings, appointments and repairs. |

### 123. Appliance Repair Services — `ApplianceRepairDataGenerator`

Appliance-repair companies, technicians, customers, appliances, service calls, repair jobs, maintenance plans, part orders, warranty claims and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/ApplianceRepairDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Appliance Repair Company    city=Riyadh
    ${appliance}=    Generate Appliance    appliance_type=Refrigerator
    ${service}=    Generate Appliance Service Call    hours=1.5
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Appliance Repair Types** | — | Returns supported household appliance types. |
| **Get Appliance Service Types** | — | Returns supported appliance service call types. |
| **Generate Appliance Repair Company** | `name=None, city=None, status=None, overrides=None` | Generates an appliance-repair company with technicians, vans, brands, coverage and prices. |
| **Generate Appliance Repair Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates an appliance repair technician with certifications, specialty, shift and experience. |
| **Generate Appliance Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates an appliance-service customer with property type, address, contact and service plan. |
| **Generate Appliance** | `company=None, customer=None, appliance_type=None, brand=None, purchase_date=None, status=None, overrides=None` | Generates an appliance record with brand, model, purchase age, warranty status and condition. |
| **Generate Appliance Service Call** | `company=None, customer=None, appliance=None, technician=None, service_type=None, service_date=None, hours=None, status=None, overrides=None` | Generates a service call with schedule, hours, callout fee, labor, parts, VAT and total. |
| **Generate Appliance Repair Job** | `company=None, service_call=None, technician=None, repair_type=None, start_date=None, status=None, overrides=None` | Generates a repair job with parts, labor, cost, VAT, total and warranty period. |
| **Generate Appliance Maintenance Plan** | `company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates an appliance maintenance plan with visits, fee, VAT, total and validity. |
| **Generate Appliance Part Order** | `company=None, supplier_name=None, part_name=None, quantity=None, order_date=None, status=None, overrides=None` | Generates a spare-part order with supplier, quantity, unit cost, shipping, VAT and total. |
| **Generate Appliance Warranty Claim** | `company=None, customer=None, appliance=None, service_call=None, claim_date=None, status=None, overrides=None` | Generates a warranty claim with issue, approval status, amount and resolution. |
| **Generate Appliance Repair Invoice** | `company=None, service_call=None, repair_job=None, maintenance_plan=None, part_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled appliance-repair invoice from service calls, repairs, plans and parts. |

### 124. Chess Clubs — `ChessClubDataGenerator`

Chess clubs, players, coaches, tournaments, participants, games, training sessions, memberships, board bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ChessClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Chess Club    city=Riyadh
    ${player}=    Generate Chess Player    title=Master
    ${game}=    Generate Chess Game    result=1-0
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Chess Club Formats** | — | Returns supported chess game formats. |
| **Get Chess Club Titles** | — | Returns supported chess player titles. |
| **Generate Chess Club** | `name=None, city=None, status=None, overrides=None` | Generates a chess club with boards, members, coaches, tournaments, facilities and fees. |
| **Generate Chess Player** | `club=None, name=None, title=None, rating=None, status=None, overrides=None` | Generates a chess player with FIDE ID, title, ratings, age, membership and contact details. |
| **Generate Chess Coach** | `club=None, name=None, title=None, specialty=None, status=None, overrides=None` | Generates a chess coach with title, rating, specialty, certifications and hourly rate. |
| **Generate Chess Tournament** | `club=None, name=None, tournament_format=None, start_date=None, rounds=None, max_players=None, status=None, overrides=None` | Generates a chess tournament with format, dates, rounds, time control, fees, prizes and status. |
| **Generate Chess Tournament Participant** | `club=None, tournament=None, player=None, tournament_date=None, status=None, overrides=None` | Generates a tournament participant/registration with seed, rating, entry fee and payment state. |
| **Generate Chess Game** | `club=None, tournament=None, white_player=None, black_player=None, game_format=None, game_date=None, result=None, status=None, overrides=None` | Generates a chess game with players, format, result, opening, moves and duration. |
| **Generate Chess Training Session** | `club=None, coach=None, player=None, topic=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a chess training session with coach, topic, schedule, attendees, fee and status. |
| **Generate Chess Club Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a chess club membership with tier, fees, benefits, validity and status. |
| **Generate Chess Board Booking** | `club=None, player_name=None, booking_date=None, hours=None, table_number=None, status=None, overrides=None` | Generates a board/table booking with duration, hourly rate, VAT, total and status. |
| **Generate Chess Club Invoice** | `club=None, membership=None, training=None, board_booking=None, tournament_registration=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled chess-club invoice from memberships, training, bookings and tournament entries. |

### 125. Bubble Tea Shops — `BobaTeaShopDataGenerator`

Bubble-tea shops, branches, menu items, toppings, recipes, customers, orders, memberships, catering orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/BobaTeaShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Bubble Tea Shop    city=Riyadh
    ${item}=    Generate Bubble Tea Menu Item    size=Large
    ${order}=    Generate Bubble Tea Order    quantity=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Bubble Tea Base Flavors** | — | Returns supported bubble-tea base flavors. |
| **Get Bubble Tea Toppings** | — | Returns supported bubble-tea toppings. |
| **Generate Bubble Tea Shop** | `name=None, city=None, status=None, overrides=None` | Generates a bubble-tea shop with menu, seating, staff, branches, equipment and pricing. |
| **Generate Bubble Tea Branch** | `shop=None, name=None, city=None, status=None, overrides=None` | Generates a shop branch with address, seating, staff, daily cups and opening hours. |
| **Generate Bubble Tea Topping** | `shop=None, name=None, category=None, status=None, overrides=None` | Generates a topping with category, portion size, cost, price, calories and stock. |
| **Generate Bubble Tea Menu Item** | `shop=None, name=None, base_flavor=None, size=None, price=None, status=None, overrides=None` | Generates a menu item with base flavor, size, pricing, cost, margin, sugar and topping options. |
| **Generate Bubble Tea Recipe** | `shop=None, menu_item=None, status=None, overrides=None` | Generates a drink recipe with tea, water, milk, syrup, ice, toppings, steps and batch cost. |
| **Generate Bubble Tea Customer** | `shop=None, name=None, status=None, overrides=None` | Generates a customer profile with favorite flavor, preferences, visits and loyalty points. |
| **Generate Bubble Tea Order** | `shop=None, item=None, quantity=None, order_date=None, status=None, overrides=None` | Generates a drink order with size, sugar, ice, toppings, pricing, discount, VAT and total. |
| **Generate Bubble Tea Membership** | `shop=None, customer=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a loyalty membership with tier, fee, points, benefits, validity and status. |
| **Generate Bubble Tea Catering Order** | `shop=None, item=None, cups=None, event_date=None, status=None, overrides=None` | Generates a catering order with cups, delivery fee, discount, VAT, total and deposit. |
| **Generate Bubble Tea Shop Invoice** | `shop=None, order=None, catering=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled bubble-tea invoice from orders, catering and memberships. |

### 126. Data Recovery Services — `DataRecoveryDataGenerator`

Data-recovery companies, engineers, devices, recovery cases, imaging jobs, quotes, verification reports, deliveries, lab equipment and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/DataRecoveryDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Data Recovery Company    city=Riyadh
    ${case}=    Generate Data Recovery Case    media_type=Hard Drive
    ${quote}=    Generate Data Recovery Quote    case=${case}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Data Recovery Media Types** | — | Returns supported storage media types. |
| **Get Data Recovery Case Types** | — | Returns supported data-loss case types. |
| **Generate Data Recovery Company** | `name=None, city=None, status=None, overrides=None` | Generates a data-recovery company with lab capabilities, engineers, certifications and pricing. |
| **Generate Data Recovery Engineer** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a data-recovery engineer with specialty, certifications, experience and contact. |
| **Generate Data Recovery Device** | `case=None, media_type=None, brand=None, capacity_gb=None, status=None, overrides=None` | Generates a storage device record with brand, model, serial, capacity, encryption and damage. |
| **Generate Data Recovery Case** | `company=None, customer_name=None, media_type=None, case_type=None, received_date=None, capacity_gb=None, priority=None, status=None, overrides=None` | Generates a recovery case with media, cause, priority, quoted estimate, dates and status. |
| **Generate Data Recovery Imaging Job** | `company=None, case=None, engineer=None, start_date=None, method=None, status=None, overrides=None` | Generates an imaging job with engineer, method, duration, image size, verification and status. |
| **Generate Data Recovery Quote** | `company=None, case=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a recovery quote with labor, parts, urgency fee, discount, VAT and total. |
| **Generate Data Recovery Verification Report** | `case=None, engineer=None, report_date=None, status=None, overrides=None` | Generates a verification report with files found/recovered, recoverable percent and integrity result. |
| **Generate Data Recovery Delivery** | `case=None, customer_name=None, delivery_date=None, status=None, overrides=None` | Generates a recovered-data delivery with method, media, encryption, chain of custody and status. |
| **Generate Data Recovery Lab Equipment** | `company=None, name=None, category=None, status=None, overrides=None` | Generates lab equipment with category, serial, calibration dates, condition and cost. |
| **Generate Data Recovery Invoice** | `company=None, recovery_case=None, quote=None, delivery=None, lab_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled data-recovery invoice from cases, quotes, deliveries and lab fees. |

### 127. Triathlon Clubs — `TriathlonClubDataGenerator`

Triathlon clubs, triathletes, coaches, training sessions, race events, entries, results, bikes, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/TriathlonClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Triathlon Club    city=Riyadh
    ${event}=    Generate Triathlon Race Event    discipline=Olympic
    ${result}=    Generate Triathlon Race Result    entry=${entry}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Triathlon Club Disciplines** | — | Returns supported triathlon disciplines and race distances. |
| **Get Triathlon Club Levels** | — | Returns supported triathlete skill levels. |
| **Generate Triathlon Club** | `name=None, city=None, status=None, overrides=None` | Generates a triathlon club with members, coaches, venues, facilities, tiers and fees. |
| **Generate Triathlete** | `club=None, name=None, level=None, status=None, overrides=None` | Generates a triathlete profile with distance preference, disciplines, gear and membership. |
| **Generate Triathlon Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a triathlon coach with specialty, certifications, experience and hourly rate. |
| **Generate Triathlon Training Session** | `club=None, coach=None, discipline=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with discipline, schedule, location, distance, intensity and status. |
| **Generate Triathlon Race Event** | `club=None, name=None, discipline=None, event_date=None, city=None, registration_limit=None, status=None, overrides=None` | Generates a race event with discipline distances, date, venue, capacity, fees and status. |
| **Generate Triathlon Race Entry** | `club=None, event=None, triathlete=None, category=None, entry_date=None, status=None, overrides=None` | Generates a race entry with bib number, category, entry fee, payment state and status. |
| **Generate Triathlon Race Result** | `club=None, event=None, entry=None, triathlete=None, swim_minutes=None, bike_minutes=None, run_minutes=None, status=None, overrides=None` | Generates a race result with discipline splits, transitions, total time, pace and status. |
| **Generate Triathlon Bike** | `club=None, triathlete=None, bike_type=None, status=None, overrides=None` | Generates a triathlon bike with brand, type, frame size, groupset, price, service dates and status. |
| **Generate Triathlon Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a triathlon club membership with tier, fees, benefits, validity and status. |
| **Generate Triathlon Club Invoice** | `club=None, membership=None, race_entry=None, coaching_fee=None, equipment_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled triathlon-club invoice from memberships, race entries, coaching and equipment fees. |

### 128. Podiatry Clinics — `PodiatryClinicDataGenerator`

Podiatry clinics, podiatrists, patients, foot assessments, treatments, orthotic insoles, appointments, care plans, referrals and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/PodiatryClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Podiatry Clinic    city=Riyadh
    ${assessment}=    Generate Foot Assessment    pain_score=7
    ${treatment}=    Generate Podiatry Treatment    treatment_type=Nail Surgery
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Podiatry Conditions** | — | Returns supported podiatry conditions. |
| **Get Podiatry Treatment Types** | — | Returns supported podiatry treatment types. |
| **Generate Podiatry Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a podiatry clinic with rooms, equipment, podiatrists, services, insurers and prices. |
| **Generate Podiatrist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a podiatrist profile with specialty, certifications, languages, fee and rating. |
| **Generate Podiatry Patient** | `clinic=None, name=None, age_group=None, status=None, overrides=None` | Generates a podiatry patient profile with conditions, medical history, referral and contact details. |
| **Generate Foot Assessment** | `clinic=None, patient=None, podiatrist=None, condition=None, assessment_date=None, pain_score=None, status=None, overrides=None` | Generates a foot assessment with diagnosis, pain score, vascular/neuro status, fee and status. |
| **Generate Podiatry Treatment** | `clinic=None, patient=None, podiatrist=None, treatment_type=None, treatment_date=None, duration_minutes=None, status=None, overrides=None` | Generates a podiatry treatment with schedule, duration, anesthesia, cost, VAT and total. |
| **Generate Orthotic Insole** | `clinic=None, patient=None, orthotic_type=None, price=None, status=None, overrides=None` | Generates a custom/orthotic insole with type, material, size, features, price and production time. |
| **Generate Podiatry Appointment** | `clinic=None, patient=None, podiatrist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates a podiatry appointment with schedule, duration, fee, VAT and status. |
| **Generate Podiatry Care Plan** | `clinic=None, patient=None, podiatrist=None, assessment=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a podiatry care plan with goals, visits, review date, fees and status. |
| **Generate Podiatry Referral** | `clinic=None, patient=None, podiatrist=None, referred_to=None, referral_date=None, status=None, overrides=None` | Generates a podiatry referral with destination, reason, urgency, date and status. |
| **Generate Podiatry Clinic Invoice** | `clinic=None, assessment=None, treatment=None, orthotic=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled podiatry invoice from assessments, treatments, orthotics and appointments. |

### 129. Water Tank Cleaning Services — `WaterTankCleaningDataGenerator`

Water-tank cleaning companies, technicians, customers, tanks, inspections, cleaning services, disinfections, test reports, maintenance plans and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/WaterTankCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Water Tank Cleaning Company    city=Riyadh
    ${tank}=    Generate Water Tank    capacity_liters=5000
    ${service}=    Generate Water Tank Cleaning Service    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Water Tank Types** | — | Returns supported water tank types. |
| **Get Water Tank Service Types** | — | Returns supported water tank service types. |
| **Generate Water Tank Cleaning Company** | `name=None, city=None, status=None, overrides=None` | Generates a water-tank cleaning company with crews, vans, services, licenses and pricing. |
| **Generate Water Tank Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a water-tank technician with certifications, specialty, shift and experience. |
| **Generate Water Tank Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a water-tank customer with property type, address, contact and service plan. |
| **Generate Water Tank** | `company=None, customer=None, tank_type=None, capacity_liters=None, status=None, overrides=None` | Generates a water tank with type, capacity, install age, cleaning dates, condition and status. |
| **Generate Water Tank Inspection** | `company=None, tank=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a tank inspection with score, findings, contamination level, result and next due date. |
| **Generate Water Tank Cleaning Service** | `company=None, tank=None, technician=None, service_type=None, service_date=None, hours=None, status=None, overrides=None` | Generates a cleaning service with duration, water use, labor, disinfectant, VAT and total. |
| **Generate Water Tank Disinfection** | `company=None, tank=None, technician=None, disinfection_date=None, status=None, overrides=None` | Generates a tank disinfection with chlorine dose, contact time, flush volume, VAT and total. |
| **Generate Water Tank Test Report** | `company=None, tank=None, sample_date=None, test_type=None, status=None, overrides=None` | Generates a water test report with chemical, physical and bacteriological results and pass/fail. |
| **Generate Water Tank Maintenance Plan** | `company=None, customer=None, tank=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a tank maintenance plan with visits, fee, VAT, total, validity and status. |
| **Generate Water Tank Cleaning Invoice** | `company=None, service=None, disinfection=None, maintenance_plan=None, test_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled water-tank invoice from cleaning, disinfection, plans and testing fees. |

### 130. Book Clubs — `BookClubDataGenerator`

Book clubs, members, books, reading plans, meetings, discussions, loans, author events, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BookClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Book Club    city=Riyadh
    ${book}=    Generate Book Club Book    genre=Mystery
    ${meeting}=    Generate Book Club Meeting    book=${book}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Book Club Genres** | — | Returns supported book club genres. |
| **Get Book Club Meeting Modes** | — | Returns supported book club meeting modes. |
| **Generate Book Club** | `name=None, city=None, genre=None, status=None, overrides=None` | Generates a book club with genre focus, members, meeting schedule, venue and fees. |
| **Generate Book Club Member** | `club=None, name=None, status=None, overrides=None` | Generates a book club member with favorite genres, reading pace, membership and contact details. |
| **Generate Book Club Book** | `title=None, author=None, genre=None, pages=None, status=None, overrides=None` | Generates a book record with author, genre, pages, ISBN, publisher and rating. |
| **Generate Reading Plan** | `club=None, book=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a reading plan with duration, weekly page targets, milestones and status. |
| **Generate Book Club Meeting** | `club=None, book=None, meeting_date=None, start_time=None, mode=None, status=None, overrides=None` | Generates a book club meeting with schedule, venue, mode, attendance, topics and costs. |
| **Generate Book Discussion** | `club=None, meeting=None, member=None, rating=None, discussion_date=None, status=None, overrides=None` | Generates a member's book discussion/feedback with rating, favorite quote, comments and status. |
| **Generate Book Loan** | `club=None, book=None, member=None, loan_date=None, status=None, overrides=None` | Generates a book loan with loan/due dates, condition, renewal and return status. |
| **Generate Author Event** | `club=None, book=None, author=None, event_date=None, capacity=None, status=None, overrides=None` | Generates an author event with author, book, schedule, capacity, ticket price, registration and status. |
| **Generate Book Club Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a book club membership with tier, fee, benefits, validity and status. |
| **Generate Book Club Invoice** | `club=None, membership=None, author_event=None, book_sale_fee=None, workshop_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled book-club invoice from memberships, author events and fees. |

### 131. Ice Cream Shops — `IceCreamShopDataGenerator`

Ice-cream shops, branches, flavors, menu items, customers, orders, catering orders, suppliers, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/IceCreamShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Ice Cream Shop    city=Riyadh
    ${menu_item}=    Generate Ice Cream Menu Item    size=Large
    ${order}=    Generate Ice Cream Order    quantity=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ice Cream Flavors** | — | Returns supported ice cream flavors. |
| **Get Ice Cream Container Types** | — | Returns supported serving containers. |
| **Generate Ice Cream Shop** | `name=None, city=None, status=None, overrides=None` | Generates an ice-cream shop with flavors, containers, seating, branches, equipment and pricing. |
| **Generate Ice Cream Branch** | `shop=None, name=None, city=None, status=None, overrides=None` | Generates an ice-cream shop branch with location, seating, staff, sales and opening hours. |
| **Generate Ice Cream Flavor** | `shop=None, name=None, category=None, price_per_scoop=None, status=None, overrides=None` | Generates a flavor batch with category, ingredients, dietary flags, cost, price and stock. |
| **Generate Ice Cream Menu Item** | `shop=None, flavor=None, container=None, size=None, price=None, status=None, overrides=None` | Generates a menu item with flavor, container, size, scoops, price, cost, margin and calories. |
| **Generate Ice Cream Customer** | `shop=None, name=None, status=None, overrides=None` | Generates a customer profile with favorite flavor, container, toppings, visits and loyalty points. |
| **Generate Ice Cream Order** | `shop=None, item=None, quantity=None, order_date=None, status=None, overrides=None` | Generates an ice-cream order with quantity, toppings, discount, VAT and total. |
| **Generate Ice Cream Catering Order** | `shop=None, flavor=None, tubs=None, event_date=None, status=None, overrides=None` | Generates a catering order with tubs, event, delivery, discount, VAT, total and deposit. |
| **Generate Ice Cream Supplier** | `shop=None, name=None, category=None, status=None, overrides=None` | Generates a supplier with category, lead time, minimum order, rating and status. |
| **Generate Ice Cream Membership** | `shop=None, customer=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a loyalty membership with tier, fee, points, benefits, validity and status. |
| **Generate Ice Cream Shop Invoice** | `shop=None, order=None, catering=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled ice-cream invoice from orders, catering and memberships. |

### 132. Drone Services — `DroneServicesDataGenerator`

Drone service companies, pilots, drones, missions, flight logs, aerial deliverables, permits, maintenance, pilot training and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/DroneServicesDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Drone Service Company    city=Riyadh
    ${drone}=    Generate Drone Service Drone    model="DJI Matrice 350 RTK"
    ${mission}=    Generate Drone Mission    mission_type=Surveying
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Drone Service Mission Types** | — | Returns supported drone mission types. |
| **Get Drone Service Models** | — | Returns supported drone models. |
| **Generate Drone Service Company** | `name=None, city=None, status=None, overrides=None` | Generates a drone service company with pilots, fleet, services, certifications and pricing. |
| **Generate Drone Service Pilot** | `company=None, name=None, license_class=None, status=None, overrides=None` | Generates a drone pilot with license, ratings, flight hours, specialties and contact details. |
| **Generate Drone Service Drone** | `company=None, model=None, category=None, status=None, overrides=None` | Generates a drone with model, category, serial, payload, flight time, firmware and maintenance dates. |
| **Generate Drone Mission** | `company=None, drone=None, pilot=None, mission_type=None, mission_date=None, location=None, area_hectares=None, status=None, overrides=None` | Generates a drone mission with client, location, area, flight duration, altitude, cost and status. |
| **Generate Drone Flight Log** | `mission=None, drone=None, pilot=None, log_date=None, status=None, overrides=None` | Generates a flight log with takeoff, duration, distance, altitude, battery, incidents and status. |
| **Generate Aerial Deliverable** | `mission=None, deliverable_type=None, delivery_date=None, status=None, overrides=None` | Generates a deliverable with type, resolution, file count, size, delivery date and status. |
| **Generate Drone Permit** | `company=None, permit_type=None, issue_date=None, status=None, overrides=None` | Generates a drone flight permit with type, authority, validity, fees, VAT and total. |
| **Generate Drone Maintenance** | `company=None, drone=None, maintenance_type=None, start_date=None, hours=None, status=None, overrides=None` | Generates drone maintenance with duration, labor, parts, total cost, firmware check and next date. |
| **Generate Drone Pilot Training** | `company=None, pilot=None, course_name=None, training_date=None, hours=None, status=None, overrides=None` | Generates pilot training with course, instructor, hours, score, pass/fail and certificate data. |
| **Generate Drone Services Invoice** | `company=None, mission=None, deliverable=None, permit=None, maintenance=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled drone-services invoice from missions, deliverables, permits and maintenance. |

### 133. Squash Clubs — `SquashClubDataGenerator`

Squash clubs, players, coaches, courts, matches, tournaments, entries, training sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SquashClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Squash Club    city=Riyadh
    ${player}=    Generate Squash Player    level=Advanced
    ${match}=    Generate Squash Match    games_home=3    games_away=1
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Squash Club Levels** | — | Returns supported squash skill levels. |
| **Get Squash Club Court Types** | — | Returns supported squash court types. |
| **Generate Squash Club** | `name=None, city=None, status=None, overrides=None` | Generates a squash club with courts, players, coaches, facilities, tiers and pricing. |
| **Generate Squash Player** | `club=None, name=None, level=None, status=None, overrides=None` | Generates a squash player with level, ranking, handedness, membership and contact details. |
| **Generate Squash Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a squash coach with specialty, certifications, experience and hourly rate. |
| **Generate Squash Court** | `club=None, name=None, court_type=None, status=None, overrides=None` | Generates a squash court with type, glass wall, dimensions, seating, condition and hourly rate. |
| **Generate Squash Match** | `club=None, court=None, home_player=None, away_player=None, match_date=None, match_format=None, games_home=None, games_away=None, status=None, overrides=None` | Generates a squash match with players, court, format, games, winner, duration and status. |
| **Generate Squash Tournament** | `club=None, name=None, category=None, start_date=None, days=None, players=None, status=None, overrides=None` | Generates a squash tournament with category, dates, player count, entry fee, prize pool and status. |
| **Generate Squash Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, entry fee, payment state and status. |
| **Generate Squash Training Session** | `club=None, coach=None, court=None, session_date=None, duration_minutes=None, focus=None, attendees=None, status=None, overrides=None` | Generates a squash training session with coach, court, schedule, focus, attendees and fee. |
| **Generate Squash Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a squash club membership with tier, fees, benefits, validity and status. |
| **Generate Squash Club Invoice** | `club=None, membership=None, tournament_entry=None, coaching_fee=None, court_booking_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled squash-club invoice from memberships, tournament entries, coaching and court fees. |

### 134. Chiropractic Clinics — `ChiropracticClinicDataGenerator`

Chiropractic clinics, chiropractors, patients, assessments, adjustments, treatment plans, appointments, imaging reports, exercise programs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/ChiropracticClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Chiropractic Clinic    city=Riyadh
    ${assessment}=    Generate Chiropractic Assessment    pain_score=8
    ${adjustment}=    Generate Chiropractic Adjustment    technique=Spinal Adjustment
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Chiropractic Conditions** | — | Returns supported chiropractic conditions. |
| **Get Chiropractic Techniques** | — | Returns supported chiropractic techniques. |
| **Generate Chiropractic Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a chiropractic clinic with rooms, chiropractors, services, equipment, insurers and fees. |
| **Generate Chiropractor** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a chiropractor profile with specialty, techniques, certifications, experience and rating. |
| **Generate Chiropractic Patient** | `clinic=None, name=None, age_group=None, status=None, overrides=None` | Generates a chiropractic patient profile with condition, medical history, activity and contact details. |
| **Generate Chiropractic Assessment** | `clinic=None, patient=None, chiropractor=None, condition=None, assessment_date=None, pain_score=None, status=None, overrides=None` | Generates a chiropractic assessment with diagnosis, pain score, posture, range of motion and fee. |
| **Generate Chiropractic Adjustment** | `clinic=None, patient=None, chiropractor=None, technique=None, treatment_date=None, duration_minutes=None, status=None, overrides=None` | Generates a chiropractic adjustment with technique, areas treated, duration, cost, VAT and total. |
| **Generate Chiropractic Treatment Plan** | `clinic=None, patient=None, chiropractor=None, assessment=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, techniques, review date, fees, VAT and total. |
| **Generate Chiropractic Appointment** | `clinic=None, patient=None, chiropractor=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates a chiropractic appointment with schedule, duration, fee, VAT and status. |
| **Generate Chiropractic Imaging Report** | `clinic=None, patient=None, chiropractor=None, imaging_type=None, imaging_date=None, status=None, overrides=None` | Generates an imaging report with modality, findings, alignment, impression and status. |
| **Generate Chiropractic Exercise Program** | `clinic=None, patient=None, chiropractor=None, program_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a rehab exercise program with exercises, frequency, duration, review date and status. |
| **Generate Chiropractic Clinic Invoice** | `clinic=None, assessment=None, adjustment=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled chiropractic invoice from assessments, adjustments, treatment plans and appointments. |

### 135. Window Cleaning Services — `WindowCleaningDataGenerator`

Window-cleaning companies, technicians, customers, properties, quotes, jobs, inspections, solar panel cleaning, maintenance plans and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/WindowCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Window Cleaning Company    city=Riyadh
    ${property}=    Generate Window Cleaning Property    window_count=40
    ${quote}=    Generate Window Cleaning Quote    property=${property}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Window Cleaning Service Types** | — | Returns supported window cleaning service types. |
| **Get Window Cleaning Property Types** | — | Returns supported property types for window cleaning. |
| **Generate Window Cleaning Company** | `name=None, city=None, status=None, overrides=None` | Generates a window-cleaning company with crews, vans, equipment, services, safety and pricing. |
| **Generate Window Cleaning Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a window-cleaning technician with certifications, specialty, equipment and experience. |
| **Generate Window Cleaning Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a window-cleaning customer with property type, address, contact and service frequency. |
| **Generate Window Cleaning Property** | `company=None, customer=None, property_type=None, floors=None, window_count=None, status=None, overrides=None` | Generates a property with floors, windows, glass area, last cleaning, frequency and next due date. |
| **Generate Window Cleaning Quote** | `company=None, customer=None, property=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a window-cleaning quote with window pricing, fees, discount, VAT and total. |
| **Generate Window Cleaning Job** | `company=None, property=None, technician=None, service_date=None, hours=None, status=None, overrides=None` | Generates a cleaning job with crew, hours, windows cleaned, labor, supplies, VAT and total. |
| **Generate Window Cleaning Inspection** | `company=None, property=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a quality inspection with windows checked, streak count, score, pass/fail and status. |
| **Generate Solar Panel Cleaning** | `company=None, customer=None, property=None, service_date=None, panel_count=None, status=None, overrides=None` | Generates a solar panel cleaning with panel count, hours, water use, cost, VAT and total. |
| **Generate Window Cleaning Plan** | `company=None, customer=None, property=None, frequency=None, months=None, start_date=None, status=None, overrides=None` | Generates a recurring cleaning plan with visits, per-visit price, discount, VAT and total. |
| **Generate Window Cleaning Invoice** | `company=None, job=None, solar_cleaning=None, maintenance_plan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled window-cleaning invoice from jobs, solar cleaning and plans. |

### 136. Skate Parks — `SkateParkDataGenerator`

Skate parks, skaters, coaches, features, sessions, competitions, entries, equipment rentals, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/SkateParkDataGenerator.py`

**Example:**

```robot
    ${park}=    Generate Skate Park    city=Riyadh
    ${skater}=    Generate Skater    discipline=Skateboarding
    ${session}=    Generate Skate Session    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Skate Park Disciplines** | — | Returns supported skate park disciplines. |
| **Get Skate Park Features** | — | Returns supported skate park features. |
| **Generate Skate Park** | `name=None, city=None, status=None, overrides=None` | Generates a skate park with features, size, lighting, safety, disciplines and fees. |
| **Generate Skater** | `park=None, name=None, discipline=None, skill_level=None, status=None, overrides=None` | Generates a skater profile with discipline, skill level, stance, age, gear and contact details. |
| **Generate Skate Coach** | `park=None, name=None, discipline=None, status=None, overrides=None` | Generates a skate coach with discipline, certifications, experience, rate and rating. |
| **Generate Skate Feature** | `park=None, name=None, feature_type=None, status=None, overrides=None` | Generates a skate feature with type, dimensions, material, difficulty, condition and inspections. |
| **Generate Skate Session** | `park=None, coach=None, skater_name=None, discipline=None, session_date=None, start_time=None, duration_minutes=None, status=None, overrides=None` | Generates a skate session with discipline, coach, schedule, duration, fee, VAT and total. |
| **Generate Skate Competition** | `park=None, name=None, discipline=None, start_date=None, registered_count=None, status=None, overrides=None` | Generates a skate competition with discipline, categories, schedule, fees, prizes and status. |
| **Generate Skate Competition Entry** | `park=None, competition=None, skater=None, category=None, entry_date=None, status=None, overrides=None` | Generates a competition entry with category, heat, entry fee, paid state, score and rank. |
| **Generate Skate Equipment Rental** | `park=None, skater_name=None, equipment=None, rental_date=None, hours=None, status=None, overrides=None` | Generates an equipment rental with gear, hours, rate, deposit, VAT and total. |
| **Generate Skate Park Membership** | `park=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a skate park membership with tier, fees, benefits, validity and status. |
| **Generate Skate Park Invoice** | `park=None, membership=None, session=None, equipment_rental=None, competition_entry=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled skate-park invoice from memberships, sessions, rentals and entries. |

### 137. Juice Bars — `JuiceBarDataGenerator`

Juice bars, recipes, menu items, suppliers, customers, orders, cleanse packs, subscriptions, catering orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/JuiceBarDataGenerator.py`

**Example:**

```robot
    ${bar}=    Generate Juice Bar    city=Riyadh
    ${recipe}=    Generate Juice Recipe    size=Large
    ${order}=    Generate Juice Bar Order    quantity=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Juice Bar Base Ingredients** | — | Returns supported juice base ingredients. |
| **Get Juice Bar Boosters** | — | Returns supported juice boosters. |
| **Generate Juice Bar** | `name=None, city=None, status=None, overrides=None` | Generates a juice bar with bases, boosters, equipment, branches, services and pricing. |
| **Generate Juice Recipe** | `bar=None, name=None, size=None, price=None, status=None, overrides=None` | Generates a juice recipe with ingredients, boosters, size, cost, price, margin, calories and diet flags. |
| **Generate Juice Menu Item** | `bar=None, recipe=None, size=None, price=None, status=None, overrides=None` | Generates a printed menu item with linked recipe, category, size, price, cost, margin and stock. |
| **Generate Juice Bar Supplier** | `bar=None, name=None, category=None, status=None, overrides=None` | Generates a supplier with category, products, lead days, minimum order, cold chain and rating. |
| **Generate Juice Bar Customer** | `bar=None, name=None, status=None, overrides=None` | Generates a customer with favorite juice, health goal, preferences, visits and loyalty points. |
| **Generate Juice Bar Order** | `bar=None, item=None, quantity=None, order_date=None, status=None, overrides=None` | Generates a juice order with size, boosters, pricing, discount, VAT and total. |
| **Generate Juice Cleanse Pack** | `bar=None, recipe=None, name=None, days=None, juices_per_day=None, status=None, overrides=None` | Generates a cleanse pack with days, juices per day, total bottles, size, price, VAT and total. |
| **Generate Juice Bar Subscription** | `bar=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a subscription with plan, juices per week, fee, fallback discount, VAT and total. |
| **Generate Juice Bar Catering Order** | `bar=None, item=None, cups=None, event_date=None, status=None, overrides=None` | Generates a catering order with cups, event, delivery fee, discount, VAT, total and deposit. |
| **Generate Juice Bar Invoice** | `bar=None, order=None, cleanse_pack=None, subscription=None, catering=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled juice-bar invoice from orders, cleanse packs, subscriptions and catering. |

### 138. Cloud Migration Projects — `CloudMigrationDataGenerator`

Cloud-migration companies, architects, projects, workloads, migration waves, cutovers, validation reports, cost estimates, risks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/CloudMigrationDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Cloud Migration Company    city=Riyadh
    ${project}=    Generate Cloud Migration Project    target_provider=AWS
    ${workload}=    Generate Cloud Workload    workload_type=Databases
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cloud Migration Providers** | — | Returns supported cloud providers. |
| **Get Cloud Migration Strategies** | — | Returns supported migration strategies. |
| **Generate Cloud Migration Company** | `name=None, city=None, status=None, overrides=None` | Generates a cloud-migration consulting company with providers, architects, services and rates. |
| **Generate Cloud Architect** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a cloud architect profile with specialty, certifications, experience and hourly rate. |
| **Generate Cloud Migration Project** | `company=None, architect=None, client_name=None, project_name=None, target_provider=None, workload_type=None, strategy=None, start_date=None, weeks=None, budget=None, status=None, overrides=None` | Generates a cloud migration project with provider, strategy, timeline, budget, savings and status. |
| **Generate Cloud Workload** | `project=None, name=None, workload_type=None, cpu_cores=None, ram_gb=None, storage_gb=None, instances=None, status=None, overrides=None` | Generates a workload with resources, current cost, estimated target cost, savings and status. |
| **Generate Migration Wave** | `project=None, name=None, start_date=None, workloads_count=None, status=None, overrides=None` | Generates a migration wave with schedule, workload count, cutover date, risk and status. |
| **Generate Migration Cutover** | `project=None, wave=None, cutover_date=None, scheduled_start_time=None, window_minutes=None, status=None, overrides=None` | Generates a cutover plan with schedule, downtime, rollback readiness, tasks and status. |
| **Generate Cloud Migration Validation** | `project=None, wave=None, validation_date=None, tests_count=None, status=None, overrides=None` | Generates a validation report with tests, pass/fail counts, pass percentage, issues and status. |
| **Generate Cloud Cost Estimate** | `project=None, compute_cost=None, storage_cost=None, network_cost=None, support_cost=None, migration_tool_cost=None, discount_percent=None, status=None, overrides=None` | Generates a monthly cloud cost estimate with components, discount, VAT, total and savings. |
| **Generate Cloud Migration Risk** | `project=None, title=None, category=None, probability=None, impact=None, status=None, overrides=None` | Generates a migration risk with category, probability, impact, score, mitigation and status. |
| **Generate Cloud Migration Invoice** | `company=None, project=None, cost_estimate=None, consulting_fee=None, training_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cloud-migration invoice from projects, cost estimates, consulting and training fees. |

### 139. Table Tennis Clubs — `TableTennisClubDataGenerator`

Table-tennis clubs, players, coaches, tables, matches, tournaments, entries, training sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/TableTennisClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Table Tennis Club    city=Riyadh
    ${player}=    Generate Table Tennis Player    level=Advanced
    ${match}=    Generate Table Tennis Match    games_home=3    games_away=1
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Table Tennis Club Levels** | — | Returns supported table tennis skill levels. |
| **Get Table Tennis Club Rubber Types** | — | Returns supported table tennis rubber types. |
| **Generate Table Tennis Club** | `name=None, city=None, status=None, overrides=None` | Generates a table-tennis club with tables, players, coaches, facilities, tiers and pricing. |
| **Generate Table Tennis Player** | `club=None, name=None, level=None, rating=None, status=None, overrides=None` | Generates a table tennis player with grip, handedness, equipment, rating, wins and contact details. |
| **Generate Table Tennis Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a table tennis coach with specialty, certifications, experience and hourly rate. |
| **Generate Table Tennis Table** | `club=None, name=None, table_type=None, status=None, overrides=None` | Generates a table-tennis table with type, brand, dimensions, surface, condition and hourly rate. |
| **Generate Table Tennis Match** | `club=None, table=None, home_player=None, away_player=None, match_date=None, match_format=None, games_home=None, games_away=None, status=None, overrides=None` | Generates a match with players, table, format, games, winner, duration and status. |
| **Generate Table Tennis Tournament** | `club=None, name=None, category=None, start_date=None, days=None, players=None, status=None, overrides=None` | Generates a tournament with category, dates, player count, entry fee, prize pool and status. |
| **Generate Table Tennis Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, entry fee, payment state and status. |
| **Generate Table Tennis Training Session** | `club=None, coach=None, table=None, session_date=None, duration_minutes=None, focus=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, table, schedule, focus, attendees and total fee. |
| **Generate Table Tennis Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a table tennis club membership with tier, fees, benefits, validity and status. |
| **Generate Table Tennis Club Invoice** | `club=None, membership=None, tournament_entry=None, coaching_fee=None, table_booking_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled table-tennis invoice from memberships, entries, coaching and table fees. |

### 140. Speech Therapy Clinics — `SpeechTherapyClinicDataGenerator`

Speech-therapy clinics, therapists, patients, assessments, sessions, treatment plans, appointments, progress reports, exercise programs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/SpeechTherapyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Speech Therapy Clinic    city=Riyadh
    ${assessment}=    Generate Speech Assessment    condition="Speech Delay"
    ${session}=    Generate Speech Therapy Session    duration_minutes=45
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Speech Therapy Conditions** | — | Returns supported speech and language conditions. |
| **Get Speech Therapy Methods** | — | Returns supported speech therapy methods. |
| **Generate Speech Therapy Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a speech-therapy clinic with rooms, therapists, services, equipment, insurers and fees. |
| **Generate Speech Therapist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a speech therapist with specialty, certifications, languages, experience and rating. |
| **Generate Speech Therapy Patient** | `clinic=None, name=None, age_group=None, status=None, overrides=None` | Generates a patient profile with conditions, age, communication level, referral and contact details. |
| **Generate Speech Assessment** | `clinic=None, patient=None, therapist=None, condition=None, assessment_date=None, status=None, overrides=None` | Generates a speech assessment with domain scores, overall score, severity, diagnosis and fee. |
| **Generate Speech Therapy Session** | `clinic=None, patient=None, therapist=None, method=None, session_date=None, duration_minutes=None, status=None, overrides=None` | Generates a therapy session with method, schedule, goals, progress rating, cost, VAT and total. |
| **Generate Speech Therapy Plan** | `clinic=None, patient=None, therapist=None, assessment=None, start_date=None, weeks=None, sessions_per_week=None, status=None, overrides=None` | Generates a therapy plan with duration, sessions included, goals, fees, VAT and total. |
| **Generate Speech Therapy Appointment** | `clinic=None, patient=None, therapist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Speech Therapy Progress Report** | `clinic=None, patient=None, therapist=None, plan=None, report_date=None, status=None, overrides=None` | Generates a progress report with sessions attended, goal progress, recommendation and review date. |
| **Generate Speech Therapy Exercise Program** | `clinic=None, patient=None, therapist=None, program_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a home practice program with exercises, daily minutes, duration, review date and status. |
| **Generate Speech Therapy Clinic Invoice** | `clinic=None, assessment=None, session=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled speech-therapy invoice from assessments, sessions, plans and appointments. |

### 141. Roofing Contractors — `RoofingContractorDataGenerator`

Roofing companies, crews, customers, roofs, inspections, quotes, jobs, material orders, warranties and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/RoofingContractorDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Roofing Company    city=Riyadh
    ${roof}=    Generate Roof    roof_type=Tiled
    ${quote}=    Generate Roofing Quote    roof=${roof}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Roofing Types** | — | Returns supported roof types. |
| **Get Roofing Materials** | — | Returns supported roofing materials. |
| **Generate Roofing Company** | `name=None, city=None, status=None, overrides=None` | Generates a roofing company with crews, licenses, services, warranties, insurance and pricing. |
| **Generate Roofing Crew** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a roofing crew with foreman, workers, certifications, equipment and experience. |
| **Generate Roofing Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a roofing customer with property type, address, contact and preferred service times. |
| **Generate Roof** | `company=None, customer=None, roof_type=None, material=None, area_sqm=None, status=None, overrides=None` | Generates a roof with type, material, area, slope, age, condition and last inspection. |
| **Generate Roof Inspection** | `company=None, roof=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a roof inspection with score, findings, result, repair estimate and next inspection. |
| **Generate Roofing Quote** | `company=None, customer=None, roof=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a roofing quote with material, labor, removal costs, discount, VAT and total. |
| **Generate Roofing Job** | `company=None, roof=None, crew=None, service_type=None, service_date=None, days=None, status=None, overrides=None` | Generates a roofing job with crew, schedule, duration, material, labor, VAT and total. |
| **Generate Roofing Materials Order** | `company=None, supplier_name=None, material=None, quantity_sqm=None, order_date=None, status=None, overrides=None` | Generates a materials order with quantity, unit cost, delivery, VAT and total. |
| **Generate Roofing Warranty** | `company=None, roof=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a roofing warranty with coverage, exclusions, dates, claim status and status. |
| **Generate Roofing Invoice** | `company=None, job=None, materials_order=None, inspection_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled roofing invoice from jobs, material orders and inspection fees. |

### 142. Archery Tag Arenas — `ArcheryTagDataGenerator`

Archery tag arenas, players, coaches, zones, sessions, tournaments, entries, equipment rentals, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ArcheryTagDataGenerator.py`

**Example:**

```robot
    ${range}=    Generate Archery Tag Arena    city=Riyadh
    ${member}=    Generate Archery Tag Player    bow_type=Recurve
    ${session}=    Generate Archery Tag Session    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Archery Tag Bow Types** | — | Returns supported archery bow types. |
| **Get Archery Tag Game Modes** | — | Returns supported archery disciplines. |
| **Generate Archery Tag Arena** | `name=None, city=None, status=None, overrides=None` | Generates an archery range with facilities, lanes, members, coaches, disciplines and pricing. |
| **Generate Archery Tag Player** | `archery_range=None, name=None, bow_type=None, skill_level=None, status=None, overrides=None` | Generates an archery member with bow type, skill level, membership tier, scores and contact details. |
| **Generate Archery Tag Coach** | `archery_range=None, name=None, specialty=None, status=None, overrides=None` | Generates an archery coach with specialty, certifications, experience, languages and hourly rate. |
| **Generate Archery Tag Zone** | `archery_range=None, lane_number=None, distance_m=None, indoor=None, status=None, overrides=None` | Generates an archery lane with distance, indoor flag, target type, lighting, condition and hourly rate. |
| **Generate Archery Tag Session** | `archery_range=None, member=None, coach=None, lane=None, session_date=None, duration_minutes=None, arrows=None, status=None, overrides=None` | Generates an archery session with coach, lane, schedule, arrows, fee, VAT and total. |
| **Generate Archery Tag Tournament** | `archery_range=None, name=None, discipline=None, start_date=None, days=None, registered_count=None, status=None, overrides=None` | Generates an archery competition with discipline, dates, entries, fees, prize pool and status. |
| **Generate Archery Tag Tournament Entry** | `archery_range=None, competition=None, member=None, entry_date=None, status=None, overrides=None` | Generates a competition entry with seed, bow class, fee, payment state and status. |
| **Generate Archery Tag Equipment Rental** | `archery_range=None, member=None, equipment=None, rental_date=None, hours=None, status=None, overrides=None` | Generates an equipment rental with gear package, hours, deposit, fee, VAT and total. |
| **Generate Archery Tag Membership** | `archery_range=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates an archery membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Archery Tag Invoice** | `archery_range=None, membership=None, session=None, equipment_rental=None, competition_entry=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled archery invoice from memberships, sessions, rentals and entries. |

### 143. Pizzerias — `PizzeriaDataGenerator`

Pizzerias, chefs, menu items, customers, orders, catering orders, subscriptions, suppliers, deliveries and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/PizzeriaDataGenerator.py`

**Example:**

```robot
    ${pizzeria}=    Generate Pizzeria    city=Riyadh
    ${pizza}=    Generate Pizza Menu Item    size=Large
    ${order}=    Generate Pizza Order    quantity=2    toppings=Olives
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pizzeria Crust Types** | — | Returns supported pizza crust types. |
| **Get Pizzeria Toppings** | — | Returns supported pizza toppings. |
| **Generate Pizzeria** | `name=None, city=None, status=None, overrides=None` | Generates a pizzeria with ovens, staff, sizes, crusts, toppings, services, pricing and status. |
| **Generate Pizza Chef** | `pizzeria=None, name=None, specialty=None, status=None, overrides=None` | Generates a pizza chef with specialty, certifications, shift, experience, hourly rate and status. |
| **Generate Pizza Menu Item** | `pizzeria=None, name=None, size=None, crust=None, price=None, overrides=None` | Generates a pizza menu item with size, crust, toppings, allergens, cost, margin and price. |
| **Generate Pizzeria Customer** | `pizzeria=None, name=None, customer_type=None, status=None, overrides=None` | Generates a pizzeria customer with contact, preferences, address, loyalty and status. |
| **Generate Pizza Order** | `pizzeria=None, menu_item=None, customer=None, quantity=None, size=None, toppings=None, order_date=None, status=None, overrides=None` | Generates a pizza order with size, toppings, unit price, subtotal, discount, delivery, VAT and total. |
| **Generate Pizza Catering Order** | `pizzeria=None, customer=None, menu_item=None, guests=None, event_date=None, status=None, overrides=None` | Generates a catering order with guest count, pizzas required, subtotal, delivery, service, VAT and total. |
| **Generate Pizzeria Subscription** | `pizzeria=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a pizza subscription with plan, weekly pizzas, discount, VAT, total and remaining deliveries. |
| **Generate Pizzeria Supplier** | `pizzeria=None, name=None, category=None, status=None, overrides=None` | Generates a pizzeria supplier with category, products, lead time, payment terms and rating. |
| **Generate Pizza Delivery** | `pizzeria=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a delivery record with driver, distance, fee, timings, tip and status. |
| **Generate Pizzeria Invoice** | `pizzeria=None, order=None, catering_order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pizzeria invoice from orders, catering, subscriptions and deliveries. |

### 144. Managed IT Services — `ManagedITServicesDataGenerator`

Managed IT providers, technicians, clients, devices, contracts, support tickets, backup jobs, security audits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/ManagedITServicesDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Managed IT Company    city=Riyadh
    ${contract}=    Generate Managed IT Contract    months=12
    ${ticket}=    Generate IT Support Ticket    priority=High
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Managed IT Service Plans** | — | Returns supported managed IT service plan names. |
| **Get Managed IT Device Types** | — | Returns supported managed IT device types. |
| **Generate Managed IT Company** | `name=None, city=None, status=None, overrides=None` | Generates a managed IT services company with team, clients, plans, certifications, coverage and status. |
| **Generate IT Support Technician** | `company=None, name=None, tier=None, specialty=None, status=None, overrides=None` | Generates an IT support technician with tier, specialty, certifications, shift and hourly rate. |
| **Generate Managed IT Client** | `company=None, name=None, industry=None, employees=None, status=None, overrides=None` | Generates a managed IT client with industry, size, sites, contacts, devices and status. |
| **Generate Client Device** | `company=None, client=None, device_type=None, hostname=None, operating_system=None, status=None, overrides=None` | Generates a managed client device with type, OS, specs, license, antivirus, last seen and status. |
| **Generate Managed IT Contract** | `company=None, client=None, plan=None, devices_count=None, months=None, start_date=None, status=None, overrides=None` | Generates a managed IT contract with plan, devices, monthly per-device fee, discount, VAT and total. |
| **Generate IT Support Ticket** | `company=None, client=None, device=None, technician=None, issue_type=None, priority=None, opened_date=None, status=None, overrides=None` | Generates a support ticket with priority, SLA targets, resolution time, billable cost, VAT and total. |
| **Generate Backup Job** | `company=None, client=None, device=None, backup_date=None, size_gb=None, transfer_speed_mbps=None, status=None, overrides=None` | Generates a backup job with size, duration, transfer speed, storage cost, integrity and status. |
| **Generate Security Audit** | `company=None, client=None, audit_date=None, findings=None, status=None, overrides=None` | Generates a security audit with findings, score, risk level, remediation cost, VAT and total. |
| **Generate Managed IT Invoice** | `company=None, contract=None, ticket=None, backup_job=None, security_audit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled managed IT invoice from contracts, tickets, backups and audits. |

### 145. Padel Clubs — `PadelCourtDataGenerator`

Padel clubs, players, coaches, courts, bookings, matches, tournaments, entries, training sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/PadelCourtDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Padel Club    city=Riyadh
    ${player}=    Generate Padel Player    level=Intermediate
    ${booking}=    Generate Padel Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Padel Court Levels** | — | Returns supported padel skill levels. |
| **Get Padel Court Types** | — | Returns supported padel court types. |
| **Generate Padel Club** | `name=None, city=None, status=None, overrides=None` | Generates a padel club with courts, players, coaches, surfaces, facilities, tiers and pricing. |
| **Generate Padel Player** | `club=None, name=None, level=None, position=None, status=None, overrides=None` | Generates a padel player with level, preferred side, rating, statistics and contact details. |
| **Generate Padel Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a padel coach with specialty, certifications, experience, languages and hourly rate. |
| **Generate Padel Court** | `club=None, name=None, court_type=None, surface=None, status=None, overrides=None` | Generates a padel court with type, surface, dimensions, glass walls, lighting, rate and condition. |
| **Generate Padel Booking** | `club=None, court=None, player=None, booking_date=None, start_time=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, subtotal, discount, VAT and total. |
| **Generate Padel Match** | `club=None, court=None, home_player=None, away_player=None, match_date=None, sets_home=None, sets_away=None, status=None, overrides=None` | Generates a padel match with players, court, sets, winner, duration and status. |
| **Generate Padel Tournament** | `club=None, name=None, category=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a tournament with category, dates, teams, entry fee, total fees, prize pool and status. |
| **Generate Padel Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, team name, fee, payment state and status. |
| **Generate Padel Training Session** | `club=None, coach=None, court=None, player=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, court, schedule, attendees, costs, VAT and total. |
| **Generate Padel Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a padel membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Padel Club Invoice** | `club=None, booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled padel invoice from bookings, entries, training and memberships. |

### 146. Dermatology Clinics — `DermatologyClinicDataGenerator`

Dermatology clinics, dermatologists, patients, consultations, procedures, treatment plans, appointments, prescriptions, skin analyses and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/DermatologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Dermatology Clinic    city=Riyadh
    ${patient}=    Generate Dermatology Patient    condition=Acne
    ${consult}=    Generate Dermatology Consultation    duration_minutes=30
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Dermatology Conditions** | — | Returns supported dermatology conditions. |
| **Get Dermatology Treatments** | — | Returns supported dermatology treatments. |
| **Generate Dermatology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a dermatology clinic with rooms, dermatologists, services, equipment, insurers and fees. |
| **Generate Dermatologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a dermatologist with specialty, certifications, languages, experience and consultation fee. |
| **Generate Dermatology Patient** | `clinic=None, name=None, condition=None, skin_type=None, status=None, overrides=None` | Generates a patient profile with condition, skin type, allergies, history and contact details. |
| **Generate Dermatology Consultation** | `clinic=None, patient=None, dermatologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, duration, fee, VAT, total and follow-up date. |
| **Generate Dermatology Procedure** | `clinic=None, patient=None, dermatologist=None, procedure_name=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a dermatology procedure with type, area, duration, cost, discount, VAT and total. |
| **Generate Dermatology Treatment Plan** | `clinic=None, patient=None, dermatologist=None, consultation=None, treatment_name=None, start_date=None, sessions=None, status=None, overrides=None` | Generates a treatment plan with sessions, fees, discount, VAT, total and remaining sessions. |
| **Generate Dermatology Appointment** | `clinic=None, patient=None, dermatologist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Dermatology Prescription** | `clinic=None, patient=None, dermatologist=None, medication_name=None, prescription_date=None, duration_days=None, status=None, overrides=None` | Generates a prescription with medication, dosage, frequency, duration, refill count and status. |
| **Generate Dermatology Skin Analysis** | `clinic=None, patient=None, dermatologist=None, analysis_date=None, oiliness=None, hydration=None, sensitivity=None, status=None, overrides=None` | Generates a skin analysis with scores, skin type, concerns, overall score and recommendations. |
| **Generate Dermatology Clinic Invoice** | `clinic=None, consultation=None, procedure=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled dermatology invoice from consultations, procedures, plans and appointments. |

### 147. Garage Door Services — `GarageDoorDataGenerator`

Garage-door companies, technicians, customers, door units, inspections, quotes, installation jobs, repair orders, warranties and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/GarageDoorDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Garage Door Company    city=Riyadh
    ${door}=    Generate Garage Door Unit    door_type=Sectional
    ${quote}=    Generate Garage Door Quote    door=${door}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Garage Door Types** | — | Returns supported garage door types. |
| **Get Garage Door Materials** | — | Returns supported garage door materials. |
| **Generate Garage Door Company** | `name=None, city=None, status=None, overrides=None` | Generates a garage-door company with technicians, services, door types, warranties and pricing. |
| **Generate Garage Door Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a garage-door technician with specialty, certifications, experience, vehicle and rating. |
| **Generate Garage Door Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a garage-door customer with property type, address, contact and preferred service times. |
| **Generate Garage Door Unit** | `company=None, customer=None, door_type=None, material=None, width_m=None, height_m=None, status=None, overrides=None` | Generates a garage door unit with type, material, dimensions, opener, age and condition. |
| **Generate Garage Door Inspection** | `company=None, door=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates an inspection with safety checks, score, findings, result, repair estimate and next date. |
| **Generate Garage Door Quote** | `company=None, customer=None, door=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a quote with door area, material, labor, removal, discount, VAT and total. |
| **Generate Garage Door Installation Job** | `company=None, door=None, technician=None, service_date=None, days=None, status=None, overrides=None` | Generates an installation job with technician, schedule, duration, costs, VAT and total. |
| **Generate Garage Door Repair Order** | `company=None, door=None, technician=None, repair_date=None, issue=None, hours=None, status=None, overrides=None` | Generates a repair order with issue, parts, labor, callout, VAT and total. |
| **Generate Garage Door Warranty** | `company=None, door=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a warranty with coverage, exclusions, dates, claim state and status. |
| **Generate Garage Door Invoice** | `company=None, quote=None, job=None, repair_order=None, inspection_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled garage-door invoice from quotes, jobs, repairs and inspection fees. |

### 148. Botanical Gardens — `BotanicalGardenDataGenerator`

Botanical gardens, guides, visitors, plants, tours, workshops, plant sale orders, annual passes, seed batches and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BotanicalGardenDataGenerator.py`

**Example:**

```robot
    ${garden}=    Generate Botanical Garden Park    city=Riyadh
    ${plant}=    Generate Botanical Garden Plant    plant_type=Succulent
    ${tour}=    Generate Botanical Garden Tour    group_size=20
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Botanical Garden Zones** | — | Returns supported botanical garden zones. |
| **Get Botanical Garden Plant Types** | — | Returns supported botanical garden plant types. |
| **Generate Botanical Garden Park** | `name=None, city=None, status=None, overrides=None` | Generates a botanical garden with zones, plant collections, facilities, pricing and status. |
| **Generate Botanical Garden Guide** | `garden=None, name=None, specialty=None, status=None, overrides=None` | Generates a garden guide with specialty, languages, certifications, experience and rating. |
| **Generate Botanical Garden Visitor** | `garden=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a visitor with type, group size, preferred zone, visit history and membership state. |
| **Generate Botanical Garden Plant** | `garden=None, common_name=None, plant_type=None, zone=None, planted_date=None, status=None, overrides=None` | Generates a plant with botanical identity, zone, care needs, age, health and conservation status. |
| **Generate Botanical Garden Tour** | `garden=None, guide=None, tour_date=None, start_time=None, duration_minutes=None, group_size=None, theme=None, status=None, overrides=None` | Generates a guided tour with schedule, group size, theme, price, discount, VAT and total. |
| **Generate Botanical Garden Workshop** | `garden=None, guide=None, title=None, workshop_date=None, duration_minutes=None, capacity=None, attendees=None, status=None, overrides=None` | Generates a workshop with topic, schedule, capacity, attendees, price, discount, VAT and total. |
| **Generate Botanical Garden Plant Sale Order** | `garden=None, plant=None, visitor=None, quantity=None, order_date=None, status=None, overrides=None` | Generates a plant sale order with plant, quantity, subtotal, discount, VAT and total. |
| **Generate Botanical Garden Annual Pass** | `garden=None, holder_name=None, pass_type=None, months=None, start_date=None, status=None, overrides=None` | Generates an annual pass with type, holders, validity, benefits, discount, VAT and total. |
| **Generate Botanical Garden Seed Batch** | `garden=None, plant=None, collection_date=None, quantity=None, germination_rate=None, status=None, overrides=None` | Generates a seed batch with quantity, germination rate, expected germinants, viability and status. |
| **Generate Botanical Garden Invoice** | `garden=None, tour=None, workshop=None, plant_sale_order=None, annual_pass=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled botanical garden invoice from tours, workshops, sales and passes. |

### 149. Meal Prep Kitchens — `MealPrepDataGenerator`

Meal-prep kitchens, chefs, menu items, customers, orders, weekly subscriptions, deliveries, suppliers, production batches and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/MealPrepDataGenerator.py`

**Example:**

```robot
    ${kitchen}=    Generate Meal Prep Kitchen    city=Riyadh
    ${item}=    Generate Meal Prep Menu Item    meal_type=Lunch
    ${order}=    Generate Meal Prep Order    quantity=5
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Meal Prep Plan Types** | — | Returns supported meal-prep plan types. |
| **Get Meal Prep Dietary Preferences** | — | Returns supported meal-prep dietary preferences. |
| **Generate Meal Prep Kitchen** | `name=None, city=None, status=None, overrides=None` | Generates a meal-prep kitchen with capacity, plans, equipment, certifications, fleet and status. |
| **Generate Meal Prep Chef** | `kitchen=None, name=None, specialty=None, status=None, overrides=None` | Generates a meal-prep chef with specialty, certifications, shift, capacity, hourly rate and status. |
| **Generate Meal Prep Menu Item** | `kitchen=None, name=None, meal_type=None, size=None, price=None, calories=None, protein_g=None, overrides=None` | Generates a menu item with macros, ingredients, allergens, dietary tags, cost, margin and price. |
| **Generate Meal Prep Customer** | `kitchen=None, name=None, customer_type=None, plan_type=None, status=None, overrides=None` | Generates a customer with type, plan, dietary preferences, allergies, delivery preferences and spend. |
| **Generate Meal Prep Order** | `kitchen=None, menu_item=None, customer=None, quantity=None, size=None, order_date=None, status=None, overrides=None` | Generates a meal order with size, quantity, unit price, subtotal, discount, delivery, VAT and total. |
| **Generate Meal Prep Weekly Subscription** | `kitchen=None, customer=None, plan_type=None, weeks=None, start_date=None, status=None, overrides=None` | Generates a weekly subscription with meals included, delivered/remaining counts, discount, VAT and total. |
| **Generate Meal Prep Delivery** | `kitchen=None, order=None, subscription=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a delivery with driver, distance, stops, fee, tip, timing and status. |
| **Generate Meal Prep Supplier** | `kitchen=None, name=None, category=None, status=None, overrides=None` | Generates a supplier with category, products, lead time, payment terms, quality and status. |
| **Generate Meal Prep Batch** | `kitchen=None, menu_item=None, chef=None, batch_date=None, quantity=None, rejected=None, status=None, overrides=None` | Generates a production batch with produced/rejected/available portions, costs, expiry and status. |
| **Generate Meal Prep Invoice** | `kitchen=None, order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled meal-prep invoice from orders, subscriptions and deliveries. |

### 150. Data Analytics Consultancies — `DataAnalyticsDataGenerator`

Data analytics companies, engineers, clients, datasets, projects, dashboards, reports, pipeline runs, subscription contracts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/DataAnalyticsDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Data Analytics Company    city=Riyadh
    ${project}=    Generate Data Analytics Project    weeks=8
    ${run}=    Generate Data Analytics Pipeline Run    rows_processed=100000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Data Analytics Tools** | — | Returns supported data analytics tools. |
| **Get Data Analytics Project Types** | — | Returns supported data analytics project types. |
| **Generate Data Analytics Company** | `name=None, city=None, status=None, overrides=None` | Generates an analytics consultancy with team, clients, tools, services, certifications and pricing. |
| **Generate Data Analytics Engineer** | `company=None, name=None, role=None, seniority=None, status=None, overrides=None` | Generates a data engineer with role, seniority, skills, certifications, rate and status. |
| **Generate Data Analytics Client** | `company=None, name=None, industry=None, employees=None, status=None, overrides=None` | Generates a client with industry, size, data maturity, tools, plan and contact details. |
| **Generate Data Analytics Dataset** | `company=None, client=None, name=None, domain=None, rows_count=None, columns_count=None, size_gb=None, status=None, overrides=None` | Generates a dataset with source, schema, rows, columns, size, quality, PII, refresh and status. |
| **Generate Data Analytics Project** | `company=None, client=None, engineer=None, name=None, project_type=None, start_date=None, weeks=None, budget=None, status=None, overrides=None` | Generates an analytics project with schedule, budget, estimated/actual hours, cost and status. |
| **Generate Data Analytics Dashboard** | `project=None, client=None, name=None, tool=None, pages_count=None, charts_count=None, status=None, overrides=None` | Generates a dashboard with tool, pages, charts, data sources, users, load time, security and status. |
| **Generate Data Analytics Report** | `project=None, client=None, name=None, report_type=None, report_date=None, period_days=None, status=None, overrides=None` | Generates an analytics report with period, metrics, pages, insights, action items and status. |
| **Generate Data Analytics Pipeline Run** | `project=None, dataset=None, pipeline_name=None, run_date=None, rows_processed=None, rows_failed=None, duration_minutes=None, sla_minutes=None, status=None, overrides=None` | Generates a pipeline run with rows succeeded/failed, success rate, duration, SLA and compute cost. |
| **Generate Data Analytics Subscription Contract** | `company=None, client=None, plan=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None` | Generates a subscription contract with plan, term, fees, discount, VAT, total and status. |
| **Generate Data Analytics Invoice** | `company=None, contract=None, project=None, pipeline_run=None, report=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled analytics invoice from contracts, projects, pipeline runs and reports. |

### 151. Darts Clubs — `DartsClubDataGenerator`

Darts clubs, players, coaches, boards, board bookings, matches, tournaments, entries, practice sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/DartsClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Darts Club    city=Riyadh
    ${player}=    Generate Darts Player    level=Intermediate
    ${match}=    Generate Darts Match    legs_home=4    legs_away=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Darts Club Game Types** | — | Returns supported darts game types. |
| **Get Darts Club Membership Tiers** | — | Returns supported darts club membership tiers. |
| **Generate Darts Club** | `name=None, city=None, status=None, overrides=None` | Generates a darts club with boards, members, coaches, facilities, tiers and pricing. |
| **Generate Darts Player** | `club=None, name=None, level=None, status=None, overrides=None` | Generates a darts player with level, throw style, averages, match stats and contact details. |
| **Generate Darts Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a darts coach with specialty, certifications, experience, languages and hourly rate. |
| **Generate Darts Board** | `club=None, name=None, board_type=None, brand=None, status=None, overrides=None` | Generates a darts board with type, brand, condition, lighting, scoring and hourly rate. |
| **Generate Darts Board Booking** | `club=None, board=None, player=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a board booking with date, duration, hourly rate, subtotal, discount, VAT and total. |
| **Generate Darts Match** | `club=None, board=None, home_player=None, away_player=None, game_type=None, match_date=None, legs_home=None, legs_away=None, status=None, overrides=None` | Generates a darts match with players, legs, winner, averages, duration and status. |
| **Generate Darts Tournament** | `club=None, name=None, game_type=None, start_date=None, days=None, players=None, status=None, overrides=None` | Generates a darts tournament with game type, dates, players, fees, prize pool and status. |
| **Generate Darts Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Darts Practice Session** | `club=None, coach=None, board=None, player=None, session_date=None, duration_minutes=None, darts_thrown=None, status=None, overrides=None` | Generates a practice session with coach, board, duration, darts thrown, costs, VAT and total. |
| **Generate Darts Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a darts membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Darts Club Invoice** | `club=None, booking=None, tournament_entry=None, practice_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled darts invoice from bookings, entries, practice sessions and memberships. |

### 152. Cardiology Clinics — `CardiologyClinicDataGenerator`

Cardiology clinics, cardiologists, patients, consultations, diagnostic tests, procedures, treatment plans, appointments, prescriptions and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/CardiologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Cardiology Clinic    city=Riyadh
    ${patient}=    Generate Cardiology Patient    condition=Hypertension
    ${test}=    Generate Cardiology Diagnostic Test    test_name=ECG
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cardiology Conditions** | — | Returns supported cardiology conditions. |
| **Get Cardiology Procedures** | — | Returns supported cardiology diagnostic procedures and tests. |
| **Generate Cardiology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a cardiology clinic with cardiologists, labs, equipment, services, insurers and fees. |
| **Generate Cardiologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a cardiologist with specialty, certifications, languages, experience and consultation fee. |
| **Generate Cardiology Patient** | `clinic=None, name=None, condition=None, status=None, overrides=None` | Generates a patient profile with condition, risk factors, vitals, history and contact details. |
| **Generate Cardiology Consultation** | `clinic=None, patient=None, cardiologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, vitals, risk assessment, fee, VAT, total and follow-up. |
| **Generate Cardiology Diagnostic Test** | `clinic=None, patient=None, cardiologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a diagnostic test with results, findings, cost, VAT and total. |
| **Generate Cardiology Procedure** | `clinic=None, patient=None, cardiologist=None, procedure_name=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a cardiac procedure with type, duration, room, cost, discount, VAT and total. |
| **Generate Cardiology Treatment Plan** | `clinic=None, patient=None, cardiologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with medications, monitoring, duration, discount, VAT and total. |
| **Generate Cardiology Appointment** | `clinic=None, patient=None, cardiologist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Cardiology Prescription** | `clinic=None, patient=None, cardiologist=None, medication_name=None, prescription_date=None, duration_days=None, status=None, overrides=None` | Generates a prescription with medication, dosage, frequency, duration, refills and status. |
| **Generate Cardiology Clinic Invoice** | `clinic=None, consultation=None, diagnostic_test=None, procedure=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cardiology invoice from consultations, tests, procedures, plans and appointments. |

### 153. Solar Panel Installations — `SolarPanelInstallationDataGenerator`

Solar-installation companies, technicians, customers, site assessments, panels, quotes, projects, maintenance visits, warranties and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/SolarPanelInstallationDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Solar Installation Company    city=Riyadh
    ${assessment}=    Generate Solar Site Assessment    monthly_bill=1500
    ${quote}=    Generate Solar Installation Quote    battery_count=1
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Solar Installation System Types** | — | Returns supported solar-installation system types. |
| **Get Solar Installation Panel Types** | — | Returns supported solar-panel types. |
| **Generate Solar Installation Company** | `name=None, city=None, status=None, overrides=None` | Generates a solar installation company with crews, certifications, services, pricing and status. |
| **Generate Solar Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a solar technician with specialty, certifications, experience, vehicle and rating. |
| **Generate Solar Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a solar customer with property type, address, monthly bill and preferred service times. |
| **Generate Solar Site Assessment** | `company=None, customer=None, roof_type=None, monthly_bill=None, roof_area_sqm=None, assessment_date=None, status=None, overrides=None` | Generates a site assessment that derives system size, annual production, savings and payback. |
| **Generate Solar Panel Product** | `company=None, brand=None, wattage=None, panel_type=None, price=None, status=None, overrides=None` | Generates a solar panel with type, wattage, efficiency, dimensions, warranty, price and status. |
| **Generate Solar Installation Quote** | `company=None, customer=None, assessment=None, panel=None, battery_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a quote with derived panel count, equipment, labor, battery, discount, VAT and total. |
| **Generate Solar Installation Project** | `company=None, customer=None, quote=None, technician=None, start_date=None, days=None, status=None, overrides=None` | Generates an installation project with schedule, crew, materials, costs, VAT and total. |
| **Generate Solar Maintenance Visit** | `company=None, project=None, technician=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a maintenance visit with tasks, hours, labor, parts, VAT and total. |
| **Generate Solar Warranty** | `company=None, project=None, warranty_type=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a warranty with coverage, exclusions, dates, claim state and status. |
| **Generate Solar Installation Invoice** | `company=None, quote=None, project=None, maintenance_visit=None, warranty=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled solar invoice from quotes, projects, maintenance visits and warranties. |

### 154. Pottery Studios — `PotteryStudioDataGenerator`

Pottery studios, instructors, members, workshop classes, enrollments, pieces, kiln firings, glazes, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/PotteryStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Pottery Studio    city=Riyadh
    ${studio_class}=    Generate Pottery Workshop Class    capacity=12
    ${firing}=    Generate Pottery Kiln Firing    pieces_count=20
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pottery Studio Clay Types** | — | Returns supported pottery clay types. |
| **Get Pottery Studio Techniques** | — | Returns supported pottery studio techniques. |
| **Generate Pottery Studio** | `name=None, city=None, status=None, overrides=None` | Generates a pottery studio with wheels, kilns, instructors, members, classes and pricing. |
| **Generate Pottery Instructor** | `studio=None, name=None, specialty=None, status=None, overrides=None` | Generates a pottery instructor with specialty, certifications, languages, rate and status. |
| **Generate Pottery Member** | `studio=None, name=None, skill_level=None, status=None, overrides=None` | Generates a pottery member with skill level, preferences, membership tier and contact details. |
| **Generate Pottery Workshop Class** | `studio=None, instructor=None, title=None, start_date=None, duration_hours=None, capacity=None, enrolled=None, status=None, overrides=None` | Generates a workshop class with schedule, capacity, enrolled count, fees, VAT and total. |
| **Generate Pottery Class Enrollment** | `studio=None, studio_class=None, member=None, enrollment_date=None, status=None, overrides=None` | Generates a class enrollment with fee, payment state, attendance and status. |
| **Generate Pottery Clay Piece** | `studio=None, member=None, studio_class=None, name=None, clay_type=None, technique=None, created_date=None, weight_kg=None, status=None, overrides=None` | Generates a pottery piece with clay, technique, weight, status and estimated value. |
| **Generate Pottery Kiln Firing** | `studio=None, instructor=None, firing_date=None, kiln_name=None, pieces_count=None, temperature_c=None, status=None, overrides=None` | Generates a kiln firing with temperature, duration, energy cost, pieces, VAT and total. |
| **Generate Pottery Glaze** | `studio=None, name=None, glaze_type=None, color=None, firing_temp_c=None, quantity_liters=None, status=None, overrides=None` | Generates a glaze with type, color, firing temperature, quantity, cost, VAT and total. |
| **Generate Pottery Studio Membership** | `studio=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a pottery membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Pottery Studio Invoice** | `studio=None, enrollment=None, kiln_firing=None, glaze=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pottery invoice from enrollments, kiln firings, glazes and memberships. |

### 155. Butcher Shops — `ButcherShopDataGenerator`

Butcher shops, butchers, customers, meat products, orders, deliveries, suppliers, meat box subscriptions, quality inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/ButcherShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Butcher Shop    city=Riyadh
    ${product}=    Generate Meat Product    weight_kg=2    price_per_kg=55
    ${order}=    Generate Meat Order    quantity_kg=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Butcher Shop Meat Types** | — | Returns supported butcher shop meat types. |
| **Get Butcher Shop Cut Types** | — | Returns supported butcher shop cut types. |
| **Generate Butcher Shop** | `name=None, city=None, status=None, overrides=None` | Generates a butcher shop with counters, cold rooms, butchers, services, prices and status. |
| **Generate Butcher** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a butcher with specialty, certifications, experience, languages and status. |
| **Generate Butcher Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a customer with type, contact, address, preferences and order history. |
| **Generate Meat Product** | `shop=None, name=None, meat_type=None, cut_type=None, weight_kg=None, price_per_kg=None, overrides=None` | Generates a meat product with type, cut, weight, price per kg, total price, cost, margin and shelf life. |
| **Generate Meat Order** | `shop=None, product=None, customer=None, quantity_kg=None, order_date=None, status=None, overrides=None` | Generates a meat order with weight, subtotal, discount, delivery, VAT and total. |
| **Generate Meat Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a meat delivery with driver, distance, cold-chain check, fee, tip and status. |
| **Generate Butcher Shop Supplier** | `shop=None, name=None, category=None, status=None, overrides=None` | Generates a supplier with category, products, lead time, cold chain, terms and status. |
| **Generate Meat Box Subscription** | `shop=None, customer=None, plan=None, weeks=None, start_date=None, status=None, overrides=None` | Generates a meat box subscription with plan, weekly boxes, discount, VAT, total and remaining boxes. |
| **Generate Meat Quality Inspection** | `shop=None, product=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a quality inspection with temperature, score, grade, findings and status. |
| **Generate Butcher Shop Invoice** | `shop=None, order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled butcher invoice from orders, subscriptions and deliveries. |

### 156. Software Companies — `SoftwareCompanyDataGenerator`

Software companies, developers, clients, projects, sprints, tickets, releases, licenses, maintenance contracts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/SoftwareCompanyDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Software Company    city=Riyadh
    ${project}=    Generate Software Development Project    weeks=8    budget=150000
    ${sprint}=    Generate Software Sprint    story_points_planned=40
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Software Company Roles** | — | Returns supported software company roles. |
| **Get Software Company Project Types** | — | Returns supported software project types. |
| **Generate Software Company** | `name=None, city=None, status=None, overrides=None` | Generates a software company with team, clients, services, stack, offices, pricing and status. |
| **Generate Software Developer** | `company=None, name=None, role=None, seniority=None, status=None, overrides=None` | Generates a software developer with role, seniority, skills, certifications, rate and status. |
| **Generate Software Client** | `company=None, name=None, industry=None, employees=None, status=None, overrides=None` | Generates a client with industry, size, contact, current systems, compliance and status. |
| **Generate Software Development Project** | `company=None, client=None, developer=None, name=None, project_type=None, start_date=None, weeks=None, budget=None, status=None, overrides=None` | Generates a software project with schedule, budget, hours, costs, progress and status. |
| **Generate Software Sprint** | `project=None, name=None, start_date=None, days=None, story_points_planned=None, status=None, overrides=None` | Generates a sprint with dates, planned/completed points, velocity, completion and status. |
| **Generate Software Ticket** | `project=None, sprint=None, developer=None, title=None, ticket_type=None, priority=None, estimated_hours=None, spent_hours=None, status=None, overrides=None` | Generates a software ticket with type, priority, assignee, estimates, spent hours, cost and status. |
| **Generate Software Release** | `project=None, version=None, release_date=None, environment=None, tickets_count=None, status=None, overrides=None` | Generates a release with version, environment, tickets, change summary, downtime and status. |
| **Generate Software Product License** | `company=None, client=None, product_name=None, seats=None, months=None, unit_price=None, start_date=None, status=None, overrides=None` | Generates a software license with seats, term, monthly fee, discount, VAT and total. |
| **Generate Software Maintenance Contract** | `company=None, client=None, plan=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None` | Generates a maintenance contract with plan, SLA, support hours, fees, discount, VAT and total. |
| **Generate Software Invoice** | `company=None, project=None, license=None, maintenance_contract=None, ticket=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled software invoice from projects, licenses, maintenance contracts and tickets. |

### 157. Snooker Clubs — `SnookerClubDataGenerator`

Snooker and pool clubs, players, coaches, tables, bookings, matches, tournaments, entries, practice sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SnookerClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Snooker Club    city=Riyadh
    ${player}=    Generate Snooker Player    level=Intermediate
    ${match}=    Generate Snooker Match    frames_home=4    frames_away=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Snooker Club Game Types** | — | Returns supported snooker and pool game types. |
| **Get Snooker Club Table Types** | — | Returns supported snooker and pool table types. |
| **Generate Snooker Club** | `name=None, city=None, status=None, overrides=None` | Generates a snooker club with tables, players, coaches, facilities, tiers and pricing. |
| **Generate Snooker Player** | `club=None, name=None, level=None, status=None, overrides=None` | Generates a snooker player with level, cue details, breaks, match stats and contact details. |
| **Generate Snooker Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a snooker coach with specialty, certifications, experience, languages and hourly rate. |
| **Generate Snooker Table** | `club=None, name=None, table_type=None, cloth_color=None, size_ft=None, status=None, overrides=None` | Generates a snooker or pool table with type, size, cloth, brand, condition and hourly rate. |
| **Generate Snooker Table Booking** | `club=None, table=None, player=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a table booking with duration, hourly rate, subtotal, discount, VAT and total. |
| **Generate Snooker Match** | `club=None, table=None, home_player=None, away_player=None, game_type=None, match_date=None, frames_home=None, frames_away=None, status=None, overrides=None` | Generates a snooker match with players, frames, winner, breaks, duration and status. |
| **Generate Snooker Tournament** | `club=None, name=None, game_type=None, start_date=None, days=None, players=None, status=None, overrides=None` | Generates a snooker tournament with game type, dates, players, fees, prize pool and status. |
| **Generate Snooker Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Snooker Practice Session** | `club=None, coach=None, table=None, player=None, session_date=None, duration_minutes=None, balls_potted=None, status=None, overrides=None` | Generates a practice session with coach, table, duration, balls potted, costs, VAT and total. |
| **Generate Snooker Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a snooker membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Snooker Club Invoice** | `club=None, booking=None, tournament_entry=None, practice_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled snooker invoice from bookings, entries, practice sessions and memberships. |

### 158. Orthopedic Clinics — `OrthopedicClinicDataGenerator`

Orthopedic clinics, surgeons, patients, consultations, imaging studies, procedures, treatment plans, appointments, prescriptions and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/OrthopedicClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Orthopedic Clinic    city=Riyadh
    ${patient}=    Generate Orthopedic Patient    condition=Knee Pain
    ${procedure}=    Generate Orthopedic Procedure    procedure_name=Arthroscopy
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Orthopedic Conditions** | — | Returns supported orthopedic conditions. |
| **Get Orthopedic Procedures** | — | Returns supported orthopedic diagnostic procedures and treatments. |
| **Generate Orthopedic Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an orthopedic clinic with surgeons, rooms, imaging, services, insurers and fees. |
| **Generate Orthopedic Surgeon** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an orthopedic surgeon with specialty, certifications, languages, experience and fee. |
| **Generate Orthopedic Patient** | `clinic=None, name=None, condition=None, pain_score=None, status=None, overrides=None` | Generates a patient profile with condition, injury details, pain score, severity and history. |
| **Generate Orthopedic Consultation** | `clinic=None, patient=None, surgeon=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, mobility, recommendations, fee, VAT and total. |
| **Generate Orthopedic Imaging Study** | `clinic=None, patient=None, surgeon=None, scan_type=None, scan_date=None, status=None, overrides=None` | Generates an imaging study with findings, score, cost, VAT and total. |
| **Generate Orthopedic Procedure** | `clinic=None, patient=None, surgeon=None, procedure_name=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates an orthopedic procedure with type, room, anesthesia, cost, discount, VAT and total. |
| **Generate Orthopedic Treatment Plan** | `clinic=None, patient=None, surgeon=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with physiotherapy sessions, duration, fees, discount, VAT and total. |
| **Generate Orthopedic Appointment** | `clinic=None, patient=None, surgeon=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Orthopedic Prescription** | `clinic=None, patient=None, surgeon=None, medication_name=None, prescription_date=None, duration_days=None, status=None, overrides=None` | Generates a prescription with medication, dosage, frequency, duration, refills and status. |
| **Generate Orthopedic Clinic Invoice** | `clinic=None, consultation=None, imaging_study=None, procedure=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled orthopedic invoice from consultations, imaging, procedures, plans and appointments. |

### 159. Plumbing Services — `PlumberDataGenerator`

Plumbing companies, plumbers, customers, job requests, quotes, jobs, inspections, maintenance plans, parts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/PlumberDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Plumbing Company    city=Riyadh
    ${job}=    Generate Plumbing Job    hours=3
    ${plan}=    Generate Plumbing Maintenance Plan    months=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Plumber Service Types** | — | Returns supported plumbing service types. |
| **Get Plumber Pipe Materials** | — | Returns supported plumbing pipe materials. |
| **Generate Plumbing Company** | `name=None, city=None, status=None, overrides=None` | Generates a plumbing company with technicians, services, licenses, emergency cover and pricing. |
| **Generate Plumber** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a plumber with specialty, licenses, certifications, experience and hourly rate. |
| **Generate Plumbing Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a plumbing customer with property type, address, contact and service preferences. |
| **Generate Plumbing Job Request** | `company=None, customer=None, service_type=None, request_date=None, status=None, overrides=None` | Generates a job request with service type, priority, description, estimated hours and status. |
| **Generate Plumbing Quote** | `company=None, customer=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a plumbing quote with materials, labor, callout, discount, VAT and total. |
| **Generate Plumbing Job** | `company=None, quote=None, plumber=None, start_date=None, hours=None, status=None, overrides=None` | Generates a plumbing job with plumber, schedule, material and labor costs, VAT and total. |
| **Generate Plumbing Inspection** | `company=None, customer=None, plumber=None, inspection_date=None, status=None, overrides=None` | Generates a plumbing inspection with pressure test, findings, score, grade, fee, VAT and total. |
| **Generate Plumbing Maintenance Plan** | `company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a maintenance plan with visits, fees, discount, VAT, total and remaining visits. |
| **Generate Plumbing Part** | `company=None, name=None, material=None, size=None, unit_price=None, stock_count=None, status=None, overrides=None` | Generates a plumbing part with material, size, unit price, stock, stock value and status. |
| **Generate Plumbing Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_plan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled plumbing invoice from quotes, jobs, inspections and maintenance plans. |

### 160. Photography Studios — `PhotographyStudioDataGenerator`

Photography studios, photographers, clients, packages, bookings, shoots, print orders, studio rentals, albums, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/PhotographyStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Photography Studio    city=Riyadh
    ${booking}=    Generate Photography Booking    duration_minutes=120
    ${shoot}=    Generate Photography Shoot Record    photos_taken=300
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Photography Studio Session Types** | — | Returns supported photography session types. |
| **Get Photography Studio Packages** | — | Returns supported photography package names. |
| **Generate Photography Studio** | `name=None, city=None, status=None, overrides=None` | Generates a photography studio with sets, gear, photographers, services, packages and pricing. |
| **Generate Studio Photographer** | `studio=None, name=None, specialty=None, status=None, overrides=None` | Generates a photographer with specialty, gear, experience, languages and session rate. |
| **Generate Photography Client** | `studio=None, name=None, client_type=None, status=None, overrides=None` | Generates a photography client with type, contact, preferences, history and status. |
| **Generate Photography Package** | `studio=None, name=None, session_type=None, duration_minutes=None, edited_photos=None, price=None, overrides=None` | Generates a photography package with session type, duration, photos, price, cost and margin. |
| **Generate Photography Booking** | `studio=None, package=None, photographer=None, client=None, session_date=None, duration_minutes=None, discount_percent=None, status=None, overrides=None` | Generates a booking with schedule, package price, discount, VAT, total, deposit and balance. |
| **Generate Photography Shoot Record** | `studio=None, booking=None, photographer=None, shoot_date=None, photos_taken=None, edited_count=None, extra_edited_photos=None, status=None, overrides=None` | Generates a shoot record with photos taken/edited, extra editing cost, VAT and total. |
| **Generate Photography Print Order** | `studio=None, booking=None, client=None, print_size=None, quantity=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a print order with size, quantity, unit price, subtotal, discount, delivery, VAT and total. |
| **Generate Photography Studio Rental** | `studio=None, client=None, rental_date=None, duration_hours=None, status=None, overrides=None` | Generates a studio rental with schedule, duration, lighting, hourly rate, VAT and total. |
| **Generate Photography Album** | `studio=None, booking=None, client=None, pages=None, cover_type=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a photo album with pages, cover, price per page, subtotal, discount, VAT and total. |
| **Generate Photography Membership** | `studio=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a studio membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Photography Studio Invoice** | `studio=None, booking=None, shoot=None, print_order=None, studio_rental=None, album=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled photography invoice from bookings, shoots, prints, rentals, albums and memberships. |

### 161. Seafood Markets — `SeafoodMarketDataGenerator`

Seafood markets, fishmongers, customers, products, orders, deliveries, suppliers, freshness inspections, box subscriptions and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/SeafoodMarketDataGenerator.py`

**Example:**

```robot
    ${market}=    Generate Seafood Market    city=Riyadh
    ${product}=    Generate Seafood Product    fish_type=Salmon    weight_kg=2
    ${order}=    Generate Seafood Order    quantity_kg=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Seafood Market Fish Types** | — | Returns supported seafood market fish and shellfish types. |
| **Get Seafood Market Cut Types** | — | Returns supported seafood market cut and preparation types. |
| **Generate Seafood Market** | `name=None, city=None, status=None, overrides=None` | Generates a seafood market with counters, cold rooms, fishmongers, services, prices and status. |
| **Generate Fishmonger** | `market=None, name=None, specialty=None, status=None, overrides=None` | Generates a fishmonger with specialty, certifications, experience, languages and status. |
| **Generate Seafood Customer** | `market=None, name=None, customer_type=None, status=None, overrides=None` | Generates a customer with type, contact, address, preferences and order history. |
| **Generate Seafood Product** | `market=None, name=None, fish_type=None, cut_type=None, weight_kg=None, price_per_kg=None, overrides=None` | Generates a seafood product with type, cut, weight, price, total price, cost, margin and storage. |
| **Generate Seafood Order** | `market=None, product=None, customer=None, quantity_kg=None, order_date=None, status=None, overrides=None` | Generates a seafood order with weight, subtotal, discount, delivery, VAT and total. |
| **Generate Seafood Delivery** | `market=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a seafood delivery with driver, distance, cold-chain check, fee, tip and status. |
| **Generate Seafood Supplier** | `market=None, name=None, category=None, status=None, overrides=None` | Generates a supplier with category, products, lead time, cold chain, terms and status. |
| **Generate Seafood Freshness Inspection** | `market=None, product=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a freshness inspection with temperature, sensory checks, score, grade, passed and action. |
| **Generate Seafood Box Subscription** | `market=None, customer=None, plan=None, weeks=None, start_date=None, status=None, overrides=None` | Generates a seafood box subscription with plan, weekly boxes, discount, VAT, total and remaining boxes. |
| **Generate Seafood Market Invoice** | `market=None, order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled seafood invoice from orders, subscriptions and deliveries. |

### 162. Cloud Cost Management — `CloudCostDataGenerator`

FinOps clients, analysts, cloud accounts, service prices, usage records, anomalies, budgets, optimization recommendations, allocation reports and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/CloudCostDataGenerator.py`

**Example:**

```robot
    ${client}=    Generate Cloud Cost Client    monthly_spend=50000
    ${usage}=    Generate Cloud Usage Record    quantity=720
    ${budget}=    Generate Cloud Budget    amount=10000    spent=9000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cloud Cost Providers** | — | Returns supported cloud providers. |
| **Get Cloud Cost Service Categories** | — | Returns supported cloud service categories. |
| **Generate Cloud Cost Client** | `name=None, industry=None, monthly_spend=None, status=None, overrides=None` | Generates a FinOps client with industry, accounts, spend, providers, budget and status. |
| **Generate FinOps Analyst** | `name=None, role=None, seniority=None, status=None, overrides=None` | Generates a FinOps analyst with role, seniority, skills, certifications, rate and status. |
| **Generate Cloud Cost Account** | `client=None, provider=None, account_name=None, environment=None, region=None, monthly_spend=None, status=None, overrides=None` | Generates a cloud billing account with provider, environment, region, spend, budget and status. |
| **Generate Cloud Cost Service** | `provider=None, category=None, service_name=None, region=None, unit=None, unit_price=None, status=None, overrides=None` | Generates a cloud service price item with provider, category, unit, unit price, free tier and status. |
| **Generate Cloud Usage Record** | `client=None, account=None, service=None, usage_date=None, quantity=None, discount_percent=None, status=None, overrides=None` | Generates a usage record with quantity, unit price, usage cost, discount, VAT and total. |
| **Generate Cloud Cost Anomaly** | `client=None, account=None, service_name=None, detected_date=None, expected_cost=None, actual_cost=None, status=None, overrides=None` | Generates a cost anomaly with expected and actual cost, variance, severity, cause and status. |
| **Generate Cloud Budget** | `client=None, account=None, name=None, period_month=None, amount=None, spent=None, threshold_percent=None, status=None, overrides=None` | Generates a cloud budget with amount, spent, utilization, threshold, status and alert details. |
| **Generate Cloud Cost Optimization Recommendation** | `client=None, account=None, title=None, optimization_type=None, estimated_monthly_savings=None, effort=None, priority=None, status=None, overrides=None` | Generates an optimization recommendation with type, savings, effort, priority and status. |
| **Generate Cloud Cost Allocation Report** | `client=None, period_month=None, total_cost=None, status=None, overrides=None` | Generates a cost allocation report with category breakdown, totals, tagging and status. |
| **Generate Cloud Cost Invoice** | `client=None, usage_record=None, allocation_report=None, support_fee=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cloud-cost invoice from usage records, allocation reports and support fees. |

### 163. Swimming Clubs — `SwimmingClubDataGenerator`

Swimming clubs, swimmers, coaches, pools, lane bookings, swim meets, entries, training sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SwimmingClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Swimming Club    city=Riyadh
    ${swimmer}=    Generate Swimmer    stroke=Freestyle
    ${booking}=    Generate Lane Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Swimming Club Stroke Types** | — | Returns supported swimming stroke and discipline types. |
| **Get Swimming Club Pool Types** | — | Returns supported swimming pool types. |
| **Generate Swimming Club** | `name=None, city=None, status=None, overrides=None` | Generates a swimming club with pools, swimmers, coaches, facilities, tiers and pricing. |
| **Generate Swimmer** | `club=None, name=None, level=None, stroke=None, status=None, overrides=None` | Generates a swimmer with level, favorite stroke, personal bests, squad and contact details. |
| **Generate Swimming Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a swimming coach with specialty, certifications, experience, languages and rate. |
| **Generate Swimming Facility Pool** | `club=None, name=None, pool_type=None, length_m=None, lanes=None, status=None, overrides=None` | Generates a swimming pool with type, dimensions, lanes, temperature, condition and hourly rate. |
| **Generate Lane Booking** | `club=None, pool=None, swimmer=None, booking_date=None, duration_minutes=None, lanes=None, status=None, overrides=None` | Generates a lane booking with duration, lane count, hourly rate, subtotal, discount, VAT and total. |
| **Generate Swim Meet** | `club=None, pool=None, name=None, start_date=None, days=None, participants=None, status=None, overrides=None` | Generates a swim meet with dates, events, participants, entry fees, pool fees and status. |
| **Generate Swim Meet Entry** | `club=None, meet=None, swimmer=None, event_name=None, entry_date=None, status=None, overrides=None` | Generates a meet entry with event, seed time, heat, lane, fee, payment state and status. |
| **Generate Swimming Training Session** | `club=None, coach=None, pool=None, swimmer=None, session_date=None, duration_minutes=None, distance_m=None, status=None, overrides=None` | Generates a training session with coach, pool, duration, distance, costs, VAT and total. |
| **Generate Swimming Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a swimming membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Swimming Club Invoice** | `club=None, booking=None, meet_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled swimming invoice from lane bookings, meet entries, training and memberships. |

### 164. Fertility Clinics — `FertilityClinicDataGenerator`

Fertility clinics, specialists, patients, consultations, diagnostic tests, treatment cycles, medications, ultrasounds, embryo transfers and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/FertilityClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Fertility Clinic    city=Riyadh
    ${cycle}=    Generate Fertility Treatment Cycle    treatment=IVF
    ${test}=    Generate Fertility Diagnostic Test    test_name=Semen Analysis
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fertility Conditions** | — | Returns supported fertility conditions. |
| **Get Fertility Treatments** | — | Returns supported fertility treatments and services. |
| **Generate Fertility Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a fertility clinic with labs, specialists, services, certifications, insurers and fees. |
| **Generate Fertility Specialist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a fertility specialist with specialty, certifications, languages, experience and fee. |
| **Generate Fertility Patient** | `clinic=None, name=None, condition=None, age=None, status=None, overrides=None` | Generates a patient profile with condition, age, partner, history, risk profile and contact details. |
| **Generate Fertility Consultation** | `clinic=None, patient=None, specialist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, recommendations, fee, VAT, total and follow-up. |
| **Generate Fertility Diagnostic Test** | `clinic=None, patient=None, specialist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a fertility diagnostic test with results, result status, cost, VAT and total. |
| **Generate Fertility Treatment Cycle** | `clinic=None, patient=None, specialist=None, treatment=None, start_date=None, eggs_retrieved=None, embryos_created=None, transfer_date=None, status=None, overrides=None` | Generates a treatment cycle with dates, resolved embryo count, cost, discount, VAT and total. |
| **Generate Fertility Medication** | `clinic=None, patient=None, specialist=None, medication_name=None, start_date=None, days=None, quantity=None, status=None, overrides=None` | Generates a fertility medication order with dosage, days, quantity, cost, VAT and total. |
| **Generate Fertility Ultrasound** | `clinic=None, patient=None, specialist=None, scan_date=None, follicles_count=None, lining_mm=None, status=None, overrides=None` | Generates a fertility ultrasound with follicle counts, lining thickness, cost, VAT and total. |
| **Generate Fertility Embryo Transfer** | `clinic=None, patient=None, specialist=None, transfer_date=None, embryos_transferred=None, grade=None, status=None, overrides=None` | Generates an embryo transfer with embryo count, grade, procedure cost, VAT and total. |
| **Generate Fertility Clinic Invoice** | `clinic=None, consultation=None, diagnostic_test=None, treatment_cycle=None, medication=None, ultrasound=None, embryo_transfer=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled fertility invoice from consultations, tests, cycles, medications, ultrasounds and transfers. |

### 165. Electrical Services — `ElectricianDataGenerator`

Electrical companies, electricians, customers, job requests, quotes, jobs, safety inspections, maintenance plans, parts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/ElectricianDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Electrical Company    city=Riyadh
    ${job}=    Generate Electrical Job    hours=3
    ${inspection}=    Generate Electrical Safety Inspection
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Electrician Service Types** | — | Returns supported electrical service types. |
| **Get Electrician Materials** | — | Returns supported electrical materials. |
| **Generate Electrical Company** | `name=None, city=None, status=None, overrides=None` | Generates an electrical company with electricians, licenses, services, emergency cover and pricing. |
| **Generate Electrician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates an electrician with specialty, license, certifications, experience and hourly rate. |
| **Generate Electrical Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates an electrical customer with property type, address, supply details and preferences. |
| **Generate Electrical Job Request** | `company=None, customer=None, service_type=None, request_date=None, status=None, overrides=None` | Generates a job request with service type, priority, location, estimated hours and status. |
| **Generate Electrical Quote** | `company=None, customer=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates an electrical quote with materials, labor, callout, discount, VAT and total. |
| **Generate Electrical Job** | `company=None, quote=None, electrician=None, start_date=None, hours=None, status=None, overrides=None` | Generates an electrical job with electrician, schedule, material and labor costs, VAT and total. |
| **Generate Electrical Safety Inspection** | `company=None, customer=None, electrician=None, inspection_date=None, status=None, overrides=None` | Generates an electrical safety inspection with test readings, score, grade, fee, VAT and total. |
| **Generate Electrical Maintenance Plan** | `company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a maintenance plan with visits, fees, discount, VAT, total and remaining visits. |
| **Generate Electrical Part** | `company=None, name=None, material=None, rating=None, unit_price=None, stock_count=None, status=None, overrides=None` | Generates an electrical part with material, rating, unit price, stock, stock value and status. |
| **Generate Electrical Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_plan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled electrical invoice from quotes, jobs, inspections and maintenance plans. |

### 166. Art Galleries — `ArtGalleryDataGenerator`

Art galleries, curators, artists, artworks, exhibitions, artwork sales, valuations, memberships, exhibition ticket orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ArtGalleryDataGenerator.py`

**Example:**

```robot
    ${gallery}=    Generate Art Gallery    city=Riyadh
    ${artwork}=    Generate Gallery Artwork    art_style=Abstract
    ${sale}=    Generate Gallery Artwork Sale    price=12000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Art Gallery Art Styles** | — | Returns supported art styles. |
| **Get Art Gallery Artwork Types** | — | Returns supported artwork types. |
| **Generate Art Gallery** | `name=None, city=None, status=None, overrides=None` | Generates an art gallery with rooms, artists, collections, services, tiers and pricing. |
| **Generate Gallery Curator** | `gallery=None, name=None, specialty=None, status=None, overrides=None` | Generates a gallery curator with specialty, certifications, experience, languages and status. |
| **Generate Gallery Artist** | `gallery=None, name=None, art_style=None, status=None, overrides=None` | Generates an artist with style, medium, representation, signature works, experience and status. |
| **Generate Gallery Artwork** | `gallery=None, artist=None, title=None, art_style=None, artwork_type=None, price=None, status=None, overrides=None` | Generates an artwork with style, type, dimensions, edition, price, commission and artist share. |
| **Generate Gallery Exhibition** | `gallery=None, curator=None, title=None, start_date=None, days=None, artworks_count=None, status=None, overrides=None` | Generates an exhibition with dates, artwork count, ticket price, visitor forecast and expected revenue. |
| **Generate Gallery Artwork Sale** | `gallery=None, artwork=None, buyer_name=None, sale_date=None, discount_percent=None, status=None, overrides=None` | Generates an artwork sale with discount, VAT, total, gallery revenue and artist share. |
| **Generate Gallery Artwork Valuation** | `gallery=None, artwork=None, appraiser=None, valuation_date=None, market_value=None, status=None, overrides=None` | Generates an artwork valuation with market value, replacement value, fee, VAT and total. |
| **Generate Gallery Membership** | `gallery=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a gallery membership with tier, fees, benefits, discount, VAT, total and validity. |
| **Generate Gallery Exhibition Ticket Order** | `gallery=None, exhibition=None, visitor_name=None, tickets=None, visit_date=None, status=None, overrides=None` | Generates an exhibition ticket order with ticket count, discount, VAT and total. |
| **Generate Art Gallery Invoice** | `gallery=None, artwork_sale=None, exhibition_ticket_order=None, valuation=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled gallery invoice from artwork sales, ticket orders, valuations and memberships. |

### 167. Spice Markets — `SpiceMarketDataGenerator`

Spice markets, merchants, customers, spice products, orders, deliveries, suppliers, quality tests, gift boxes and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/SpiceMarketDataGenerator.py`

**Example:**

```robot
    ${market}=    Generate Spice Market    city=Riyadh
    ${product}=    Generate Spice Product    spice_type=Saffron    weight_grams=50
    ${order}=    Generate Spice Order    quantity_grams=500
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Spice Market Spice Types** | — | Returns supported spice types. |
| **Get Spice Market Forms** | — | Returns supported spice product forms. |
| **Generate Spice Market** | `name=None, city=None, status=None, overrides=None` | Generates a spice market with counters, storage, merchants, services, pricing and status. |
| **Generate Spice Merchant** | `market=None, name=None, specialty=None, status=None, overrides=None` | Generates a spice merchant with specialty, certifications, experience, languages and status. |
| **Generate Spice Customer** | `market=None, name=None, customer_type=None, status=None, overrides=None` | Generates a customer with type, contact, preferences, order history and status. |
| **Generate Spice Product** | `market=None, name=None, spice_type=None, form=None, weight_grams=None, price_per_100g=None, overrides=None` | Generates a spice product with type, form, weight, price, total price, cost, margin and shelf life. |
| **Generate Spice Order** | `market=None, product=None, customer=None, quantity_grams=None, order_date=None, status=None, overrides=None` | Generates a spice order with quantity, subtotal, discount, delivery, VAT and total. |
| **Generate Spice Delivery** | `market=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a spice delivery with driver, distance, timing, fee, tip and status. |
| **Generate Spice Supplier** | `market=None, name=None, category=None, status=None, overrides=None` | Generates a spice supplier with category, products, lead time, quality rating and status. |
| **Generate Spice Quality Test** | `market=None, product=None, inspector=None, test_date=None, status=None, overrides=None` | Generates a spice quality test with moisture, purity, foreign matter, score, grade, passed and status. |
| **Generate Spice Gift Box** | `market=None, customer=None, name=None, spices_count=None, price=None, order_date=None, status=None, overrides=None` | Generates a spice gift box with contents, weight, packaging, price, cost, margin, VAT and total. |
| **Generate Spice Market Invoice** | `market=None, order=None, delivery=None, gift_box=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled spice-market invoice from orders, deliveries and gift boxes. |

### 168. API Platforms — `ApiPlatformDataGenerator`

API platform companies, developers, clients, API products, endpoints, API keys, usage records, incidents, subscription contracts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/ApiPlatformDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Api Platform Company    city=Riyadh
    ${api}=    Generate Api Product    pricing_per_1000_requests=2.5
    ${usage}=    Generate Api Usage Record    requests=50000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Api Platform Auth Types** | — | Returns supported API authentication types. |
| **Get Api Platform Plan Types** | — | Returns supported API subscription plan names. |
| **Generate Api Platform Company** | `name=None, city=None, status=None, overrides=None` | Generates an API platform company with products, developers, clients, regions, pricing and status. |
| **Generate Api Developer** | `company=None, name=None, role=None, seniority=None, status=None, overrides=None` | Generates an API developer with role, seniority, skills, certifications, rate and status. |
| **Generate Api Client** | `company=None, name=None, industry=None, employees=None, status=None, overrides=None` | Generates an API client with industry, size, contact, use cases, plan and status. |
| **Generate Api Product** | `company=None, name=None, category=None, version=None, pricing_per_1000_requests=None, status=None, overrides=None` | Generates an API product with category, version, base URL, auth, rate limit, SLA, pricing and status. |
| **Generate Api Endpoint** | `api=None, method=None, path=None, auth_type=None, status=None, overrides=None` | Generates an API endpoint with method, path, auth, rate limit, latency, version and status. |
| **Generate Api Key** | `api=None, client=None, environment=None, scopes=None, expiry_days=None, status=None, overrides=None` | Generates an API key with environment, scopes, rate limit, creation/expiry dates and status. |
| **Generate Api Usage Record** | `api=None, api_key=None, client=None, usage_date=None, requests=None, failed_requests=None, status=None, overrides=None` | Generates a usage record with successful/failed requests, success rate, cost, VAT and total. |
| **Generate Api Incident** | `api=None, endpoint=None, client=None, incident_date=None, severity=None, downtime_minutes=None, status=None, overrides=None` | Generates an API incident with severity, downtime, root cause, SLA credit, VAT and total. |
| **Generate Api Subscription Contract** | `company=None, client=None, plan=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None` | Generates an API subscription contract with plan, term, quota, overage, discount, VAT and total. |
| **Generate Api Platform Invoice** | `company=None, subscription=None, usage_record=None, client=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled API platform invoice from subscription contracts and usage records. |

### 169. Billiards Clubs — `BilliardsClubDataGenerator`

Billiards and pool clubs, players, coaches, tables, bookings, matches, tournaments, entries, practice sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/BilliardsClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Billiards Club    city=Riyadh
    ${match}=    Generate Billiards Match    rack_home=5    rack_away=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Billiards Club Game Types** | — | Returns supported billiards and pool game types. |
| **Get Billiards Club Table Types** | — | Returns supported billiards and pool table types. |
| **Generate Billiards Club** | `name=None, city=None, status=None, overrides=None` | Generates a billiards club with tables, players, coaches, facilities, tiers and pricing. |
| **Generate Billiards Player** | `club=None, name=None, level=None, status=None, overrides=None` | Generates a billiards player with level, cue details, match stats and contact details. |
| **Generate Billiards Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a billiards coach with specialty, certifications, experience and hourly rate. |
| **Generate Billiards Table** | `club=None, name=None, table_type=None, cloth_color=None, status=None, overrides=None` | Generates a billiards table with type, cloth, brand, condition and hourly rate. |
| **Generate Billiards Table Booking** | `club=None, table=None, player=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a table booking with duration, hourly rate, subtotal, discount, VAT and total. |
| **Generate Billiards Match** | `club=None, table=None, home_player=None, away_player=None, game_type=None, match_date=None, rack_home=None, rack_away=None, status=None, overrides=None` | Generates a billiards match with players, rack score, winner, duration and status. |
| **Generate Billiards Tournament** | `club=None, name=None, game_type=None, start_date=None, days=None, players=None, status=None, overrides=None` | Generates a billiards tournament with dates, players, fees, prize pool and status. |
| **Generate Billiards Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Billiards Practice Session** | `club=None, coach=None, table=None, player=None, session_date=None, duration_minutes=None, shots_practiced=None, status=None, overrides=None` | Generates a practice session with coach, table, duration, costs, VAT and total. |
| **Generate Billiards Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a billiards membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Billiards Club Invoice** | `club=None, booking=None, tournament_entry=None, practice_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled billiards invoice from bookings, entries, practice sessions and memberships. |

### 170. Oncology Clinics — `OncologyClinicDataGenerator`

Oncology clinics, oncologists, patients, consultations, diagnostic tests, treatment plans, chemotherapy sessions, laboratory results, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/OncologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Oncology Clinic    city=Riyadh
    ${patient}=    Generate Oncology Patient    cancer_type=Breast
    ${session}=    Generate Chemotherapy Session
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Oncology Cancer Types** | — | Returns supported cancer types. |
| **Get Oncology Treatments** | — | Returns supported oncology treatments. |
| **Generate Oncology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an oncology clinic with specialists, infusion chairs, labs, services and fees. |
| **Generate Oncologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an oncologist with specialty, certifications, languages, experience and fee. |
| **Generate Oncology Patient** | `clinic=None, name=None, cancer_type=None, stage=None, status=None, overrides=None` | Generates a patient profile with cancer type, stage, performance status, history and contact details. |
| **Generate Oncology Consultation** | `clinic=None, patient=None, oncologist=None, cancer_type=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Oncology Diagnostic Test** | `clinic=None, patient=None, oncologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a diagnostic test with result value, flag, cost, VAT and total. |
| **Generate Oncology Treatment Plan** | `clinic=None, patient=None, oncologist=None, consultation=None, plan_name=None, start_date=None, cycles=None, status=None, overrides=None` | Generates a treatment plan with cycles, goals, cost, discount, VAT, total and remaining cycles. |
| **Generate Chemotherapy Session** | `clinic=None, patient=None, oncologist=None, plan=None, session_date=None, duration_hours=None, cycle_number=None, status=None, overrides=None` | Generates a chemotherapy session with drugs, cycle, chair, cost, VAT and total. |
| **Generate Oncology Laboratory Result** | `clinic=None, patient=None, oncologist=None, test_name=None, result_date=None, status=None, overrides=None` | Generates a lab result with value, flag, criticality, cost, VAT and total. |
| **Generate Oncology Appointment** | `clinic=None, patient=None, oncologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Oncology Clinic Invoice** | `clinic=None, consultation=None, diagnostic_test=None, treatment_plan=None, chemo_session=None, laboratory_result=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled oncology invoice from consultations, tests, plans, sessions, labs and appointments. |

### 171. HVAC Services — `HVACServiceDataGenerator`

HVAC companies, technicians, customers, units, quotes, installation jobs, maintenance visits, repair orders, warranties and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/HVACServiceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate HVAC Company    city=Riyadh
    ${unit}=    Generate HVAC Unit    unit_type=Split
    ${quote}=    Generate HVAC Quote    discount_percent=5
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get HVAC Unit Types** | — | Returns supported HVAC unit types. |
| **Get HVAC Service Types** | — | Returns supported HVAC service types. |
| **Generate HVAC Company** | `name=None, city=None, status=None, overrides=None` | Generates an HVAC company with technicians, services, licenses, emergency cover and pricing. |
| **Generate HVAC Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates an HVAC technician with specialty, certifications, experience and hourly rate. |
| **Generate HVAC Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates an HVAC customer with property type, address, units count and preferences. |
| **Generate HVAC Unit** | `company=None, customer=None, unit_type=None, brand=None, capacity_btu=None, status=None, overrides=None` | Generates an HVAC unit with type, brand, capacity, refrigerant, age, condition and warranty. |
| **Generate HVAC Quote** | `company=None, customer=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates an HVAC quote with equipment, materials, labor, callout, discount, VAT and total. |
| **Generate HVAC Installation Job** | `company=None, quote=None, technician=None, start_date=None, hours=None, status=None, overrides=None` | Generates an HVAC installation or service job with labor, material, equipment costs, VAT and total. |
| **Generate HVAC Maintenance Visit** | `company=None, customer=None, technician=None, unit=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a maintenance visit with tasks, labor, parts, VAT and total. |
| **Generate HVAC Repair Order** | `company=None, customer=None, unit=None, technician=None, repair_date=None, issue=None, hours=None, status=None, overrides=None` | Generates a repair order with issue, parts, labor, VAT and total. |
| **Generate HVAC Warranty** | `company=None, unit=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a warranty with coverage, exclusions, dates, claim state and status. |
| **Generate HVAC Invoice** | `company=None, quote=None, job=None, maintenance_visit=None, repair_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled HVAC invoice from quotes, jobs, maintenance visits and repair orders. |

### 172. Dance Studios — `DanceStudioDataGenerator`

Dance studios, instructors, dancers, classes, enrollments, memberships, performances, ticket orders, studio rentals and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/DanceStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Dance Studio    city=Riyadh
    ${dance_class}=    Generate Dance Studio Class    style=Salsa
    ${performance}=    Generate Dance Performance
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Dance Studio Dance Styles** | — | Returns supported dance styles. |
| **Get Dance Studio Class Levels** | — | Returns supported dance class levels. |
| **Generate Dance Studio** | `name=None, city=None, status=None, overrides=None` | Generates a dance studio with rooms, instructors, dancers, styles, memberships and pricing. |
| **Generate Studio Dance Instructor** | `studio=None, name=None, specialty=None, status=None, overrides=None` | Generates a dance instructor with specialty, certifications, experience, languages and rate. |
| **Generate Dancer** | `studio=None, name=None, style=None, level=None, status=None, overrides=None` | Generates a dancer with style, level, membership, experience and contact details. |
| **Generate Dance Studio Class** | `studio=None, instructor=None, name=None, style=None, level=None, start_date=None, duration_minutes=None, capacity=None, enrolled=None, status=None, overrides=None` | Generates a dance class with schedule, capacity, enrolled count, fees, VAT and total. |
| **Generate Dance Class Enrollment** | `studio=None, dance_class=None, dancer=None, enrollment_date=None, status=None, overrides=None` | Generates a class enrollment with fee, payment state, attendance and status. |
| **Generate Dance Membership** | `studio=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a dance membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Dance Performance** | `studio=None, name=None, performance_date=None, venue=None, tickets_sold=None, ticket_price=None, status=None, overrides=None` | Generates a performance with venue, ticket sales, ticket revenue, production cost, profit and status. |
| **Generate Dance Ticket Order** | `studio=None, performance=None, customer_name=None, tickets=None, visit_date=None, status=None, overrides=None` | Generates a ticket order with ticket count, discount, VAT and total. |
| **Generate Dance Studio Rental** | `studio=None, customer_name=None, rental_date=None, hours=None, status=None, overrides=None` | Generates a studio rental with schedule, duration, hourly rate, discount, VAT and total. |
| **Generate Dance Studio Invoice** | `studio=None, enrollment=None, membership=None, ticket_order=None, studio_rental=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled dance studio invoice from enrollments, memberships, tickets and rentals. |

### 173. Dates Shops — `DatesShopDataGenerator`

Date shops, suppliers, customers, date products, orders, deliveries, gift boxes, subscriptions, quality inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/DatesShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Dates Shop    city=Riyadh
    ${product}=    Generate Date Product    variety=Ajwa    weight_grams=1000
    ${order}=    Generate Dates Order    quantity_kg=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Dates Shop Date Varieties** | — | Returns supported date varieties. |
| **Get Dates Shop Pack Types** | — | Returns supported date pack types. |
| **Generate Dates Shop** | `name=None, city=None, status=None, overrides=None` | Generates a date shop with varieties, packs, cold storage, services and status. |
| **Generate Dates Supplier** | `shop=None, name=None, category=None, status=None, overrides=None` | Generates a date supplier with category, varieties, lead time, quality rating and status. |
| **Generate Dates Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a customer with type, contact, preferences, order history and status. |
| **Generate Date Product** | `shop=None, name=None, variety=None, pack_type=None, weight_grams=None, price_per_kg=None, overrides=None` | Generates a date product with variety, pack, weight, price, total price, cost, margin and shelf life. |
| **Generate Dates Order** | `shop=None, product=None, customer=None, quantity_kg=None, order_date=None, status=None, overrides=None` | Generates a dates order with weight, subtotal, discount, delivery, VAT and total. |
| **Generate Dates Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a dates delivery with driver, distance, cold-chain check, fee, tip and status. |
| **Generate Dates Gift Box** | `shop=None, customer=None, name=None, varieties_count=None, price=None, order_date=None, status=None, overrides=None` | Generates a dates gift box with varieties, weight, price, cost, margin, VAT and total. |
| **Generate Dates Subscription** | `shop=None, customer=None, plan=None, weeks=None, start_date=None, status=None, overrides=None` | Generates a dates subscription with plan, weekly boxes, discount, VAT, total and remaining boxes. |
| **Generate Dates Quality Inspection** | `shop=None, product=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a dates quality inspection with moisture, sugar, defects, score, grade, passed and status. |
| **Generate Dates Shop Invoice** | `shop=None, order=None, delivery=None, gift_box=None, subscription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled dates shop invoice from orders, deliveries, gift boxes and subscriptions. |

### 174. SaaS Products — `SaaSProductDataGenerator`

SaaS companies, products, customers, subscriptions, usage metrics, payments, invoices, feature requests, churn risks and support tickets.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/SaaSProductDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate SaaS Company    city=Riyadh
    ${subscription}=    Generate SaaS Subscription    seats=25    months=12
    ${metric}=    Generate SaaS Usage Metric    active_users=30
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get SaaS Product Categories** | — | Returns supported SaaS product categories. |
| **Get SaaS Plans** | — | Returns supported SaaS plan names. |
| **Generate SaaS Company** | `name=None, city=None, status=None, overrides=None` | Generates a SaaS company with products, customers, employees, plans, cloud regions and status. |
| **Generate SaaS Product** | `company=None, name=None, category=None, pricing_model=None, base_monthly_price=None, status=None, overrides=None` | Generates a SaaS product with category, pricing model, prices, trial, features, integrations and status. |
| **Generate SaaS Customer** | `company=None, name=None, industry=None, employees=None, status=None, overrides=None` | Generates a SaaS customer with industry, size, contact, plan, seats, spend and status. |
| **Generate SaaS Subscription** | `company=None, product=None, customer=None, plan=None, seats=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None` | Generates a subscription with plan, seats, term, derived monthly fee, discount, VAT and total. |
| **Generate SaaS Usage Metric** | `company=None, product=None, customer=None, subscription=None, metric_date=None, active_users=None, storage_gb=None, api_calls=None, status=None, overrides=None` | Generates a usage metric with active users, seat overage, overage cost, VAT and total. |
| **Generate SaaS Payment** | `company=None, customer=None, subscription=None, amount=None, payment_date=None, status=None, overrides=None` | Generates a payment with method, processing fee, net amount and status. |
| **Generate SaaS Invoice** | `company=None, customer=None, subscription=None, usage_metric=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled SaaS invoice from subscriptions and usage metrics. |
| **Generate SaaS Feature Request** | `company=None, product=None, customer=None, title=None, category=None, votes=None, priority=None, status=None, overrides=None` | Generates a feature request with votes, priority, effort, target quarter and status. |
| **Generate SaaS Churn Risk** | `company=None, customer=None, subscription=None, usage_metric=None, status=None, overrides=None` | Generates a churn-risk assessment with health score, risk level, factors and recommended action. |
| **Generate SaaS Support Ticket** | `company=None, product=None, customer=None, ticket_date=None, priority=None, category=None, first_response_minutes=None, resolution_hours=None, status=None, overrides=None` | Generates a support ticket with priority, response/recovery timings, SLA outcome and status. |

### 175. Rugby Clubs — `RugbyClubDataGenerator`

Rugby clubs, players, coaches, teams, matches, tournaments, entries, training sessions, memberships, pitch bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/RugbyClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Rugby Club    city=Riyadh
    ${match}=    Generate Rugby Match    points_home=24    points_away=17
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Rugby Club Positions** | — | Returns supported rugby positions. |
| **Get Rugby Club Match Formats** | — | Returns supported rugby match formats. |
| **Generate Rugby Club** | `name=None, city=None, status=None, overrides=None` | Generates a rugby club with teams, players, coaches, pitches, facilities and pricing. |
| **Generate Rugby Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a rugby player with position, level, physical stats, matches and contact details. |
| **Generate Rugby Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a rugby coach with specialty, certifications, experience, languages and rate. |
| **Generate Rugby Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a rugby team with division, squad size, coach, format, pitch and status. |
| **Generate Rugby Match** | `club=None, home_team=None, away_team=None, match_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a rugby match with teams, points, winner, bonus points, referee and status. |
| **Generate Rugby Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a rugby tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Rugby Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Rugby Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Rugby Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a rugby membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Rugby Pitch Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a pitch booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Rugby Club Invoice** | `club=None, pitch_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled rugby invoice from pitch bookings, entries, training and memberships. |

### 176. Nephrology Clinics — `NephrologyClinicDataGenerator`

Nephrology clinics, nephrologists, kidney patients, consultations, dialysis sessions, lab results, treatment plans, appointments, diet plans and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/NephrologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Nephrology Clinic    city=Riyadh
    ${patient}=    Generate Kidney Patient    egfr=35
    ${dialysis}=    Generate Dialysis Session
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Nephrology Conditions** | — | Returns supported kidney conditions. |
| **Get Nephrology Dialysis Types** | — | Returns supported dialysis types. |
| **Generate Nephrology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a nephrology clinic with dialysis chairs, nephrologists, labs, services and fees. |
| **Generate Nephrologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a nephrologist with specialty, certifications, languages, experience and fee. |
| **Generate Kidney Patient** | `clinic=None, name=None, condition=None, egfr=None, status=None, overrides=None` | Generates a kidney patient with condition, eGFR-derived CKD stage, creatinine, comorbidities and contacts. |
| **Generate Nephrology Consultation** | `clinic=None, patient=None, nephrologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Dialysis Session** | `clinic=None, patient=None, nephrologist=None, session_date=None, dialysis_type=None, duration_hours=None, status=None, overrides=None` | Generates a dialysis session with type, chair, duration, ultrafiltration, cost, VAT and total. |
| **Generate Kidney Lab Result** | `clinic=None, patient=None, nephrologist=None, test_name=None, result_date=None, status=None, overrides=None` | Generates a kidney lab result with value, flag, criticality, cost, VAT and total. |
| **Generate Nephrology Treatment Plan** | `clinic=None, patient=None, nephrologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a kidney treatment plan with visits, monitoring, cost, discount, VAT and total. |
| **Generate Nephrology Appointment** | `clinic=None, patient=None, nephrologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Kidney Diet Plan** | `clinic=None, patient=None, dietitian=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a kidney diet plan with nutrient targets, restrictions, cost, VAT and total. |
| **Generate Nephrology Clinic Invoice** | `clinic=None, consultation=None, dialysis_session=None, lab_result=None, treatment_plan=None, appointment=None, diet_plan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled nephrology invoice from consultations, dialysis, labs, plans, appointments and diet plans. |

### 177. Security Systems — `SecuritySystemsDataGenerator`

Security companies, technicians, customers, systems, quotes, installation jobs, monitoring plans, alarm events, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/SecuritySystemsDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Security Company    city=Riyadh
    ${quote}=    Generate Security Quote    discount_percent=5
    ${alarm}=    Generate Security Alarm Event
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Security System Types** | — | Returns supported security system types. |
| **Get Security Systems Service Types** | — | Returns supported security service types. |
| **Generate Security Company** | `name=None, city=None, status=None, overrides=None` | Generates a security company with technicians, services, licenses, monitoring center and pricing. |
| **Generate Security Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a security technician with specialty, certifications, experience, languages and rate. |
| **Generate Security Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a security customer with property type, address, current system and preferences. |
| **Generate Security System** | `company=None, customer=None, system_type=None, name=None, status=None, overrides=None` | Generates a security system with type, cameras, sensors, storage, connectivity and status. |
| **Generate Security Quote** | `company=None, customer=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a security quote with equipment, installation, materials, discount, VAT and total. |
| **Generate Security Installation Job** | `company=None, quote=None, technician=None, start_date=None, hours=None, status=None, overrides=None` | Generates a security installation or service job with costs, testing, VAT and total. |
| **Generate Security Monitoring Plan** | `company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a monitoring plan with term, monthly fee, discount, VAT, total and status. |
| **Generate Security Alarm Event** | `company=None, customer=None, system=None, event_date=None, event_type=None, severity=None, response_minutes=None, status=None, overrides=None` | Generates an alarm event with type, severity, response time, actions and status. |
| **Generate Security Maintenance Visit** | `company=None, customer=None, technician=None, system=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a maintenance visit with tasks, labor, parts, VAT and total. |
| **Generate Security Invoice** | `company=None, quote=None, job=None, monitoring_plan=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled security invoice from quotes, jobs, monitoring plans and maintenance visits. |

### 178. Scavenger Hunts — `ScavengerHuntDataGenerator`

Scavenger-hunt companies, game masters, venues, packages, customers, bookings, teams, clues, sessions and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ScavengerHuntDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Hunt Company    city=Riyadh
    ${booking}=    Generate Hunt Booking    players=10
    ${clue}=    Generate Hunt Clue    clue_type=Riddle
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Scavenger Hunt Themes** | — | Returns supported scavenger hunt themes. |
| **Get Scavenger Hunt Clue Types** | — | Returns supported scavenger hunt clue types. |
| **Generate Hunt Company** | `name=None, city=None, status=None, overrides=None` | Generates a scavenger-hunt company with game masters, venues, themes, packages and pricing. |
| **Generate Hunt Game Master** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a game master with specialty, certifications, languages, rating and rate. |
| **Generate Hunt Venue** | `company=None, name=None, venue_type=None, city=None, status=None, overrides=None` | Generates a hunt venue with type, address, capacity, accessibility and status. |
| **Generate Hunt Package** | `company=None, name=None, theme=None, duration_minutes=None, max_players=None, price_per_player=None, status=None, overrides=None` | Generates a hunt package with theme, duration, player limits, clue count, price and status. |
| **Generate Hunt Customer** | `company=None, name=None, customer_type=None, status=None, overrides=None` | Generates a hunt customer with type, contact, preferences, history and status. |
| **Generate Hunt Booking** | `company=None, package=None, venue=None, customer=None, booking_date=None, players=None, extra_clue_packs=None, discount_percent=None, status=None, overrides=None` | Generates a hunt booking with players, extras, discount, VAT, total, deposit and balance. |
| **Generate Hunt Team** | `company=None, booking=None, customer=None, name=None, captain_name=None, players=None, status=None, overrides=None` | Generates a hunt team with name, captain, players, score and status. |
| **Generate Hunt Clue** | `company=None, package=None, clue_type=None, clue_text=None, points=None, station_number=None, status=None, overrides=None` | Generates a hunt clue with type, text, points, station, location hint and status. |
| **Generate Hunt Session** | `company=None, booking=None, game_master=None, venue=None, session_date=None, duration_minutes=None, teams_count=None, status=None, overrides=None` | Generates a hunt session with game master, venue, teams, extra costs, VAT and total. |
| **Generate Hunt Invoice** | `company=None, booking=None, session=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled hunt invoice from bookings and session extras. |

### 179. Candy Shops — `CandyShopDataGenerator`

Candy shops, candy makers, customers, products, orders, deliveries, gift boxes, subscriptions, quality inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/CandyShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Candy Shop    city=Riyadh
    ${product}=    Generate Candy Product    candy_type=Gummy    weight_grams=500
    ${order}=    Generate Candy Order    quantity_grams=1000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Candy Shop Candy Types** | — | Returns supported candy types. |
| **Get Candy Shop Pack Types** | — | Returns supported candy pack types. |
| **Generate Candy Shop** | `name=None, city=None, status=None, overrides=None` | Generates a candy shop with counters, candy makers, products, services and pricing. |
| **Generate Candy Maker** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a candy maker with specialty, certifications, experience, languages and status. |
| **Generate Candy Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a candy customer with type, contact, preferences, history and status. |
| **Generate Candy Product** | `shop=None, name=None, candy_type=None, pack_type=None, weight_grams=None, price_per_kg=None, overrides=None` | Generates a candy product with type, pack, weight, price, total price, cost, margin and shelf life. |
| **Generate Candy Order** | `shop=None, product=None, customer=None, quantity_grams=None, order_date=None, status=None, overrides=None` | Generates a candy order with weight, subtotal, discount, delivery, VAT and total. |
| **Generate Candy Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a candy delivery with driver, distance, timing, fee, tip and status. |
| **Generate Candy Gift Box** | `shop=None, customer=None, name=None, candy_count=None, price=None, order_date=None, status=None, overrides=None` | Generates a candy gift box with candy count, packaging, price, cost, margin, VAT and total. |
| **Generate Candy Subscription** | `shop=None, customer=None, plan=None, weeks=None, start_date=None, status=None, overrides=None` | Generates a candy subscription with plan, weekly boxes, discount, VAT, total and remaining boxes. |
| **Generate Candy Quality Inspection** | `shop=None, product=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a candy quality inspection with moisture, defects, score, grade, passed and status. |
| **Generate Candy Shop Invoice** | `shop=None, order=None, delivery=None, gift_box=None, subscription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled candy shop invoice from orders, deliveries, gift boxes and subscriptions. |

### 180. Game Studios — `GameStudioDataGenerator`

Game studios, developers, titles, assets, milestones, playtest sessions, releases, publisher contracts, support tickets and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/GameStudioDataGenerator.py`

**Example:**

```robot
    ${studio}=    Generate Game Studio    city=Riyadh
    ${title}=    Generate Game Title    genre=RPG
    ${milestone}=    Generate Game Milestone    percentage=25
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Game Studio Genres** | — | Returns supported game genres. |
| **Get Game Studio Platforms** | — | Returns supported game platforms. |
| **Generate Game Studio** | `name=None, city=None, status=None, overrides=None` | Generates a game studio with team, projects, genres, platforms, engines, funding and status. |
| **Generate Game Developer** | `studio=None, name=None, role=None, seniority=None, status=None, overrides=None` | Generates a game developer with role, seniority, skills, tools, experience and salary. |
| **Generate Game Title** | `studio=None, title=None, genre=None, platforms=None, engine=None, budget=None, status=None, overrides=None` | Generates a game title with genre, platforms, engine, budget, development stage and status. |
| **Generate Game Asset** | `title=None, studio=None, name=None, asset_type=None, status=None, overrides=None` | Generates a game asset with type, format, size, version, quality and status. |
| **Generate Game Milestone** | `title=None, studio=None, name=None, percentage=None, due_date=None, status=None, overrides=None` | Generates a project milestone with revenue percentage, payment, deliverables, due date and status. |
| **Generate Playtest Session** | `title=None, studio=None, session_date=None, testers_count=None, priority=None, status=None, overrides=None` | Generates a playtest session with testers, focus areas, bugs, ratings and readiness. |
| **Generate Game Release** | `title=None, studio=None, version=None, release_date=None, platform=None, status=None, overrides=None` | Generates a game release with version, platform, launch readiness, revenue and status. |
| **Generate Publisher Contract** | `studio=None, title=None, publisher_name=None, advance_amount=None, revenue_share_percent=None, start_date=None, status=None, overrides=None` | Generates a publisher contract with advance, revenue share, recoupment, milestones, VAT and total. |
| **Generate Game Support Ticket** | `title=None, studio=None, ticket_date=None, priority=None, category=None, first_response_minutes=None, resolution_hours=None, status=None, overrides=None` | Generates a game support ticket with priority, timings, SLA outcome and status. |
| **Generate Game Studio Invoice** | `studio=None, title=None, milestone=None, publisher_contract=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled game studio invoice from milestones and publisher contracts. |

### 181. Handball Clubs — `HandballClubDataGenerator`

Handball clubs, players, coaches, teams, matches, tournaments, entries, training sessions, memberships, court bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/HandballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Handball Club    city=Riyadh
    ${match}=    Generate Handball Match    goals_home=28    goals_away=24
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Handball Club Positions** | — | Returns supported handball positions. |
| **Get Handball Club Match Formats** | — | Returns supported handball match formats. |
| **Generate Handball Club** | `name=None, city=None, status=None, overrides=None` | Generates a handball club with courts, teams, players, coaches, facilities and pricing. |
| **Generate Handball Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a handball player with position, level, physical stats, goals and contacts. |
| **Generate Handball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a handball coach with specialty, certifications, experience, languages and hourly rate. |
| **Generate Handball Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a handball team with division, squad size, coach, format and status. |
| **Generate Handball Match** | `club=None, home_team=None, away_team=None, match_date=None, goals_home=None, goals_away=None, status=None, overrides=None` | Generates a handball match with teams, goals, winner, margin and status. |
| **Generate Handball Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a handball tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Handball Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Handball Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Handball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a handball membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Handball Court Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Handball Club Invoice** | `club=None, court_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled handball invoice from court bookings, entries, training and memberships. |

### 182. Endocrinology Clinics — `EndocrinologyClinicDataGenerator`

Endocrinology clinics, endocrinologists, patients, consultations, lab tests, treatment plans, appointments, insulin prescriptions, diet plans and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/EndocrinologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Endocrinology Clinic    city=Riyadh
    ${patient}=    Generate Endocrine Patient    condition=Diabetes    hba1c=7.8
    ${lab}=    Generate Endocrine Lab Test    test_name=HbA1c
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Endocrine Conditions** | — | Returns supported endocrine conditions. |
| **Get Endocrine Tests** | — | Returns supported endocrine lab tests. |
| **Generate Endocrinology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an endocrinology clinic with specialists, labs, services, equipment, insurers and fees. |
| **Generate Endocrinologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an endocrinologist with specialty, certifications, languages, experience and fee. |
| **Generate Endocrine Patient** | `clinic=None, name=None, condition=None, hba1c=None, bmi=None, status=None, overrides=None` | Generates a patient with condition, HbA1c-derived control, BMI category, history and contacts. |
| **Generate Endocrinology Consultation** | `clinic=None, patient=None, endocrinologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Endocrine Lab Test** | `clinic=None, patient=None, endocrinologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates an endocrine lab test with value, flag, criticality, cost, VAT and total. |
| **Generate Endocrinology Treatment Plan** | `clinic=None, patient=None, endocrinologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Endocrinology Appointment** | `clinic=None, patient=None, endocrinologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Insulin Prescription** | `clinic=None, patient=None, endocrinologist=None, insulin_type=None, start_date=None, units_per_day=None, quantity_boxes=None, status=None, overrides=None` | Generates an insulin prescription with type, daily units, boxes, cost, VAT and total. |
| **Generate Endocrine Diet Plan** | `clinic=None, patient=None, dietitian=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a diet plan with calories, macros, restrictions, cost, VAT and total. |
| **Generate Endocrinology Clinic Invoice** | `clinic=None, consultation=None, lab_test=None, treatment_plan=None, appointment=None, insulin_prescription=None, diet_plan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled endocrinology invoice from consultations, labs, plans, appointments, prescriptions and diet plans. |

### 183. Painting Services — `PaintingServiceDataGenerator`

Painting companies, painters, customers, color consultations, surface inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/PaintingServiceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Painting Company    city=Riyadh
    ${quote}=    Generate Painting Quote    area_sqm=120
    ${job}=    Generate Painting Job    days=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Painting Service Types** | — | Returns supported painting service types. |
| **Get Painting Paint Types** | — | Returns supported paint types. |
| **Generate Painting Company** | `name=None, city=None, status=None, overrides=None` | Generates a painting company with crews, services, paint brands, pricing and status. |
| **Generate Painter** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a painter with specialty, certifications, experience, languages and hourly rate. |
| **Generate Painting Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a painting customer with property type, address, area, preferences and status. |
| **Generate Color Consultation** | `company=None, customer=None, consultant=None, consultation_date=None, duration_minutes=None, rooms_count=None, status=None, overrides=None` | Generates a color consultation with palette, rooms, duration, fee, VAT and total. |
| **Generate Surface Inspection** | `company=None, customer=None, painter=None, inspection_date=None, status=None, overrides=None` | Generates a surface inspection with condition, moisture, repairs, score, grade, fee, VAT and total. |
| **Generate Painting Quote** | `company=None, customer=None, service_type=None, area_sqm=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a painting quote with area, paint, labor, preparation, discount, VAT and total. |
| **Generate Painting Job** | `company=None, quote=None, painter=None, start_date=None, days=None, status=None, overrides=None` | Generates a painting job with schedule, crew, labor, material costs, VAT and total. |
| **Generate Painting Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a painting warranty with coverage, exclusions, dates, claim state and status. |
| **Generate Painting Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a painting maintenance visit with touch-ups, labor, materials, VAT and total. |
| **Generate Painting Invoice** | `company=None, quote=None, job=None, color_consultation=None, surface_inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled painting invoice from quotes, jobs, consultations, inspections and maintenance visits. |

### 184. Museums — `MuseumDataGenerator`

Museums, curators, visitors, exhibits, guided tours, ticket orders, artifact loans, memberships, education programs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/MuseumDataGenerator.py`

**Example:**

```robot
    ${museum}=    Generate Museum    city=Riyadh
    ${ticket}=    Generate Museum Ticket Order    visitors=4
    ${invoice}=    Generate Museum Invoice    ticket_order=${ticket}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Museum Types** | — | Returns supported museum types. |
| **Get Museum Collection Types** | — | Returns supported museum collection types. |
| **Generate Museum** | `name=None, city=None, status=None, overrides=None` | Generates a museum with galleries, collections, curators, exhibits, facilities, ticket pricing and status. |
| **Generate Museum Curator** | `museum=None, name=None, specialty=None, status=None, overrides=None` | Generates a museum curator with specialty, certifications, languages, experience and salary. |
| **Generate Museum Visitor** | `museum=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a museum visitor with type, contact, preferences, visit history and status. |
| **Generate Museum Exhibit** | `museum=None, curator=None, name=None, collection_type=None, status=None, overrides=None` | Generates a museum exhibit with collection type, period, artifacts, insurance, installation and status. |
| **Generate Museum Guided Tour** | `museum=None, guide=None, tour_name=None, tour_date=None, duration_minutes=None, visitors=None, status=None, overrides=None` | Generates a guided tour with guide, timing, capacity, fee, VAT and total. |
| **Generate Museum Ticket Order** | `museum=None, visitor=None, visit_date=None, ticket_type=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a museum ticket order with visitor type, ticket prices, discount, VAT and total. |
| **Generate Museum Artifact Loan** | `museum=None, exhibit=None, lender_name=None, start_date=None, duration_days=None, insurance_value=None, status=None, overrides=None` | Generates an artifact loan with lender, dates, insurance, borrowing fee, VAT and total. |
| **Generate Museum Membership** | `museum=None, visitor=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a museum membership with tier, benefits, fees, discount, VAT and total. |
| **Generate Museum Education Program** | `museum=None, curator=None, program_name=None, program_date=None, students=None, duration_minutes=None, status=None, overrides=None` | Generates an education program with audience, students, duration, materials, fee, VAT and total. |
| **Generate Museum Invoice** | `museum=None, ticket_order=None, guided_tour=None, membership=None, education_program=None, artifact_loan=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled museum invoice from ticket orders, tours, memberships, programs and loans. |

### 185. Honey Shops — `HoneyShopDataGenerator`

Honey shops, beekeepers, customers, products, orders, deliveries, gift boxes, subscriptions, quality tests and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/HoneyShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Honey Shop    city=Riyadh
    ${product}=    Generate Honey Product    honey_type=Sidr    weight_grams=500
    ${order}=    Generate Honey Order    quantity_grams=1000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Honey Shop Types** | — | Returns supported honey types. |
| **Get Honey Pack Types** | — | Returns supported honey pack types. |
| **Generate Honey Shop** | `name=None, city=None, status=None, overrides=None` | Generates a honey shop with beekeepers, products, services, certifications and status. |
| **Generate Honey Beekeeper** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a beekeeper with specialty, certifications, experience, languages and status. |
| **Generate Honey Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a honey customer with type, contact, preferences, history and status. |
| **Generate Honey Product** | `shop=None, name=None, honey_type=None, pack_type=None, weight_grams=None, price_per_kg=None, overrides=None` | Generates a honey product with type, pack, weight, price, total price, cost, margin and shelf life. |
| **Generate Honey Order** | `shop=None, product=None, customer=None, quantity_grams=None, order_date=None, status=None, overrides=None` | Generates a honey order with weight, subtotal, discount, delivery, VAT and total. |
| **Generate Honey Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a honey delivery with driver, distance, timing, fee, tip and status. |
| **Generate Honey Gift Box** | `shop=None, customer=None, name=None, jar_count=None, price=None, order_date=None, status=None, overrides=None` | Generates a honey gift box with jar count, packaging, price, cost, margin, VAT and total. |
| **Generate Honey Subscription** | `shop=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a honey subscription with plan, monthly jars, discount, VAT, total and remaining deliveries. |
| **Generate Honey Quality Test** | `shop=None, product=None, inspector=None, test_date=None, status=None, overrides=None` | Generates a honey quality test with moisture, purity, defects, score, grade, passed and status. |
| **Generate Honey Shop Invoice** | `shop=None, order=None, delivery=None, gift_box=None, subscription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled honey shop invoice from orders, deliveries, gift boxes and subscriptions. |

### 186. EdTech Platforms — `EdTechPlatformDataGenerator`

EdTech platforms, instructors, students, courses, enrollments, live classes, quizzes, certificates, corporate contracts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/EdTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate EdTech Platform    city=Riyadh
    ${course}=    Generate EdTech Course    lessons=24    price=499
    ${enrollment}=    Generate EdTech Enrollment    months=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get EdTech Subjects** | — | Returns supported edtech subjects. |
| **Get EdTech Plans** | — | Returns supported edtech subscription plans. |
| **Generate EdTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates an edtech platform with instructors, courses, plans, features, languages and status. |
| **Generate EdTech Instructor** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates an instructor with specialty, certifications, experience, rating and hourly rate. |
| **Generate EdTech Student** | `platform=None, name=None, student_type=None, status=None, overrides=None` | Generates a student with type, contact, interests, progress and status. |
| **Generate EdTech Course** | `platform=None, instructor=None, title=None, subject=None, lessons=None, price=None, overrides=None` | Generates a course with subject, lessons, duration, price, cost, margin, ratings and status. |
| **Generate EdTech Enrollment** | `platform=None, student=None, course=None, plan=None, months=None, start_date=None, discount_percent=None, status=None, overrides=None` | Generates an enrollment with plan, period, discount, VAT and total. |
| **Generate Live Class Session** | `platform=None, course=None, instructor=None, topic=None, session_date=None, duration_minutes=None, students=None, status=None, overrides=None` | Generates a live class session with attendees, duration, fee, VAT and total. |
| **Generate Quiz Assessment** | `platform=None, course=None, student=None, quiz_title=None, quiz_date=None, questions=None, status=None, overrides=None` | Generates a quiz assessment with correctness, score, grade, pass status and status. |
| **Generate EdTech Certificate** | `platform=None, student=None, course=None, completion_date=None, score_percent=None, status=None, overrides=None` | Generates a certificate with eligibility, final score, grade, issue date, expiry and status. |
| **Generate Corporate Training Contract** | `platform=None, company_name=None, course=None, seats=None, price_per_seat=None, start_date=None, status=None, overrides=None` | Generates a corporate training contract with seats, pricing, discount, VAT and total. |
| **Generate EdTech Invoice** | `platform=None, enrollment=None, live_class=None, corporate_contract=None, enrollments=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled edtech invoice from enrollments, live classes and corporate contracts. |

### 187. Basketball Clubs — `BasketballClubDataGenerator`

Basketball clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, court bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/BasketballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Basketball Club    city=Riyadh
    ${game}=    Generate Basketball Game    points_home=98    points_away=91
    ${booking}=    Generate Basketball Court Booking    duration_minutes=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Basketball Positions** | — | Returns supported basketball positions. |
| **Get Basketball Match Formats** | — | Returns supported basketball match formats. |
| **Generate Basketball Club** | `name=None, city=None, status=None, overrides=None` | Generates a basketball club with courts, teams, players, coaches, facilities and pricing. |
| **Generate Basketball Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a basketball player with position, level, physical stats, scoring averages and contacts. |
| **Generate Basketball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a basketball coach with specialty, certifications, experience, languages and rate. |
| **Generate Basketball Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a basketball team with division, squad size, coach, format and status. |
| **Generate Basketball Game** | `club=None, home_team=None, away_team=None, game_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a basketball game with teams, points, winner, margin and status. |
| **Generate Basketball Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a basketball tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Basketball Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Basketball Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Basketball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a basketball membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Basketball Court Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Basketball Club Invoice** | `club=None, court_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled basketball invoice from court bookings, entries, training and memberships. |

### 188. Urology Clinics — `UrologyClinicDataGenerator`

Urology clinics, urologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/UrologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Urology Clinic    city=Riyadh
    ${patient}=    Generate Urology Patient    condition=Kidney Stones    risk_score=7
    ${plan}=    Generate Urology Treatment Plan    weeks=8
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Urology Conditions** | — | Returns supported urology conditions. |
| **Get Urology Tests** | — | Returns supported urology tests. |
| **Generate Urology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a urology clinic with specialists, rooms, equipment, services, insurers and fees. |
| **Generate Urologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a urologist with specialty, certifications, languages, experience and fee. |
| **Generate Urology Patient** | `clinic=None, name=None, condition=None, risk_score=None, status=None, overrides=None` | Generates a patient with condition, risk-derived level, kidney function, symptoms and contacts. |
| **Generate Urology Consultation** | `clinic=None, patient=None, urologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Urology Test** | `clinic=None, patient=None, urologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a urology test with value, flag, criticality, cost, VAT and total. |
| **Generate Urology Treatment Plan** | `clinic=None, patient=None, urologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Urology Procedure** | `clinic=None, patient=None, urologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a urology procedure with type, anesthesia, duration, cost, VAT and total. |
| **Generate Urology Appointment** | `clinic=None, patient=None, urologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Urology Prescription** | `clinic=None, patient=None, urologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a urology prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Urology Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, appointment=None, prescription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled urology invoice from consultations, tests, plans, procedures, appointments and prescriptions. |

### 189. Flooring Services — `FlooringServiceDataGenerator`

Flooring companies, installers, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/FlooringServiceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Flooring Company    city=Riyadh
    ${quote}=    Generate Flooring Quote    floor_area_sqm=120
    ${job}=    Generate Flooring Job    days=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Flooring Service Types** | — | Returns supported flooring service types. |
| **Get Flooring Materials** | — | Returns supported flooring materials. |
| **Generate Flooring Company** | `name=None, city=None, status=None, overrides=None` | Generates a flooring company with crews, services, materials, showroom and pricing. |
| **Generate Flooring Installer** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a flooring installer with specialty, certifications, experience, languages and hourly rate. |
| **Generate Flooring Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a flooring customer with property type, address, room count, area and status. |
| **Generate Flooring Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a flooring crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Flooring Inspection** | `company=None, customer=None, installer=None, inspection_date=None, status=None, overrides=None` | Generates a flooring inspection with surface issues, moisture, score, grade, fee, VAT and total. |
| **Generate Flooring Quote** | `company=None, customer=None, service_type=None, floor_area_sqm=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a flooring quote with area, material, labor and removal costs, discount, VAT and total. |
| **Generate Flooring Job** | `company=None, quote=None, installer=None, crew=None, start_date=None, days=None, status=None, overrides=None` | Generates a flooring job with schedule, crew, material, labor, removal costs, VAT and total. |
| **Generate Flooring Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a flooring warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Flooring Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a flooring maintenance visit with labor, materials, VAT and total. |
| **Generate Flooring Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled flooring invoice from quotes, jobs, inspections and maintenance visits. |

### 190. Arcades — `ArcadeDataGenerator`

Arcades, technicians, customers, games, cards, party packages, tournaments, prize redemptions, visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ArcadeDataGenerator.py`

**Example:**

```robot
    ${arcade}=    Generate Arcade    city=Riyadh
    ${card}=    Generate Arcade Card    tokens=200
    ${party}=    Generate Arcade Party Package    guests=12    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Arcade Game Types** | — | Returns supported arcade game types. |
| **Get Arcade Prize Tiers** | — | Returns supported arcade prize tiers. |
| **Generate Arcade** | `name=None, city=None, status=None, overrides=None` | Generates an arcade with machines, games, prizes, party rooms, services and pricing. |
| **Generate Arcade Technician** | `arcade=None, name=None, specialty=None, status=None, overrides=None` | Generates an arcade technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Arcade Customer** | `arcade=None, name=None, customer_type=None, status=None, overrides=None` | Generates an arcade customer with type, contact, preferences, loyalty and status. |
| **Generate Arcade Game** | `arcade=None, name=None, game_type=None, tokens_per_play=None, status=None, overrides=None` | Generates an arcade game machine with type, token cost, payout tickets, revenue and status. |
| **Generate Arcade Card** | `arcade=None, customer=None, tokens=None, card_date=None, status=None, overrides=None` | Generates an arcade game card with tokens, bonus tokens, price per token, VAT and total. |
| **Generate Arcade Party Package** | `arcade=None, customer=None, package_name=None, party_date=None, guests=None, hours=None, discount_percent=None, status=None, overrides=None` | Generates an arcade party package with guests, hours, add-ons, discount, VAT and total. |
| **Generate Arcade Tournament** | `arcade=None, name=None, game_type=None, start_date=None, days=None, players=None, entry_fee=None, status=None, overrides=None` | Generates an arcade tournament with game type, dates, players, entry fees, prize pool and status. |
| **Generate Arcade Prize Redemption** | `arcade=None, customer=None, prize_name=None, prize_tier=None, tickets_redeemed=None, redemption_date=None, status=None, overrides=None` | Generates a prize redemption with ticket cost, prize value, VAT and total. |
| **Generate Arcade Visit** | `arcade=None, customer=None, card=None, visit_date=None, duration_minutes=None, players=None, status=None, overrides=None` | Generates an arcade visit with players, duration, play cost, snacks, VAT and total. |
| **Generate Arcade Invoice** | `arcade=None, card=None, party_package=None, tournament=None, visit=None, prize_redemption=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled arcade invoice from cards, parties, tournaments, visits and prize redemptions. |

### 191. Cheese Shops — `CheeseShopDataGenerator`

Cheese shops, cheesemakers, customers, products, orders, deliveries, gift boxes, subscriptions, quality tests and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/CheeseShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Cheese Shop    city=Riyadh
    ${product}=    Generate Cheese Product    cheese_type=Cheddar    weight_grams=500
    ${order}=    Generate Cheese Order    quantity_grams=1000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cheese Types** | — | Returns supported cheese types. |
| **Get Cheese Pack Types** | — | Returns supported cheese pack types. |
| **Generate Cheese Shop** | `name=None, city=None, status=None, overrides=None` | Generates a cheese shop with cheesemakers, products, services, certifications and status. |
| **Generate Cheesemaker** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a cheesemaker with specialty, certifications, experience, languages and status. |
| **Generate Cheese Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a cheese customer with type, contact, preferences, history and status. |
| **Generate Cheese Product** | `shop=None, name=None, cheese_type=None, pack_type=None, weight_grams=None, price_per_kg=None, overrides=None` | Generates a cheese product with type, pack, weight, price, total price, cost, margin and expiry. |
| **Generate Cheese Order** | `shop=None, product=None, customer=None, quantity_grams=None, order_date=None, status=None, overrides=None` | Generates a cheese order with weight, subtotal, discount, delivery, VAT and total. |
| **Generate Cheese Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a cheese delivery with driver, distance, timing, temperature, fee, tip and status. |
| **Generate Cheese Gift Box** | `shop=None, customer=None, name=None, cheese_count=None, price=None, order_date=None, status=None, overrides=None` | Generates a cheese gift box with cheese count, packaging, price, cost, margin, VAT and total. |
| **Generate Cheese Subscription** | `shop=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a cheese subscription with plan, monthly boxes, discount, VAT, total and remaining deliveries. |
| **Generate Cheese Quality Test** | `shop=None, product=None, inspector=None, test_date=None, status=None, overrides=None` | Generates a cheese quality test with moisture, fat, defects, score, grade, passed and status. |
| **Generate Cheese Shop Invoice** | `shop=None, order=None, delivery=None, gift_box=None, subscription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cheese shop invoice from orders, deliveries, gift boxes and subscriptions. |

### 192. HR Platforms — `HRPlatformDataGenerator`

HR platforms, consultants, employees, job openings, candidates, recruitments, subscriptions, training courses, payroll runs and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/HRPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate HR Platform    city=Riyadh
    ${employee}=    Generate HR Employee    salary=15000
    ${payroll}=    Generate HR Payroll Run
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get HR Platform Modules** | — | Returns supported HR platform modules. |
| **Get HR Plans** | — | Returns supported HR platform subscription plans. |
| **Generate HR Platform** | `name=None, city=None, status=None, overrides=None` | Generates an HR platform with modules, plans, features, integrations and status. |
| **Generate HR Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates an HR consultant with specialty, certifications, experience, languages and hourly rate. |
| **Generate HR Employee** | `platform=None, name=None, department=None, salary=None, status=None, overrides=None` | Generates an HR employee with department, salary, allowances, hire date and status. |
| **Generate HR Job Opening** | `platform=None, title=None, department=None, openings=None, salary_min=None, salary_max=None, status=None, overrides=None` | Generates a job opening with department, openings count, salary range, requirements and status. |
| **Generate HR Candidate** | `platform=None, job=None, name=None, experience_years=None, expected_salary=None, status=None, overrides=None` | Generates a candidate with experience, expected salary, skills, stage and status. |
| **Generate HR Recruitment** | `platform=None, job=None, candidate=None, offer_salary=None, placement_fee_percent=None, start_date=None, status=None, overrides=None` | Generates a recruitment record with salary, placement fee, VAT, total and status. |
| **Generate HR Subscription** | `platform=None, customer_name=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates an HR platform subscription with plan, seats, discount, VAT, total and status. |
| **Generate HR Training Course** | `platform=None, name=None, hours=None, price=None, status=None, overrides=None` | Generates an HR training course with hours, price, cost, margin, seats and status. |
| **Generate HR Payroll Run** | `platform=None, employees=None, month=None, status=None, overrides=None` | Generates a payroll run with gross, deductions, net, contributions, admin fee, VAT and total cost. |
| **Generate HR Platform Invoice** | `platform=None, subscription=None, training_courses=None, recruitment=None, payroll_run=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled HR platform invoice from subscriptions, courses, recruitment and payroll runs. |

### 193. Baseball Clubs — `BaseballClubDataGenerator`

Baseball clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, field bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/BaseballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Baseball Club    city=Riyadh
    ${game}=    Generate Baseball Game    runs_home=7    runs_away=4
    ${booking}=    Generate Baseball Field Booking    duration_minutes=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Baseball Positions** | — | Returns supported baseball positions. |
| **Get Baseball Match Formats** | — | Returns supported baseball match formats. |
| **Generate Baseball Club** | `name=None, city=None, status=None, overrides=None` | Generates a baseball club with fields, teams, players, coaches, facilities and pricing. |
| **Generate Baseball Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a baseball player with position, level, physical stats, batting stats and contacts. |
| **Generate Baseball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a baseball coach with specialty, certifications, experience, languages and rate. |
| **Generate Baseball Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a baseball team with division, roster size, coach, format and status. |
| **Generate Baseball Game** | `club=None, home_team=None, away_team=None, game_date=None, runs_home=None, runs_away=None, status=None, overrides=None` | Generates a baseball game with teams, runs, winner, margin and status. |
| **Generate Baseball Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a baseball tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Baseball Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Baseball Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Baseball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a baseball membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Baseball Field Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a field booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Baseball Club Invoice** | `club=None, field_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled baseball invoice from field bookings, entries, training and memberships. |

### 194. Allergy Clinics — `AllergyClinicDataGenerator`

Allergy clinics, allergists, patients, consultations, allergy tests, immunotherapy plans, prescriptions, appointments, assessments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/AllergyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Allergy Clinic    city=Riyadh
    ${patient}=    Generate Allergy Patient    condition=Peanut Allergy    severity_score=8
    ${plan}=    Generate Immunotherapy Plan    weeks=16
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Allergy Conditions** | — | Returns supported allergy conditions. |
| **Get Allergy Tests** | — | Returns supported allergy tests. |
| **Generate Allergy Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an allergy clinic with specialists, rooms, tests, services, insurers and fees. |
| **Generate Allergist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an allergist with specialty, certifications, languages, experience and fee. |
| **Generate Allergy Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity-derived level, IgE level, reactions and contacts. |
| **Generate Allergy Consultation** | `clinic=None, patient=None, allergist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Allergy Test** | `clinic=None, patient=None, allergist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates an allergy test with value, flag, criticality, cost, VAT and total. |
| **Generate Immunotherapy Plan** | `clinic=None, patient=None, allergist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates an immunotherapy plan with build-up sessions, maintenance, cost, discount, VAT and total. |
| **Generate Allergy Prescription** | `clinic=None, patient=None, allergist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates an allergy prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Allergy Appointment** | `clinic=None, patient=None, allergist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Allergy Assessment** | `clinic=None, patient=None, allergist=None, assessment_date=None, status=None, overrides=None` | Generates an allergy assessment with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Allergy Clinic Invoice** | `clinic=None, consultation=None, test=None, immunotherapy_plan=None, prescription=None, appointment=None, assessment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled allergy invoice from consultations, tests, immunotherapy, prescriptions, appointments and assessments. |

### 195. Fencing Services — `FencingServiceDataGenerator`

Fencing companies, installers, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/FencingServiceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Fencing Company    city=Riyadh
    ${quote}=    Generate Fencing Quote    linear_meters=120
    ${job}=    Generate Fencing Job    days=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fencing Service Types** | — | Returns supported fencing service types. |
| **Get Fencing Materials** | — | Returns supported fencing materials. |
| **Generate Fencing Company** | `name=None, city=None, status=None, overrides=None` | Generates a fencing company with crews, services, materials, certifications and pricing. |
| **Generate Fence Installer** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a fence installer with specialty, certifications, experience, languages and hourly rate. |
| **Generate Fencing Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a fencing customer with property type, address, fence details and status. |
| **Generate Fencing Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a fencing crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Fence Inspection** | `company=None, customer=None, installer=None, inspection_date=None, status=None, overrides=None` | Generates a fence inspection with issues, stability score, grade, fee, VAT and total. |
| **Generate Fencing Quote** | `company=None, customer=None, service_type=None, linear_meters=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a fencing quote with length, material, labor and removal costs, discount, VAT and total. |
| **Generate Fencing Job** | `company=None, quote=None, installer=None, crew=None, start_date=None, days=None, status=None, overrides=None` | Generates a fencing job with schedule, crew, material, labor, removal costs, VAT and total. |
| **Generate Fence Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a fence warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Fencing Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a fencing maintenance visit with labor, materials, VAT and total. |
| **Generate Fencing Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled fencing invoice from quotes, jobs, inspections and maintenance visits. |

### 196. Ski Mountains — `SkiMountainDataGenerator`

Ski resorts, instructors, guests, ski passes, lessons, equipment rentals, lodge bookings, trails, rescue reports and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/SkiMountainDataGenerator.py`

**Example:**

```robot
    ${resort}=    Generate Ski Resort    city=AlUla
    ${pass}=    Generate Ski Pass    pass_type=Weekend    days=2
    ${booking}=    Generate Ski Lodge Booking    nights=3    guests=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ski Resort Activities** | — | Returns supported ski resort activities. |
| **Get Ski Pass Types** | — | Returns supported ski pass types. |
| **Generate Ski Mountain Resort** | `name=None, city=None, status=None, overrides=None` | Generates a ski resort with trails, lifts, lodge, school, rental shop, activities and pricing. |
| **Generate Ski Instructor** | `resort=None, name=None, specialty=None, status=None, overrides=None` | Generates a ski instructor with specialty, certifications, languages, experience and hourly rate. |
| **Generate Ski Guest** | `resort=None, name=None, skill_level=None, status=None, overrides=None` | Generates a ski guest with skill level, contact, preferences, history and status. |
| **Generate Ski Pass** | `resort=None, guest=None, pass_type=None, start_date=None, days=None, passes=None, discount_percent=None, status=None, overrides=None` | Generates a ski pass with type, dates, passes, discount, VAT and total. |
| **Generate Ski Mountain Lesson** | `resort=None, instructor=None, guest=None, lesson_date=None, hours=None, participants=None, status=None, overrides=None` | Generates a ski lesson with instructor, duration, participants, cost, VAT and total. |
| **Generate Ski Rental** | `resort=None, guest=None, rental_date=None, days=None, equipment=None, discount_percent=None, status=None, overrides=None` | Generates a ski equipment rental with equipment, days, discount, VAT and total. |
| **Generate Ski Lodge Booking** | `resort=None, guest=None, room_type=None, check_in=None, nights=None, guests=None, discount_percent=None, status=None, overrides=None` | Generates a ski lodge booking with room type, nights, guests, discount, VAT and total. |
| **Generate Ski Trail** | `resort=None, name=None, difficulty=None, length_km=None, status=None, overrides=None` | Generates a ski trail with difficulty, length, vertical drop, capacity and status. |
| **Generate Ski Rescue Report** | `resort=None, guest=None, rescue_date=None, incident_type=None, severity=None, status=None, overrides=None` | Generates a ski rescue report with incident severity, rescue cost, VAT and total. |
| **Generate Ski Resort Invoice** | `resort=None, ski_pass=None, ski_lesson=None, ski_rental=None, lodge_booking=None, rescue_report=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled ski resort invoice from passes, lessons, rentals, lodge bookings and rescue reports. |

### 197. Burger Shops — `BurgerShopDataGenerator`

Burger shops, chefs, customers, burger products, orders, deliveries, combo meals, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/BurgerShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Burger Shop    city=Riyadh
    ${product}=    Generate Burger Product    burger_type=Cheeseburger
    ${order}=    Generate Burger Order    burgers_count=4    sides_count=2    drinks_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Burger Types** | — | Returns supported burger types. |
| **Get Burger Toppings** | — | Returns supported burger toppings. |
| **Generate Burger Shop** | `name=None, city=None, status=None, overrides=None` | Generates a burger shop with kitchens, chefs, menu, services and pricing. |
| **Generate Burger Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a burger chef with specialty, certifications, experience, languages and status. |
| **Generate Burger Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a burger customer with type, contact, preferences, history and status. |
| **Generate Burger Product** | `shop=None, name=None, burger_type=None, toppings_count=None, price=None, overrides=None` | Generates a burger product with type, toppings, price, cost, margin and calories. |
| **Generate Burger Order** | `shop=None, product=None, customer=None, burgers_count=None, sides_count=None, drinks_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a burger order with item counts, subtotal, discount, delivery, VAT and total. |
| **Generate Burger Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a burger delivery with distance, timing, fee, tip and status. |
| **Generate Burger Combo Meal** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a combo meal with burger, side, drink, price, cost, margin, VAT and total. |
| **Generate Burger Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Burger Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a burger quality check with temperature, defects, score, grade, passed and status. |
| **Generate Burger Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled burger-shop invoice from orders, deliveries, combos and catering orders. |

### 198. Fleet Management Platforms — `FleetManagementPlatformDataGenerator`

Fleet platforms, managers, vehicles, drivers, trips, maintenance records, fuel logs, subscriptions, inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/FleetManagementPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate Fleet Platform    city=Riyadh
    ${trip}=    Generate Fleet Trip    distance_km=120
    ${maintenance}=    Generate Fleet Maintenance Record    labor_hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fleet Platform Modules** | — | Returns supported fleet platform modules. |
| **Get Fleet Plans** | — | Returns supported fleet platform subscription plans. |
| **Generate Fleet Platform** | `name=None, city=None, status=None, overrides=None` | Generates a fleet management platform with modules, plans, features, integrations and status. |
| **Generate Fleet Manager** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a fleet manager with specialty, certifications, experience, languages and status. |
| **Generate Fleet Platform Vehicle** | `platform=None, plate_number=None, vehicle_type=None, status=None, overrides=None` | Generates a fleet vehicle with type, plate, odometer, fuel type, capacity and status. |
| **Generate Fleet Driver** | `platform=None, vehicle=None, name=None, license_class=None, status=None, overrides=None` | Generates a fleet driver with license, experience, safety rating, salary and status. |
| **Generate Fleet Trip** | `platform=None, vehicle=None, driver=None, trip_date=None, distance_km=None, status=None, overrides=None` | Generates a fleet trip with distance, fuel liters, fuel cost, driver fee, VAT and total. |
| **Generate Fleet Maintenance Record** | `platform=None, vehicle=None, garage=None, maintenance_date=None, labor_hours=None, parts_cost=None, status=None, overrides=None` | Generates a maintenance record with labor, parts, subtotal, VAT and total. |
| **Generate Fleet Fuel Log** | `platform=None, vehicle=None, driver=None, fuel_date=None, liters=None, price_per_liter=None, status=None, overrides=None` | Generates a fuel log with liters, price per liter, subtotal, VAT and total. |
| **Generate Fleet Subscription** | `platform=None, customer_name=None, plan=None, months=None, vehicles_count=None, start_date=None, status=None, overrides=None` | Generates a fleet platform subscription with plan, vehicles, discount, VAT and total. |
| **Generate Fleet Inspection** | `platform=None, vehicle=None, driver=None, inspection_date=None, status=None, overrides=None` | Generates a vehicle inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Fleet Platform Invoice** | `platform=None, subscription=None, maintenance=None, fuel_logs=None, inspection=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled fleet platform invoice from subscriptions, maintenance, fuel logs and inspections. |

### 199. Lacrosse Clubs — `LacrosseClubDataGenerator`

Lacrosse clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, field bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/LacrosseClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Lacrosse Club    city=Riyadh
    ${game}=    Generate Lacrosse Game    goals_home=12    goals_away=9
    ${booking}=    Generate Lacrosse Field Booking    duration_minutes=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Lacrosse Positions** | — | Returns supported lacrosse positions. |
| **Get Lacrosse Match Formats** | — | Returns supported lacrosse match formats. |
| **Generate Lacrosse Club** | `name=None, city=None, status=None, overrides=None` | Generates a lacrosse club with fields, teams, players, coaches, facilities and pricing. |
| **Generate Lacrosse Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a lacrosse player with position, level, physical stats, scoring stats and contacts. |
| **Generate Lacrosse Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a lacrosse coach with specialty, certifications, experience, languages and rate. |
| **Generate Lacrosse Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a lacrosse team with division, roster size, coach, format and status. |
| **Generate Lacrosse Game** | `club=None, home_team=None, away_team=None, game_date=None, goals_home=None, goals_away=None, status=None, overrides=None` | Generates a lacrosse game with teams, goals, winner, margin and status. |
| **Generate Lacrosse Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a lacrosse tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Lacrosse Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Lacrosse Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Lacrosse Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a lacrosse membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Lacrosse Field Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a field booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Lacrosse Club Invoice** | `club=None, field_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled lacrosse invoice from field bookings, entries, training and memberships. |

### 200. Rheumatology Clinics — `RheumatologyClinicDataGenerator`

Rheumatology clinics, rheumatologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/RheumatologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Rheumatology Clinic    city=Riyadh
    ${patient}=    Generate Rheumatology Patient    condition=Gout    severity_score=6
    ${plan}=    Generate Rheumatology Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Rheumatology Conditions** | — | Returns supported rheumatology conditions. |
| **Get Rheumatology Tests** | — | Returns supported rheumatology tests. |
| **Generate Rheumatology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a rheumatology clinic with specialists, rooms, tests, infusion suite, services and fees. |
| **Generate Rheumatologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a rheumatologist with specialty, certifications, languages, experience and fee. |
| **Generate Rheumatology Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity-derived level, inflammatory markers, joints and contacts. |
| **Generate Rheumatology Consultation** | `clinic=None, patient=None, rheumatologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Rheumatology Test** | `clinic=None, patient=None, rheumatologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a rheumatology test with value, flag, criticality, cost, VAT and total. |
| **Generate Rheumatology Treatment Plan** | `clinic=None, patient=None, rheumatologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Rheumatology Procedure** | `clinic=None, patient=None, rheumatologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a rheumatology procedure with type, anesthesia, duration, cost, VAT and total. |
| **Generate Rheumatology Prescription** | `clinic=None, patient=None, rheumatologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a rheumatology prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Rheumatology Appointment** | `clinic=None, patient=None, rheumatologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Rheumatology Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled rheumatology invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 201. Gutter Cleaning — `GutterCleaningDataGenerator`

Gutter companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/GutterCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Gutter Company    city=Riyadh
    ${quote}=    Generate Gutter Quote    linear_meters=80
    ${job}=    Generate Gutter Job    days=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Gutter Service Types** | — | Returns supported gutter service types. |
| **Get Gutter Materials** | — | Returns supported gutter materials. |
| **Generate Gutter Company** | `name=None, city=None, status=None, overrides=None` | Generates a gutter company with crews, services, materials, certifications and pricing. |
| **Generate Gutter Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a gutter technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Gutter Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a gutter customer with property type, address, gutter length, stories and status. |
| **Generate Gutter Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a gutter crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Gutter Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a gutter inspection with issues, flow score, grade, fee, VAT and total. |
| **Generate Gutter Quote** | `company=None, customer=None, service_type=None, linear_meters=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a gutter quote with length, material, labor and removal costs, discount, VAT and total. |
| **Generate Gutter Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, days=None, status=None, overrides=None` | Generates a gutter job with schedule, crew, material, labor, removal costs, VAT and total. |
| **Generate Gutter Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a gutter warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Gutter Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a gutter maintenance visit with labor, materials, VAT and total. |
| **Generate Gutter Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled gutter invoice from quotes, jobs, inspections and maintenance visits. |

### 202. Star Domes — `StarDomeDataGenerator`

Star-dome planetariums, astronomers, visitors, shows, ticket orders, memberships, education programs, dome rentals, audio guides and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/StarDomeDataGenerator.py`

**Example:**

```robot
    ${planetarium}=    Generate Planetarium    city=Riyadh
    ${ticket}=    Generate Planetarium Ticket Order    ticket_type=Family
    ${show}=    Generate Planetarium Show    show_name=Black Holes
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Star Dome Shows** | — | Returns supported planetarium show names. |
| **Get Star Dome Ticket Types** | — | Returns supported planetarium ticket types. |
| **Generate Star Dome** | `name=None, city=None, status=None, overrides=None` | Generates a planetarium with dome, seat capacity, shows, astronomers, facilities and pricing. |
| **Generate Star Dome Astronomer** | `planetarium=None, name=None, specialty=None, status=None, overrides=None` | Generates an astronomer/presenter with specialty, certifications, languages and presentation rate. |
| **Generate Star Dome Visitor** | `planetarium=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a visitor with type, contact, preferences, visit history and status. |
| **Generate Star Dome Show** | `planetarium=None, astronomer=None, show_name=None, show_date=None, start_time=None, duration_minutes=None, status=None, overrides=None` | Generates a scheduled show with presenter, time, duration, language, seats and status. |
| **Generate Star Dome Ticket Order** | `planetarium=None, visitor=None, show=None, visit_date=None, ticket_type=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a ticket order with visitor type, ticket prices, discount, VAT and total. |
| **Generate Star Dome Membership** | `planetarium=None, visitor=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a planetarium membership with tier, benefits, fees, discount, VAT and total. |
| **Generate Star Dome Education Program** | `planetarium=None, astronomer=None, program_name=None, program_date=None, students=None, duration_minutes=None, status=None, overrides=None` | Generates an education program with students, duration, materials, fee, VAT and total. |
| **Generate Star Dome Dome Rental** | `planetarium=None, customer_name=None, event_name=None, rental_date=None, hours=None, guests=None, discount_percent=None, status=None, overrides=None` | Generates a dome rental with date, hours, guests, hourly rate, discount, VAT and total. |
| **Generate Star Dome Audio Guide** | `planetarium=None, visitor=None, show=None, language=None, devices=None, rental_date=None, status=None, overrides=None` | Generates an audio guide rental with language, devices, daily rate, discount, VAT and total. |
| **Generate Star Dome Invoice** | `planetarium=None, ticket_order=None, membership=None, education_program=None, dome_rental=None, audio_guide=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled planetarium invoice from ticket orders, memberships, programs, dome rentals and audio guides. |

### 203. Smoothie Bars — `SmoothieBarDataGenerator`

Smoothie bars, chefs, customers, products, orders, deliveries, combos, subscriptions, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/SmoothieBarDataGenerator.py`

**Example:**

```robot
    ${bar}=    Generate Smoothie Bar    city=Riyadh
    ${product}=    Generate Smoothie Product    smoothie_type=Berry Blast    size=Large
    ${order}=    Generate Smoothie Order    smoothies_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Smoothie Types** | — | Returns supported smoothie types. |
| **Get Smoothie Sizes** | — | Returns supported smoothie sizes. |
| **Generate Smoothie Bar** | `name=None, city=None, status=None, overrides=None` | Generates a smoothie bar with blenders, chefs, menu, services, ingredients and pricing. |
| **Generate Smoothie Chef** | `bar=None, name=None, specialty=None, status=None, overrides=None` | Generates a smoothie chef with specialty, certifications, experience, languages and status. |
| **Generate Smoothie Customer** | `bar=None, name=None, customer_type=None, status=None, overrides=None` | Generates a smoothie customer with type, contact, preferences, history and status. |
| **Generate Smoothie Product** | `bar=None, name=None, smoothie_type=None, size=None, price=None, overrides=None` | Generates a smoothie product with type, size, ingredients, price, cost, margin and calories. |
| **Generate Smoothie Order** | `bar=None, product=None, customer=None, smoothies_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a smoothie order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Smoothie Delivery** | `bar=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a smoothie delivery with distance, timing, fee, tip and status. |
| **Generate Smoothie Combo** | `bar=None, product=None, name=None, snack=None, price=None, combo_date=None, status=None, overrides=None` | Generates a smoothie combo with snack, price, cost, margin, VAT and total. |
| **Generate Smoothie Subscription** | `bar=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None` | Generates a smoothie subscription with plan, discounts, VAT, total and remaining deliveries. |
| **Generate Smoothie Quality Check** | `bar=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a smoothie quality check with temperature, defects, score, grade, passed and status. |
| **Generate Smoothie Bar Invoice** | `bar=None, order=None, delivery=None, combo=None, subscription=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled smoothie-bar invoice from orders, deliveries, combos and subscriptions. |

### 204. InsurTech Platforms — `InsurTechPlatformDataGenerator`

InsurTech platforms, consultants, customers, policies, claims, quotes, subscriptions, commissions, renewals and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/InsurTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate InsurTech Platform    city=Riyadh
    ${policy}=    Generate Insurance Policy    policy_type=Health    premium=450
    ${claim}=    Generate Insurance Claim    claim_amount=10000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get InsurTech Modules** | — | Returns supported insurtech platform modules. |
| **Get InsurTech Plans** | — | Returns supported insurtech platform subscription plans. |
| **Generate InsurTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates an insurtech platform with modules, plans, features, integrations and status. |
| **Generate InsurTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates an insurtech consultant with specialty, certifications, experience, languages and rate. |
| **Generate InsurTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates an insurance customer with type, contact, risk profile, policies and status. |
| **Generate Insurance Policy** | `platform=None, customer=None, policy_type=None, coverage_amount=None, premium=None, start_date=None, months=None, status=None, overrides=None` | Generates an insurance policy with coverage, monthly premium, annual premium, VAT, total and dates. |
| **Generate InsurTech Claim** | `platform=None, policy=None, claim_type=None, incident_date=None, claim_amount=None, status=None, overrides=None` | Generates an insurance claim with approved amount, deductible, payout, processing fee, VAT and total. |
| **Generate Insurance Quote** | `platform=None, customer=None, policy_type=None, coverage_amount=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates an insurance quote with coverage, rate, base premium, discount, VAT and total. |
| **Generate InsurTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, users=None, start_date=None, status=None, overrides=None` | Generates an insurtech subscription with plan, users, discount, VAT and total. |
| **Generate InsurTech Commission** | `platform=None, policy=None, agent_name=None, commission_percent=None, commission_date=None, status=None, overrides=None` | Generates an agent commission with rate, base premium, commission, VAT and total. |
| **Generate Insurance Renewal** | `platform=None, policy=None, renewal_date=None, premium_change_percent=None, discount_percent=None, status=None, overrides=None` | Generates a policy renewal with changed premium, discount, VAT and total. |
| **Generate InsurTech Platform Invoice** | `platform=None, subscription=None, quote=None, commission=None, renewal=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled insurtech invoice from subscriptions, quotes, commissions and renewals. |

### 205. Karate Clubs — `KarateClubDataGenerator`

Karate clubs, karatekas, sensei, teams, bouts, tournaments, entries, training sessions, memberships, dojo bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/KarateClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Karate Club    city=Riyadh
    ${bout}=    Generate Karate Bout    points_home=3    points_away=1
    ${booking}=    Generate Karate Dojo Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Karate Belts** | — | Returns supported karate belt ranks. |
| **Get Karate Competition Formats** | — | Returns supported karate competition formats. |
| **Generate Karate Club** | `name=None, city=None, status=None, overrides=None` | Generates a karate club with dojos, teams, karatekas, sensei, facilities and pricing. |
| **Generate Karateka** | `club=None, name=None, belt=None, level=None, status=None, overrides=None` | Generates a karateka with belt rank, level, strengths, competition stats and contacts. |
| **Generate Karate Sensei** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a karate sensei with specialty, certifications, experience, languages and rate. |
| **Generate Karate Team** | `club=None, sensei=None, name=None, format=None, members_count=None, status=None, overrides=None` | Generates a karate team with format, coach, roster size, wins and status. |
| **Generate Karate Bout** | `club=None, home_competitor=None, away_competitor=None, bout_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a karate bout with competitors, points, winner, margin and status. |
| **Generate Karate Tournament** | `club=None, name=None, format=None, start_date=None, days=None, competitors=None, status=None, overrides=None` | Generates a karate tournament with dates, competitors, entry fees, prize pool and status. |
| **Generate Karate Tournament Entry** | `club=None, tournament=None, competitor=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with category, fee, payment state and status. |
| **Generate Karate Training Session** | `club=None, sensei=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with sensei, team, duration, attendees, cost, VAT and total. |
| **Generate Karate Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a karate membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Karate Dojo Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a dojo booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Karate Club Invoice** | `club=None, dojo_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled karate invoice from dojo bookings, entries, training and memberships. |

### 206. Pulmonology Clinics — `PulmonologyClinicDataGenerator`

Pulmonology clinics, pulmonologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/PulmonologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Pulmonology Clinic    city=Riyadh
    ${patient}=    Generate Pulmonology Patient    condition=Asthma    severity_score=6
    ${plan}=    Generate Pulmonology Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pulmonology Conditions** | — | Returns supported pulmonology conditions. |
| **Get Pulmonology Tests** | — | Returns supported pulmonology tests. |
| **Generate Pulmonology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a pulmonology clinic with specialists, labs, pulmonary function lab, sleep lab and fees. |
| **Generate Pulmonologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a pulmonologist with specialty, certifications, languages, experience and fee. |
| **Generate Pulmonology Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity level, lung function, oxygen saturation and contacts. |
| **Generate Pulmonology Consultation** | `clinic=None, patient=None, pulmonologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Pulmonology Test** | `clinic=None, patient=None, pulmonologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a pulmonology test with value, flag, criticality, cost, VAT and total. |
| **Generate Pulmonology Treatment Plan** | `clinic=None, patient=None, pulmonologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Pulmonology Procedure** | `clinic=None, patient=None, pulmonologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a pulmonology procedure with type, sedation, duration, cost, VAT and total. |
| **Generate Pulmonology Prescription** | `clinic=None, patient=None, pulmonologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a pulmonology prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Pulmonology Appointment** | `clinic=None, patient=None, pulmonologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Pulmonology Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pulmonology invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 207. Solar Cleaning — `SolarCleaningDataGenerator`

Solar cleaning companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/SolarCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Solar Cleaning Company    city=Riyadh
    ${quote}=    Generate Solar Cleaning Quote    panel_count=24
    ${job}=    Generate Solar Cleaning Job    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Solar Cleaning Services** | — | Returns supported solar cleaning service types. |
| **Get Solar Panel Types** | — | Returns supported solar panel types. |
| **Generate Solar Cleaning Company** | `name=None, city=None, status=None, overrides=None` | Generates a solar cleaning company with crews, services, equipment, certifications and pricing. |
| **Generate Solar Cleaning Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a solar technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Solar Cleaning Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a solar customer with property type, panel count, capacity, soiling and status. |
| **Generate Solar Cleaning Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a solar cleaning crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Solar Cleaning Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a solar inspection with issues, performance score, grade, fee, VAT and total. |
| **Generate Solar Cleaning Quote** | `company=None, customer=None, service_type=None, panel_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a solar cleaning quote with panel count, material, labor and access costs, discount, VAT and total. |
| **Generate Solar Cleaning Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a solar cleaning job with schedule, crew, cleaning agents, labor, VAT and total. |
| **Generate Solar Cleaning Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a solar cleaning warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Solar Cleaning Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a solar cleaning maintenance visit with labor, materials, VAT and total. |
| **Generate Solar Cleaning Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled solar cleaning invoice from quotes, jobs, inspections and maintenance visits. |

### 208. Bingo Halls — `BingoHallDataGenerator`

Bingo halls, callers, players, sessions, card purchases, ticket orders, food orders, memberships, prize payouts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BingoHallDataGenerator.py`

**Example:**

```robot
    ${hall}=    Generate Bingo Hall    city=Riyadh
    ${cards}=    Generate Bingo Card Purchase    cards_count=6
    ${session}=    Generate Bingo Session    tickets_sold=80
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Bingo Game Types** | — | Returns supported bingo game types. |
| **Get Bingo Prize Tiers** | — | Returns supported bingo prize tiers. |
| **Generate Bingo Hall** | `name=None, city=None, status=None, overrides=None` | Generates a bingo hall with seating, callers, games, prize shop, café and pricing. |
| **Generate Bingo Caller** | `hall=None, name=None, specialty=None, status=None, overrides=None` | Generates a bingo caller with specialty, certifications, experience, languages and rate. |
| **Generate Bingo Player** | `hall=None, name=None, player_type=None, status=None, overrides=None` | Generates a bingo player with type, preferences, balances, history and status. |
| **Generate Bingo Session** | `hall=None, caller=None, session_date=None, game_type=None, tickets_sold=None, status=None, overrides=None` | Generates a bingo session with ticket sales, prize pool, house share, VAT and total. |
| **Generate Bingo Card Purchase** | `hall=None, player=None, cards_count=None, purchase_date=None, discount_percent=None, status=None, overrides=None` | Generates a bingo card purchase with card count, discount, VAT and total. |
| **Generate Bingo Ticket Order** | `hall=None, player=None, session=None, tickets_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a bingo ticket order with ticket count, discount, VAT and total. |
| **Generate Bingo Food Order** | `hall=None, player=None, items_count=None, item_price=None, order_date=None, status=None, overrides=None` | Generates a bingo food order with items, service fee, VAT and total. |
| **Generate Bingo Membership** | `hall=None, player=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a bingo membership with tier, benefits, fees, discount, VAT and total. |
| **Generate Bingo Prize Payout** | `hall=None, player=None, session=None, prize_tier=None, prize_amount=None, payout_date=None, status=None, overrides=None` | Generates a prize payout with prize amount, tax, net payout and status. |
| **Generate Bingo Hall Invoice** | `hall=None, card_purchase=None, ticket_order=None, food_order=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled bingo-hall invoice from card purchases, ticket orders, food orders and memberships. |

### 209. Waffle Shops — `WaffleShopDataGenerator`

Waffle shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/WaffleShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Waffle Shop    city=Riyadh
    ${product}=    Generate Waffle Product    waffle_type=Belgian    toppings_count=4
    ${order}=    Generate Waffle Order    waffles_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Waffle Types** | — | Returns supported waffle types. |
| **Get Waffle Toppings** | — | Returns supported waffle toppings. |
| **Generate Waffle Shop** | `name=None, city=None, status=None, overrides=None` | Generates a waffle shop with irons, chefs, menu, services, toppings and pricing. |
| **Generate Waffle Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a waffle chef with specialty, certifications, experience, languages and status. |
| **Generate Waffle Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a waffle customer with type, contact, preferences, history and status. |
| **Generate Waffle Product** | `shop=None, name=None, waffle_type=None, toppings_count=None, price=None, overrides=None` | Generates a waffle product with type, toppings, price, cost, margin and calories. |
| **Generate Waffle Order** | `shop=None, product=None, customer=None, waffles_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a waffle order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Waffle Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a waffle delivery with distance, timing, fee, tip and status. |
| **Generate Waffle Combo** | `shop=None, product=None, name=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a waffle combo with drink, price, cost, margin, VAT and total. |
| **Generate Waffle Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Waffle Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a waffle quality check with temperature, defects, score, grade, passed and status. |
| **Generate Waffle Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled waffle-shop invoice from orders, deliveries, combos and catering orders. |

### 210. CleanTech Platforms — `CleanTechPlatformDataGenerator`

CleanTech platforms, consultants, customers, projects, carbon credits, subscriptions, audits, energy reports, training workshops and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/CleanTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate CleanTech Platform    city=Riyadh
    ${project}=    Generate CleanTech Project    capacity_kw=250
    ${credit}=    Generate Carbon Credit    credits_count=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get CleanTech Modules** | — | Returns supported cleantech platform modules. |
| **Get CleanTech Plans** | — | Returns supported cleantech platform subscription plans. |
| **Generate CleanTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a cleantech platform with modules, plans, features, integrations and status. |
| **Generate CleanTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a cleantech consultant with specialty, certifications, experience, languages and rate. |
| **Generate CleanTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a cleantech customer with company details, emissions, sustainability score and status. |
| **Generate CleanTech Project** | `platform=None, customer=None, project_type=None, capacity_kw=None, budget=None, reduction_tons=None, start_date=None, months=None, status=None, overrides=None` | Generates a cleantech project with capacity, emission reduction, budget, cost, VAT and total. |
| **Generate Carbon Credit** | `platform=None, project=None, customer=None, credits_count=None, price_per_credit=None, purchase_date=None, discount_percent=None, status=None, overrides=None` | Generates a carbon credit purchase with credits, price, discount, VAT and total. |
| **Generate CleanTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, users=None, start_date=None, status=None, overrides=None` | Generates a cleantech platform subscription with plan, users, discount, VAT and total. |
| **Generate CleanTech Audit** | `platform=None, customer=None, auditor=None, audit_date=None, status=None, overrides=None` | Generates a cleantech audit with issues, score, grade, pass status, fee, VAT and total. |
| **Generate CleanTech Energy Report** | `platform=None, customer=None, report_month=None, consumption_kwh=None, renewable_kwh=None, rate_per_kwh=None, status=None, overrides=None` | Generates an energy report with consumption, renewable share, grid usage, energy cost, savings, VAT and total. |
| **Generate CleanTech Training Workshop** | `platform=None, title=None, hours=None, price=None, seats=None, workshop_date=None, status=None, overrides=None` | Generates a cleantech training workshop with hours, price, cost, margin, VAT and total. |
| **Generate CleanTech Platform Invoice** | `platform=None, subscription=None, project=None, carbon_credit=None, audit=None, training_workshop=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cleantech invoice from subscriptions, projects, carbon credits, audits and workshops. |

### 211. Hockey Clubs — `HockeyClubDataGenerator`

Hockey clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, rink bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/HockeyClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Hockey Club    city=Riyadh
    ${game}=    Generate Hockey Game    goals_home=4    goals_away=2
    ${booking}=    Generate Hockey Rink Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Hockey Positions** | — | Returns supported hockey positions. |
| **Get Hockey Match Formats** | — | Returns supported hockey match formats. |
| **Generate Hockey Club** | `name=None, city=None, status=None, overrides=None` | Generates a hockey club with rinks, teams, players, coaches, facilities and pricing. |
| **Generate Hockey Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a hockey player with position, level, physical stats, scoring stats and contacts. |
| **Generate Hockey Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a hockey coach with specialty, certifications, experience, languages and rate. |
| **Generate Hockey Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a hockey team with division, roster size, coach, format and status. |
| **Generate Hockey Game** | `club=None, home_team=None, away_team=None, game_date=None, goals_home=None, goals_away=None, status=None, overrides=None` | Generates a hockey game with teams, goals, winner, margin and status. |
| **Generate Hockey Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a hockey tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Hockey Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Hockey Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Hockey Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a hockey membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Hockey Rink Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a rink booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Hockey Club Invoice** | `club=None, rink_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled hockey invoice from rink bookings, entries, training and memberships. |

### 212. Gastroenterology Clinics — `GastroenterologyClinicDataGenerator`

Gastroenterology clinics, gastroenterologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/GastroenterologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Gastroenterology Clinic    city=Riyadh
    ${patient}=    Generate Gastroenterology Patient    condition=GERD    severity_score=6
    ${plan}=    Generate Gastroenterology Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Gastroenterology Conditions** | — | Returns supported gastroenterology conditions. |
| **Get Gastroenterology Tests** | — | Returns supported gastroenterology tests. |
| **Generate Gastroenterology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a gastroenterology clinic with specialists, endoscopy suites, labs, services and fees. |
| **Generate Gastroenterologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a gastroenterologist with specialty, certifications, languages, experience and fee. |
| **Generate Gastroenterology Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity level, liver enzymes, GI symptoms and contacts. |
| **Generate Gastroenterology Consultation** | `clinic=None, patient=None, gastroenterologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Gastroenterology Test** | `clinic=None, patient=None, gastroenterologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a gastroenterology test with value, flag, criticality, cost, VAT and total. |
| **Generate Gastroenterology Treatment Plan** | `clinic=None, patient=None, gastroenterologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Gastroenterology Procedure** | `clinic=None, patient=None, gastroenterologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a gastroenterology procedure with type, sedation, duration, cost, VAT and total. |
| **Generate Gastroenterology Prescription** | `clinic=None, patient=None, gastroenterologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a gastroenterology prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Gastroenterology Appointment** | `clinic=None, patient=None, gastroenterologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Gastroenterology Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled gastroenterology invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 213. Carpet Cleaning — `CarpetCleaningDataGenerator`

Carpet cleaning companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/CarpetCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Carpet Cleaning Company    city=Riyadh
    ${quote}=    Generate Carpet Cleaning Quote    area_sqm=80
    ${job}=    Generate Carpet Cleaning Job    hours=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Carpet Cleaning Services** | — | Returns supported carpet cleaning service types. |
| **Get Carpet Fibers** | — | Returns supported carpet fiber types. |
| **Generate Carpet Cleaning Company** | `name=None, city=None, status=None, overrides=None` | Generates a carpet cleaning company with crews, services, machines, certifications and pricing. |
| **Generate Carpet Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a carpet technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Carpet Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a carpet customer with property type, address, room count, area, fiber and status. |
| **Generate Carpet Cleaning Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a carpet cleaning crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Carpet Cleaning Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a carpet inspection with issues, cleanliness score, grade, fee, VAT and total. |
| **Generate Carpet Cleaning Quote** | `company=None, customer=None, service_type=None, area_sqm=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a carpet cleaning quote with area, material, labor and treatment costs, discount, VAT and total. |
| **Generate Carpet Cleaning Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a carpet cleaning job with schedule, crew, chemicals, labor, VAT and total. |
| **Generate Carpet Cleaning Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a carpet cleaning warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Carpet Cleaning Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a carpet cleaning maintenance visit with labor, materials, VAT and total. |
| **Generate Carpet Cleaning Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled carpet cleaning invoice from quotes, jobs, inspections and maintenance visits. |

### 214. Beach Clubs — `BeachClubDataGenerator`

Beach clubs, lifeguards, guests, passes, cabana bookings, activity bookings, memberships, equipment rentals, food orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BeachClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Beach Club    city=Jeddah
    ${cabana}=    Generate Cabana Booking    hours=4    guests=5
    ${pass}=    Generate Beach Pass    pass_type=Family
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Beach Activities** | — | Returns supported beach club activities. |
| **Get Beach Pass Types** | — | Returns supported beach pass types. |
| **Generate Beach Club** | `name=None, city=None, status=None, overrides=None` | Generates a beach club with beach access, cabanas, loungers, activities, restaurant and pricing. |
| **Generate Beach Lifeguard** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a beach lifeguard with specialty, certifications, experience, languages and hourly rate. |
| **Generate Beach Guest** | `club=None, name=None, guest_type=None, status=None, overrides=None` | Generates a beach guest with type, contact, preferences, visit history and status. |
| **Generate Beach Pass** | `club=None, guest=None, pass_type=None, start_date=None, days=None, passes=None, discount_percent=None, status=None, overrides=None` | Generates a beach pass with type, dates, pass count, discount, VAT and total. |
| **Generate Cabana Booking** | `club=None, guest=None, cabana_type=None, booking_date=None, hours=None, guests=None, discount_percent=None, status=None, overrides=None` | Generates a cabana booking with type, hours, guests, discount, VAT and total. |
| **Generate Beach Activity Booking** | `club=None, guest=None, activity=None, activity_date=None, participants=None, unit_price=None, discount_percent=None, status=None, overrides=None` | Generates an activity booking with participants, unit price, discount, VAT and total. |
| **Generate Beach Membership** | `club=None, guest=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a beach membership with tier, benefits, fees, discount, VAT and total. |
| **Generate Beach Equipment Rental** | `club=None, guest=None, equipment=None, rental_date=None, hours=None, quantity=None, discount_percent=None, status=None, overrides=None` | Generates an equipment rental with hourly rate, hours, quantity, discount, VAT and total. |
| **Generate Beach Food Order** | `club=None, guest=None, items_count=None, item_price=None, order_date=None, status=None, overrides=None` | Generates a beach food order with items, service fee, VAT and total. |
| **Generate Beach Club Invoice** | `club=None, beach_pass=None, cabana_booking=None, activity_booking=None, membership=None, equipment_rental=None, food_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled beach club invoice from passes, cabanas, activities, memberships, rentals and food orders. |

### 215. Sushi Bars — `SushiBarDataGenerator`

Sushi bars, chefs, customers, products, orders, deliveries, platters, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/SushiBarDataGenerator.py`

**Example:**

```robot
    ${bar}=    Generate Sushi Bar    city=Riyadh
    ${product}=    Generate Sushi Product    fish_type=Salmon    style=Nigiri
    ${order}=    Generate Sushi Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Sushi Fish Types** | — | Returns supported sushi fish and filling types. |
| **Get Sushi Styles** | — | Returns supported sushi serving styles. |
| **Generate Sushi Bar** | `name=None, city=None, status=None, overrides=None` | Generates a sushi bar with chefs, counter, menu, services, fish suppliers and pricing. |
| **Generate Sushi Chef** | `bar=None, name=None, specialty=None, status=None, overrides=None` | Generates a sushi chef with specialty, certifications, experience, languages and status. |
| **Generate Sushi Customer** | `bar=None, name=None, customer_type=None, status=None, overrides=None` | Generates a sushi customer with type, contact, preferences, history and status. |
| **Generate Sushi Product** | `bar=None, name=None, fish_type=None, style=None, pieces=None, price=None, overrides=None` | Generates a sushi product with fish, style, piece count, price, cost, margin and calories. |
| **Generate Sushi Order** | `bar=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a sushi order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Sushi Delivery** | `bar=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a sushi delivery with distance, timing, fee, tip and status. |
| **Generate Sushi Platter** | `bar=None, name=None, pieces=None, price=None, platter_date=None, status=None, overrides=None` | Generates a sushi platter with piece count, price, cost, margin, VAT and total. |
| **Generate Sushi Catering Order** | `bar=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a sushi catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Sushi Quality Check** | `bar=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a sushi quality check with temperature, defects, score, grade, passed and status. |
| **Generate Sushi Bar Invoice** | `bar=None, order=None, delivery=None, platter=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled sushi-bar invoice from orders, deliveries, platters and catering orders. |

### 216. RetailTech Platforms — `RetailTechPlatformDataGenerator`

RetailTech platforms, consultants, customers, products, sale orders, subscriptions, store audits, stock counts, training workshops and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/RetailTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate RetailTech Platform    city=Riyadh
    ${product}=    Generate Retail Product    cost=40    price=80    stock=120
    ${order}=    Generate Retail Sale Order    quantity=5
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get RetailTech Modules** | — | Returns supported retail technology platform modules. |
| **Get RetailTech Plans** | — | Returns supported retail technology subscription plans. |
| **Generate RetailTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a retail-tech platform with modules, plans, features, integrations and status. |
| **Generate RetailTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a retail-tech consultant with specialty, certifications, experience, languages and rate. |
| **Generate RetailTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a retail customer with business details, store count, sales, loyalty and status. |
| **Generate Retail Product** | `platform=None, customer=None, name=None, category=None, cost=None, price=None, stock=None, overrides=None` | Generates a retail product with category, cost, price, margin, stock and reorder level. |
| **Generate Retail Sale Order** | `platform=None, customer=None, product=None, quantity=None, sale_date=None, discount_percent=None, status=None, overrides=None` | Generates a retail sale order with item quantity, discount, VAT and total. |
| **Generate RetailTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, stores=None, start_date=None, status=None, overrides=None` | Generates a retail-tech subscription with plan, stores, discount, VAT and total. |
| **Generate Retail Store Audit** | `platform=None, customer=None, auditor=None, audit_date=None, status=None, overrides=None` | Generates a retail store audit with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Retail Stock Count** | `platform=None, customer=None, product=None, count_date=None, system_qty=None, counted_qty=None, status=None, overrides=None` | Generates a stock count with system and counted quantities, variance, variance value and status. |
| **Generate Retail Training Workshop** | `platform=None, title=None, hours=None, price=None, seats=None, workshop_date=None, status=None, overrides=None` | Generates a retail training workshop with hours, price, cost, margin, VAT and total. |
| **Generate RetailTech Platform Invoice** | `platform=None, subscription=None, sale_order=None, audit=None, training_workshop=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled retail-tech invoice from subscriptions, sale orders, audits and workshops. |

### 217. Curling Clubs — `CurlingClubDataGenerator`

Curling clubs, curlers, coaches, teams, games, bonspiels, entries, training sessions, memberships, sheet bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/CurlingClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Curling Club    city=Riyadh
    ${game}=    Generate Curling Game    points_home=6    points_away=4
    ${booking}=    Generate Curling Sheet Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Curling Positions** | — | Returns supported curling positions. |
| **Get Curling Match Formats** | — | Returns supported curling match formats. |
| **Generate Curling Club** | `name=None, city=None, status=None, overrides=None` | Generates a curling club with sheets, teams, curlers, coaches, facilities and pricing. |
| **Generate Curling Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a curler with position, level, delivery hand, stats and contacts. |
| **Generate Curling Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a curling coach with specialty, certifications, experience, languages and rate. |
| **Generate Curling Team** | `club=None, coach=None, name=None, format=None, players_count=None, status=None, overrides=None` | Generates a curling team with format, coach, roster size, wins and status. |
| **Generate Curling Game** | `club=None, home_team=None, away_team=None, game_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a curling game with teams, points, winner, margin and status. |
| **Generate Curling Bonspiel** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a bonspiel/tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Curling Bonspiel Entry** | `club=None, bonspiel=None, team=None, entry_date=None, status=None, overrides=None` | Generates a bonspiel entry with seed, fee, payment state and status. |
| **Generate Curling Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Curling Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a curling membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Curling Sheet Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates an ice sheet booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Curling Club Invoice** | `club=None, sheet_booking=None, bonspiel_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled curling invoice from sheet bookings, entries, training and memberships. |

### 218. Hematology Clinics — `HematologyClinicDataGenerator`

Hematology clinics, hematologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/HematologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Hematology Clinic    city=Riyadh
    ${patient}=    Generate Hematology Patient    condition=Anemia    severity_score=6
    ${plan}=    Generate Hematology Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Hematology Conditions** | — | Returns supported hematology conditions. |
| **Get Hematology Tests** | — | Returns supported hematology tests. |
| **Generate Hematology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a hematology clinic with specialists, labs, infusion chairs, services and fees. |
| **Generate Hematologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a hematologist with specialty, certifications, languages, experience and fee. |
| **Generate Hematology Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity level, blood counts, symptoms and contacts. |
| **Generate Hematology Consultation** | `clinic=None, patient=None, hematologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Hematology Test** | `clinic=None, patient=None, hematologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a hematology test with value, flag, criticality, cost, VAT and total. |
| **Generate Hematology Treatment Plan** | `clinic=None, patient=None, hematologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Hematology Procedure** | `clinic=None, patient=None, hematologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a hematology procedure with type, sedation, duration, cost, VAT and total. |
| **Generate Hematology Prescription** | `clinic=None, patient=None, hematologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a hematology prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Hematology Appointment** | `clinic=None, patient=None, hematologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Hematology Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled hematology invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 219. Mattress Cleaning — `MattressCleaningDataGenerator`

Mattress cleaning companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/MattressCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Mattress Cleaning Company    city=Riyadh
    ${quote}=    Generate Mattress Cleaning Quote    mattress_count=2
    ${job}=    Generate Mattress Cleaning Job    hours=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Mattress Cleaning Services** | — | Returns supported mattress cleaning service types. |
| **Get Mattress Sizes** | — | Returns supported mattress sizes. |
| **Generate Mattress Cleaning Company** | `name=None, city=None, status=None, overrides=None` | Generates a mattress cleaning company with crews, services, machines, certifications and pricing. |
| **Generate Mattress Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a mattress technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Mattress Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a mattress customer with property type, address, mattress count, sizes and status. |
| **Generate Mattress Cleaning Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a mattress cleaning crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Mattress Cleaning Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a mattress inspection with issues, cleanliness score, grade, fee, VAT and total. |
| **Generate Mattress Cleaning Quote** | `company=None, customer=None, service_type=None, mattress_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a mattress cleaning quote with mattress count, material, labor and treatment costs, discount, VAT and total. |
| **Generate Mattress Cleaning Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a mattress cleaning job with schedule, crew, chemicals, labor, VAT and total. |
| **Generate Mattress Cleaning Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a mattress cleaning warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Mattress Cleaning Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a mattress cleaning maintenance visit with labor, materials, VAT and total. |
| **Generate Mattress Cleaning Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled mattress cleaning invoice from quotes, jobs, inspections and maintenance visits. |

### 220. Farm Parks — `FarmParkDataGenerator`

Farm parks, guides, visitors, ticket orders, activity bookings, memberships, pony rides, workshops, food orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/FarmParkDataGenerator.py`

**Example:**

```robot
    ${park}=    Generate Farm Park    city=Riyadh
    ${ticket}=    Generate Farm Ticket Order    ticket_type=Family
    ${ride}=    Generate Pony Ride Booking    riders=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Farm Park Activities** | — | Returns supported farm park activities. |
| **Get Farm Park Ticket Types** | — | Returns supported farm park ticket types. |
| **Generate Farm Park** | `name=None, city=None, status=None, overrides=None` | Generates a farm park with animals, activities, guides, cafe, market and pricing. |
| **Generate Farm Guide** | `park=None, name=None, specialty=None, status=None, overrides=None` | Generates a farm guide with specialty, certifications, experience, languages and rate. |
| **Generate Farm Visitor** | `park=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a farm visitor with type, contact, preferences, visit history and status. |
| **Generate Farm Ticket Order** | `park=None, visitor=None, ticket_type=None, visit_date=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a farm ticket order with ticket type, visitors, discount, VAT and total. |
| **Generate Farm Activity Booking** | `park=None, visitor=None, guide=None, activity=None, activity_date=None, participants=None, unit_price=None, discount_percent=None, status=None, overrides=None` | Generates an activity booking with participants, unit price, discount, VAT and total. |
| **Generate Farm Membership** | `park=None, visitor=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a farm membership with tier, benefits, fees, discount, VAT and total. |
| **Generate Pony Ride Booking** | `park=None, visitor=None, ride_date=None, riders=None, duration_minutes=None, discount_percent=None, status=None, overrides=None` | Generates a pony ride booking with riders, duration, discount, VAT and total. |
| **Generate Farm Workshop** | `park=None, guide=None, title=None, workshop_date=None, participants=None, unit_price=None, discount_percent=None, status=None, overrides=None` | Generates a farm workshop with participants, unit price, discount, VAT and total. |
| **Generate Farm Food Order** | `park=None, visitor=None, items_count=None, item_price=None, order_date=None, status=None, overrides=None` | Generates a farm food order with items, service fee, VAT and total. |
| **Generate Farm Park Invoice** | `park=None, ticket_order=None, activity_booking=None, membership=None, pony_ride=None, workshop=None, food_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled farm park invoice from tickets, activities, memberships, pony rides, workshops and food orders. |

### 221. Ramen Shops — `RamenShopDataGenerator`

Ramen shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/RamenShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Ramen Shop    city=Riyadh
    ${product}=    Generate Ramen Product    broth_type=Tonkotsu    noodle_type=Thin
    ${order}=    Generate Ramen Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ramen Broth Types** | — | Returns supported ramen broth types. |
| **Get Ramen Noodle Types** | — | Returns supported ramen noodle types. |
| **Generate Ramen Shop** | `name=None, city=None, status=None, overrides=None` | Generates a ramen shop with chefs, counter, menu, services, broth kettles and pricing. |
| **Generate Ramen Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a ramen chef with specialty, certifications, experience, languages and status. |
| **Generate Ramen Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a ramen customer with type, contact, preferences, history and status. |
| **Generate Ramen Product** | `shop=None, name=None, broth_type=None, noodle_type=None, toppings_count=None, price=None, overrides=None` | Generates a ramen product with broth, noodles, toppings, price, cost, margin and calories. |
| **Generate Ramen Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a ramen order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Ramen Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a ramen delivery with distance, timing, fee, tip and status. |
| **Generate Ramen Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a ramen combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Ramen Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a ramen catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Ramen Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a ramen quality check with broth temperature, defects, score, grade, passed and status. |
| **Generate Ramen Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled ramen-shop invoice from orders, deliveries, combos and catering orders. |

### 222. LegalTech Platforms — `LegalTechPlatformDataGenerator`

LegalTech platforms, consultants, customers, legal cases, contract reviews, time entries, subscriptions, compliance audits, training workshops and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/LegalTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate LegalTech Platform    city=Riyadh
    ${case}=    Generate Legal Case    case_type=Litigation
    ${review}=    Generate Contract Review    pages=25
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get LegalTech Modules** | — | Returns supported legal technology platform modules. |
| **Get LegalTech Plans** | — | Returns supported legal technology subscription plans. |
| **Generate LegalTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a legal-tech platform with modules, plans, features, integrations and status. |
| **Generate LegalTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a legal-tech consultant with specialty, certifications, experience, languages and rate. |
| **Generate LegalTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a legal customer with firm details, size, practice area, users and status. |
| **Generate Legal Case** | `platform=None, customer=None, case_type=None, case_title=None, opened_date=None, months=None, budget=None, priority=None, status=None, overrides=None` | Generates a legal case with type, client, dates, budget, billable target and status. |
| **Generate Contract Review** | `platform=None, customer=None, contract_name=None, reviewer=None, review_date=None, pages=None, rate_per_page=None, discount_percent=None, status=None, overrides=None` | Generates a contract review with pages, rate, discount, VAT and total. |
| **Generate Legal Time Entry** | `platform=None, customer=None, legal_case=None, lawyer=None, entry_date=None, hours=None, hourly_rate=None, discount_percent=None, status=None, overrides=None` | Generates a billable time entry with hours, hourly rate, discount, VAT and total. |
| **Generate LegalTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, users=None, start_date=None, status=None, overrides=None` | Generates a legal-tech subscription with plan, users, discount, VAT and total. |
| **Generate Legal Compliance Audit** | `platform=None, customer=None, auditor=None, audit_date=None, status=None, overrides=None` | Generates a legal compliance audit with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Legal Training Workshop** | `platform=None, title=None, hours=None, price=None, seats=None, workshop_date=None, status=None, overrides=None` | Generates a legal training workshop with hours, price, cost, margin, seats and status. |
| **Generate LegalTech Platform Invoice** | `platform=None, subscription=None, contract_review=None, time_entry=None, compliance_audit=None, training_workshop=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled legal-tech invoice from subscriptions, contract reviews, time entries, audits and workshops. |

### 223. Pickleball Clubs — `PickleballClubDataGenerator`

Pickleball clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, court bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/PickleballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Pickleball Club    city=Riyadh
    ${game}=    Generate Pickleball Game    points_home=11    points_away=7
    ${booking}=    Generate Pickleball Court Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pickleball Positions** | — | Returns supported pickleball positions and roles. |
| **Get Pickleball Match Formats** | — | Returns supported pickleball match formats. |
| **Generate Pickleball Club** | `name=None, city=None, status=None, overrides=None` | Generates a pickleball club with courts, teams, players, coaches, facilities and pricing. |
| **Generate Pickleball Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a pickleball player with role, level, DUPR rating, stats and contacts. |
| **Generate Pickleball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a pickleball coach with specialty, certifications, experience, languages and rate. |
| **Generate Pickleball Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a pickleball team with division, roster size, coach, format and status. |
| **Generate Pickleball Game** | `club=None, home_team=None, away_team=None, game_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a pickleball game with teams, points, winner, margin and status. |
| **Generate Pickleball Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a pickleball tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Pickleball Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Pickleball Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Pickleball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a pickleball membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Pickleball Court Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Pickleball Club Invoice** | `club=None, court_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pickleball invoice from court bookings, entries, training and memberships. |

### 224. Neurosurgery Clinics — `NeurosurgeryClinicDataGenerator`

Neurosurgery clinics, neurosurgeons, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/NeurosurgeryClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Neurosurgery Clinic    city=Riyadh
    ${patient}=    Generate Neurosurgery Patient    condition=Brain Tumor    severity_score=7
    ${plan}=    Generate Neurosurgery Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Neurosurgery Conditions** | — | Returns supported neurosurgery conditions. |
| **Get Neurosurgery Tests** | — | Returns supported neurosurgery tests. |
| **Generate Neurosurgery Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a neurosurgery clinic with specialists, operating rooms, ICU, imaging, services and fees. |
| **Generate Neurosurgeon** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a neurosurgeon with specialty, certifications, languages, experience and fee. |
| **Generate Neurosurgery Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity level, neuro observations, imaging findings and contacts. |
| **Generate Neurosurgery Consultation** | `clinic=None, patient=None, neurosurgeon=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Neurosurgery Test** | `clinic=None, patient=None, neurosurgeon=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a neurosurgery test with value, flag, criticality, cost, VAT and total. |
| **Generate Neurosurgery Treatment Plan** | `clinic=None, patient=None, neurosurgeon=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Neurosurgery Procedure** | `clinic=None, patient=None, neurosurgeon=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a neurosurgery procedure with type, anesthesia, duration, cost, VAT and total. |
| **Generate Neurosurgery Prescription** | `clinic=None, patient=None, neurosurgeon=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a neurosurgery prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Neurosurgery Appointment** | `clinic=None, patient=None, neurosurgeon=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Neurosurgery Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled neurosurgery invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 225. Duct Cleaning — `DuctCleaningDataGenerator`

Duct cleaning companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/DuctCleaningDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Duct Cleaning Company    city=Riyadh
    ${quote}=    Generate Duct Cleaning Quote    vents_count=12
    ${job}=    Generate Duct Cleaning Job    hours=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Duct Cleaning Services** | — | Returns supported duct cleaning service types. |
| **Get Duct System Types** | — | Returns supported duct/HVAC system types. |
| **Generate Duct Cleaning Company** | `name=None, city=None, status=None, overrides=None` | Generates a duct cleaning company with crews, services, machines, certifications and pricing. |
| **Generate Duct Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a duct technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Duct Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a duct customer with property type, address, vent count, system type and status. |
| **Generate Duct Cleaning Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a duct cleaning crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Duct Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a duct inspection with issues, air quality score, grade, fee, VAT and total. |
| **Generate Duct Cleaning Quote** | `company=None, customer=None, service_type=None, vents_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a duct cleaning quote with vent count, material, labor and treatment costs, discount, VAT and total. |
| **Generate Duct Cleaning Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a duct cleaning job with schedule, crew, chemicals, labor, VAT and total. |
| **Generate Duct Cleaning Warranty** | `company=None, quote=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a duct cleaning warranty with coverage, exclusions, dates, inspection and claim state. |
| **Generate Duct Cleaning Maintenance Visit** | `company=None, job=None, quote=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a duct cleaning maintenance visit with labor, materials, VAT and total. |
| **Generate Duct Cleaning Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled duct cleaning invoice from quotes, jobs, inspections and maintenance visits. |

### 226. Corn Mazes — `CornMazeDataGenerator`

Corn mazes, guides, visitors, ticket orders, attraction bookings, memberships, pumpkin picking, school trips, food orders and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/CornMazeDataGenerator.py`

**Example:**

```robot
    ${maze}=    Generate Corn Maze    city=Riyadh
    ${ticket}=    Generate Corn Maze Ticket Order    ticket_type=Family
    ${booking}=    Generate Corn Maze Attraction Booking    participants=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Corn Maze Attractions** | — | Returns supported corn maze attractions. |
| **Get Corn Maze Ticket Types** | — | Returns supported corn maze ticket types. |
| **Generate Corn Maze** | `name=None, city=None, status=None, overrides=None` | Generates a corn maze venue with acreage, attractions, guides, shop, café and pricing. |
| **Generate Corn Maze Guide** | `maze=None, name=None, specialty=None, status=None, overrides=None` | Generates a corn maze guide with specialty, certifications, experience, languages and rate. |
| **Generate Corn Maze Visitor** | `maze=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a corn maze visitor with type, preferences, visit history and status. |
| **Generate Corn Maze Ticket Order** | `maze=None, visitor=None, ticket_type=None, visit_date=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a ticket order with ticket type, visitors, discount, VAT and total. |
| **Generate Corn Maze Attraction Booking** | `maze=None, visitor=None, guide=None, attraction=None, attraction_date=None, participants=None, unit_price=None, discount_percent=None, status=None, overrides=None` | Generates an attraction booking with participants, unit price, discount, VAT and total. |
| **Generate Corn Maze Membership** | `maze=None, visitor=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a corn maze membership with tier, benefits, fees, discount, VAT and total. |
| **Generate Corn Maze Pumpkin Picking** | `maze=None, visitor=None, visit_date=None, pumpkins=None, weight_kg=None, discount_percent=None, status=None, overrides=None` | Generates a pumpkin picking booking with pumpkins, total weight, price per kg, discount, VAT and total. |
| **Generate Corn Maze School Trip** | `maze=None, guide=None, school_name=None, visit_date=None, students=None, program=None, discount_percent=None, status=None, overrides=None` | Generates a school trip with students, teachers, program, discount, VAT and total. |
| **Generate Corn Maze Food Order** | `maze=None, visitor=None, items_count=None, item_price=None, order_date=None, status=None, overrides=None` | Generates a food order with items, service fee, VAT and total. |
| **Generate Corn Maze Invoice** | `maze=None, ticket_order=None, attraction_booking=None, membership=None, pumpkin_picking=None, school_trip=None, food_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled corn maze invoice from tickets, attractions, memberships, pumpkin picking, school trips and food orders. |

### 227. Taco Shops — `TacoShopDataGenerator`

Taco shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/TacoShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Taco Shop    city=Riyadh
    ${product}=    Generate Taco Product    taco_type=Beef    salsa=Medium
    ${order}=    Generate Taco Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Taco Types** | — | Returns supported taco types. |
| **Get Taco Salsas** | — | Returns supported taco salsas. |
| **Generate Taco Shop** | `name=None, city=None, status=None, overrides=None` | Generates a taco shop with grills, chefs, menu, services, salsas and pricing. |
| **Generate Taco Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a taco chef with specialty, certifications, experience, languages and status. |
| **Generate Taco Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a taco customer with type, contact, preferences, history and status. |
| **Generate Taco Product** | `shop=None, name=None, taco_type=None, salsa=None, toppings_count=None, price=None, overrides=None` | Generates a taco product with type, salsa, toppings, price, cost, margin and calories. |
| **Generate Taco Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a taco order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Taco Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a taco delivery with distance, timing, fee, tip and status. |
| **Generate Taco Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a taco combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Taco Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a taco catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Taco Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a taco quality check with temperature, defects, score, grade, passed and status. |
| **Generate Taco Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled taco-shop invoice from orders, deliveries, combos and catering orders. |

### 228. PropTech Platforms — `PropTechPlatformDataGenerator`

PropTech platforms, consultants, customers, properties, leases, maintenance requests, rent invoices, subscriptions, inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/PropTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate PropTech Platform    city=Riyadh
    ${property}=    Generate Property    units=20    rent_per_unit=3500
    ${lease}=    Generate Lease    months=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get PropTech Modules** | — | Returns supported property technology platform modules. |
| **Get PropTech Plans** | — | Returns supported property technology subscription plans. |
| **Generate PropTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a prop-tech platform with modules, plans, features, integrations and status. |
| **Generate PropTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a prop-tech consultant with specialty, certifications, experience, languages and rate. |
| **Generate PropTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a property-management customer with business details, portfolio size, units and status. |
| **Generate Property** | `platform=None, customer=None, property_type=None, name=None, city=None, units=None, rent_per_unit=None, occupied_units=None, status=None, overrides=None` | Generates a property with units, rent, occupancy, gross monthly rent and status. |
| **Generate Lease** | `platform=None, property=None, tenant_name=None, start_date=None, months=None, monthly_rent=None, deposit_months=None, status=None, overrides=None` | Generates a lease with dates, monthly rent, deposit, total lease value and status. |
| **Generate PropTech Maintenance Request** | `platform=None, property=None, tenant_name=None, title=None, reported_date=None, priority=None, cost_estimate=None, status=None, overrides=None` | Generates a maintenance request with priority, assigned vendor, cost, VAT and total. |
| **Generate PropTech Rent Invoice** | `platform=None, lease=None, billing_month=None, discount_percent=None, status=None, overrides=None` | Generates a rent invoice with billing month, monthly rent, discount, VAT and total. |
| **Generate PropTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, units=None, start_date=None, status=None, overrides=None` | Generates a prop-tech subscription with plan, units, discount, VAT and total. |
| **Generate Property Inspection** | `platform=None, property=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a property inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate PropTech Platform Invoice** | `platform=None, subscription=None, rent_invoice=None, maintenance_request=None, property_inspection=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled prop-tech invoice from subscriptions, rent invoices, maintenance requests and inspections. |

### 229. Dodgeball Clubs — `DodgeballClubDataGenerator`

Dodgeball clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, court bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/DodgeballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Dodgeball Club    city=Riyadh
    ${game}=    Generate Dodgeball Game    points_home=7    points_away=4
    ${booking}=    Generate Dodgeball Court Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Dodgeball Positions** | — | Returns supported dodgeball positions. |
| **Get Dodgeball Match Formats** | — | Returns supported dodgeball match formats. |
| **Generate Dodgeball Club** | `name=None, city=None, status=None, overrides=None` | Generates a dodgeball club with courts, teams, players, coaches, facilities and pricing. |
| **Generate Dodgeball Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a dodgeball player with position, level, throwing accuracy, dodges and contacts. |
| **Generate Dodgeball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a dodgeball coach with specialty, certifications, experience, languages and rate. |
| **Generate Dodgeball Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a dodgeball team with division, roster size, coach, format and status. |
| **Generate Dodgeball Game** | `club=None, home_team=None, away_team=None, game_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a dodgeball game with teams, points, winner, margin and status. |
| **Generate Dodgeball Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, status=None, overrides=None` | Generates a dodgeball tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Dodgeball Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Dodgeball Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Dodgeball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a dodgeball membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Dodgeball Court Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Dodgeball Club Invoice** | `club=None, court_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled dodgeball invoice from court bookings, entries, training and memberships. |

### 230. Infectious Disease Clinics — `InfectiousDiseaseClinicDataGenerator`

Infectious disease clinics, specialists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/InfectiousDiseaseClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Infectious Disease Clinic    city=Riyadh
    ${patient}=    Generate Infectious Disease Patient    condition=Influenza    severity_score=6
    ${plan}=    Generate Infectious Disease Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Infectious Disease Conditions** | — | Returns supported infectious disease conditions. |
| **Get Infectious Disease Tests** | — | Returns supported infectious disease tests. |
| **Generate Infectious Disease Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an infectious disease clinic with specialists, isolation rooms, labs, services and fees. |
| **Generate Infectious Disease Specialist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an infectious disease specialist with specialty, certifications, languages, experience and fee. |
| **Generate Infectious Disease Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with condition, severity level, temperature, isolation flag and contacts. |
| **Generate Infectious Disease Consultation** | `clinic=None, patient=None, specialist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Infectious Disease Test** | `clinic=None, patient=None, specialist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates an infectious disease test with value, flag, criticality, cost, VAT and total. |
| **Generate Infectious Disease Treatment Plan** | `clinic=None, patient=None, specialist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Infectious Disease Procedure** | `clinic=None, patient=None, specialist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates an infectious disease procedure with type, isolation, duration, cost, VAT and total. |
| **Generate Infectious Disease Prescription** | `clinic=None, patient=None, specialist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates an infectious disease prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Infectious Disease Appointment** | `clinic=None, patient=None, specialist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Infectious Disease Clinic Invoice** | `clinic=None, consultation=None, test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled infectious disease invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 231. Air Quality Testing — `AirQualityTestingDataGenerator`

Air quality testing companies, technicians, customers, crews, inspections, quotes, testing jobs, lab samples, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/AirQualityTestingDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Air Quality Company    city=Riyadh
    ${quote}=    Generate Air Quality Quote    rooms_count=6
    ${sample}=    Generate Air Quality Sample    sample_type=Dust
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Air Quality Services** | — | Returns supported air quality testing service types. |
| **Get Air Quality Sample Types** | — | Returns supported air quality sample types. |
| **Generate Air Quality Company** | `name=None, city=None, status=None, overrides=None` | Generates an air quality company with crews, services, lab equipment, certifications and pricing. |
| **Generate Air Quality Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates an air quality technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Air Quality Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates an air quality customer with property type, rooms, occupants, concerns and status. |
| **Generate Air Quality Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates an air quality crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Air Quality Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates an air inspection with issues, air quality score, grade, fee, VAT and total. |
| **Generate Air Quality Quote** | `company=None, customer=None, service_type=None, rooms_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates an air quality quote with rooms, sampling, material, labor and lab costs, discount, VAT and total. |
| **Generate Air Quality Testing Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates an air quality testing job with schedule, crew, materials, labor, lab fees, VAT and total. |
| **Generate Air Quality Sample** | `company=None, job=None, technician=None, sample_type=None, sample_date=None, location=None, status=None, overrides=None` | Generates an air quality lab sample with type, location, result, flag, cost, VAT and total. |
| **Generate Air Quality Maintenance Visit** | `company=None, job=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates an air quality maintenance visit with labor, materials, VAT and total. |
| **Generate Air Quality Invoice** | `company=None, quote=None, job=None, samples=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled air quality invoice from quotes, jobs, lab samples and maintenance visits. |

### 232. Nature Reserves — `NatureReserveDataGenerator`

Nature reserves, rangers, visitors, tours, memberships, camping permits, guided hikes, school programs, wildlife sightings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/NatureReserveDataGenerator.py`

**Example:**

```robot
    ${reserve}=    Generate Nature Reserve    city=AlUla
    ${tour}=    Generate Nature Reserve Tour    participants=4
    ${permit}=    Generate Nature Reserve Camping Permit    nights=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Nature Reserve Habitats** | — | Returns supported nature reserve habitats. |
| **Get Nature Reserve Programs** | — | Returns supported nature reserve programs. |
| **Generate Nature Reserve** | `name=None, city=None, status=None, overrides=None` | Generates a nature reserve with area, habitats, wildlife, rangers, facilities and pricing. |
| **Generate Nature Reserve Ranger** | `reserve=None, name=None, specialty=None, status=None, overrides=None` | Generates a nature reserve ranger with specialty, certifications, experience, languages and rate. |
| **Generate Nature Reserve Visitor** | `reserve=None, name=None, visitor_type=None, status=None, overrides=None` | Generates a nature reserve visitor with type, preferences, visit history and status. |
| **Generate Nature Reserve Tour** | `reserve=None, visitor=None, ranger=None, program=None, tour_date=None, participants=None, price_per_person=None, discount_percent=None, status=None, overrides=None` | Generates a nature reserve tour with participants, price, discount, VAT and total. |
| **Generate Nature Reserve Membership** | `reserve=None, visitor=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a nature reserve membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Nature Reserve Camping Permit** | `reserve=None, visitor=None, ranger=None, start_date=None, nights=None, tents=None, price_per_night=None, discount_percent=None, status=None, overrides=None` | Generates a camping permit with nights, tents, discount, VAT and total. |
| **Generate Nature Reserve Guided Hike** | `reserve=None, visitor=None, ranger=None, trail=None, start_date=None, duration_hours=None, participants=None, difficulty=None, discount_percent=None, status=None, overrides=None` | Generates a guided hike with trail, duration, participants, discount, VAT and total. |
| **Generate Nature Reserve School Program** | `reserve=None, visitor=None, ranger=None, school_name=None, program=None, visit_date=None, students=None, price_per_student=None, discount_percent=None, status=None, overrides=None` | Generates a school program visit with students, teachers, discount, VAT and total. |
| **Generate Nature Reserve Wildlife Sighting** | `reserve=None, ranger=None, species=None, sighting_date=None, location=None, status=None, overrides=None` | Generates a wildlife sighting with species, count, habitat, location, conservation status and status. |
| **Generate Nature Reserve Invoice** | `reserve=None, tour=None, membership=None, camping_permit=None, guided_hike=None, school_program=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled nature reserve invoice from tours, memberships, camping permits, hikes and school programs. |

### 233. Dim Sum Restaurants — `DimSumDataGenerator`

Dim sum restaurants, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/DimSumDataGenerator.py`

**Example:**

```robot
    ${restaurant}=    Generate Dim Sum Restaurant    city=Riyadh
    ${product}=    Generate Dim Sum Product    dim_sum_type=Har Gow
    ${order}=    Generate Dim Sum Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Dim Sum Types** | — | Returns supported dim sum types. |
| **Get Dim Sum Teas** | — | Returns supported dim sum teas. |
| **Generate Dim Sum Restaurant** | `name=None, city=None, status=None, overrides=None` | Generates a dim sum restaurant with dining rooms, chefs, teas, menu, services and pricing. |
| **Generate Dim Sum Chef** | `restaurant=None, name=None, specialty=None, status=None, overrides=None` | Generates a dim sum chef with specialty, certifications, experience, languages and status. |
| **Generate Dim Sum Customer** | `restaurant=None, name=None, customer_type=None, status=None, overrides=None` | Generates a dim sum customer with type, contact, preferences, history and status. |
| **Generate Dim Sum Product** | `restaurant=None, name=None, dim_sum_type=None, price=None, overrides=None` | Generates a dim sum product with type, pieces, price, cost, margin and calories. |
| **Generate Dim Sum Order** | `restaurant=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a dim sum order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Dim Sum Delivery** | `restaurant=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a dim sum delivery with distance, timing, fee, tip and status. |
| **Generate Dim Sum Combo** | `restaurant=None, product=None, name=None, tea=None, side=None, price=None, combo_date=None, status=None, overrides=None` | Generates a dim sum combo with tea, side, price, cost, margin, VAT and total. |
| **Generate Dim Sum Catering Order** | `restaurant=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a dim sum catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Dim Sum Quality Check** | `restaurant=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a dim sum quality check with temperature, defects, score, grade, passed and status. |
| **Generate Dim Sum Restaurant Invoice** | `restaurant=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled dim sum invoice from orders, deliveries, combos and catering orders. |

### 234. Martech Platforms — `MartechPlatformDataGenerator`

Martech platforms, consultants, customers, campaigns, leads, landing pages, subscriptions, campaign reports, marketing audits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/MartechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate Martech Platform    city=Riyadh
    ${campaign}=    Generate Martech Campaign    budget=25000    channel=Email
    ${lead}=    Generate Martech Lead    campaign=${campaign}
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Martech Modules** | — | Returns supported marketing technology platform modules. |
| **Get Martech Plans** | — | Returns supported marketing technology subscription plans. |
| **Generate Martech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a martech platform with modules, plans, features, integrations and status. |
| **Generate Martech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a martech consultant with specialty, certifications, experience, languages and rate. |
| **Generate Martech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a marketing technology customer with business details, contacts, channels, spend and status. |
| **Generate Martech Campaign** | `platform=None, customer=None, name=None, channel=None, budget=None, start_date=None, duration_days=None, status=None, overrides=None` | Generates a marketing campaign with channel, budget, dates, spend, conversions, revenue and ROAS. |
| **Generate Martech Lead** | `platform=None, campaign=None, name=None, channel=None, stage=None, valuation=None, status=None, overrides=None` | Generates a marketing lead with source, score, grade, valuation, stage and status. |
| **Generate Martech Landing Page** | `platform=None, campaign=None, name=None, slug=None, visitors=None, conversions=None, status=None, overrides=None` | Generates a landing page with visits, conversions, conversion rate, bounce rate and status. |
| **Generate Martech Subscription** | `platform=None, customer_name=None, plan=None, months=None, contacts=None, start_date=None, status=None, overrides=None` | Generates a martech subscription with plan, contacts, discount, VAT and total. |
| **Generate Martech Campaign Report** | `platform=None, campaign=None, report_date=None, status=None, overrides=None` | Generates a campaign report with spend, leads, conversions, ROI, grade, pass status and status. |
| **Generate Martech Marketing Audit** | `platform=None, customer=None, consultant=None, audit_date=None, focus_area=None, status=None, overrides=None` | Generates a marketing audit with issues, score, grade, findings, fee, VAT and total. |
| **Generate Martech Platform Invoice** | `platform=None, subscription=None, campaign=None, landing_page=None, marketing_audit=None, campaign_report=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled martech invoice from subscriptions, campaigns, landing pages, audits and reports. |

### 235. Disc Golf Clubs — `DiscGolfClubDataGenerator`

Disc golf clubs, players, coaches, courses, rounds, tournaments, entries, training sessions, memberships, equipment rentals and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/DiscGolfClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Disc Golf Club    city=Riyadh
    ${round}=    Generate Disc Golf Round    holes=18    par=54    strokes=58
    ${booking}=    Generate Disc Golf Equipment Rental    discs_count=5    days=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Disc Golf Disc Types** | — | Returns supported disc golf disc types. |
| **Get Disc Golf Formats** | — | Returns supported disc golf round formats. |
| **Generate Disc Golf Club** | `name=None, city=None, status=None, overrides=None` | Generates a disc golf club with courses, players, coaches, amenities and pricing. |
| **Generate Disc Golf Player** | `club=None, name=None, level=None, dominant_hand=None, status=None, overrides=None` | Generates a disc golf player with level, rating, win percentage, equipment and contacts. |
| **Generate Disc Golf Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a disc golf coach with specialty, certifications, experience, languages and rate. |
| **Generate Disc Golf Course** | `club=None, name=None, holes=None, par=None, length_m=None, difficulty=None, status=None, overrides=None` | Generates a disc golf course with holes, par, length, difficulty and status. |
| **Generate Disc Golf Round** | `club=None, player=None, course=None, round_date=None, holes=None, par=None, strokes=None, status=None, overrides=None` | Generates a disc golf round with holes, par, strokes, score to par, birdies and status. |
| **Generate Disc Golf Tournament** | `club=None, name=None, format=None, start_date=None, days=None, players=None, entry_fee=None, status=None, overrides=None` | Generates a disc golf tournament with dates, players, entry fees, prize pool and status. |
| **Generate Disc Golf Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Disc Golf Training Session** | `club=None, coach=None, player=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, player, duration, attendees, cost, VAT and total. |
| **Generate Disc Golf Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a disc golf membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Disc Golf Equipment Rental** | `club=None, player=None, rental_date=None, discs_count=None, days=None, price_per_disc_per_day=None, discount_percent=None, status=None, overrides=None` | Generates a disc golf equipment rental with discs, days, rate, discount, VAT and total. |
| **Generate Disc Golf Club Invoice** | `club=None, equipment_rental=None, tournament_entry=None, training_session=None, membership=None, round_record=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled disc golf invoice from rentals, entries, training, memberships and rounds. |

### 236. Ophthalmology Clinics — `OphthalmologyClinicDataGenerator`

Ophthalmology clinics, ophthalmologists, patients, consultations, eye tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/OphthalmologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Ophthalmology Clinic    city=Riyadh
    ${patient}=    Generate Ophthalmology Patient    condition=Glaucoma    severity_score=7
    ${plan}=    Generate Ophthalmology Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ophthalmology Conditions** | — | Returns supported ophthalmology conditions. |
| **Get Ophthalmology Procedures** | — | Returns supported ophthalmology procedures and eye tests. |
| **Generate Ophthalmology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an ophthalmology clinic with doctors, rooms, equipment, services and fees. |
| **Generate Ophthalmologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an ophthalmologist with specialty, certifications, languages, experience and fee. |
| **Generate Ophthalmology Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a patient with eye condition, severity level, visual acuity, eye pressure and contacts. |
| **Generate Ophthalmology Consultation** | `clinic=None, patient=None, ophthalmologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Ophthalmology Eye Test** | `clinic=None, patient=None, ophthalmologist=None, test_name=None, test_date=None, status=None, overrides=None` | Generates an eye test with visual acuity, eye pressure, result flag, cost, VAT and total. |
| **Generate Ophthalmology Treatment Plan** | `clinic=None, patient=None, ophthalmologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Ophthalmology Procedure** | `clinic=None, patient=None, ophthalmologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates an ophthalmology procedure with type, duration, cost, VAT and total. |
| **Generate Ophthalmology Prescription** | `clinic=None, patient=None, ophthalmologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates an ophthalmology prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Ophthalmology Appointment** | `clinic=None, patient=None, ophthalmologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Ophthalmology Clinic Invoice** | `clinic=None, consultation=None, eye_test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled ophthalmology invoice from consultations, tests, plans, procedures, prescriptions and appointments. |

### 237. Restoration Services — `RestorationServicesDataGenerator`

Property restoration companies, technicians, customers, crews, inspections, quotes, jobs, drying records, warranties and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/RestorationServicesDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Restoration Company    city=Riyadh
    ${quote}=    Generate Restoration Quote    service_type=Water Damage Restoration
    ${job}=    Generate Restoration Job    hours=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Restoration Services** | — | Returns supported restoration service types. |
| **Get Restoration Damage Types** | — | Returns supported property damage types. |
| **Generate Restoration Company** | `name=None, city=None, status=None, overrides=None` | Generates a restoration company with crews, services, certifications, equipment and pricing. |
| **Generate Restoration Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a restoration technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Restoration Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a restoration customer with property type, damage details, insurance and status. |
| **Generate Restoration Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a restoration crew with leader, member count, equipment, capacity and status. |
| **Generate Restoration Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a restoration inspection with moisture, issues, score, grade, fee, VAT and total. |
| **Generate Restoration Quote** | `company=None, customer=None, service_type=None, rooms_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a restoration quote with rooms, materials, labor, equipment, discount, VAT and total. |
| **Generate Restoration Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a restoration job with schedule, crew, materials, labor, equipment, VAT and total. |
| **Generate Restoration Drying Record** | `company=None, job=None, technician=None, record_date=None, day_number=None, moisture_before=None, moisture_after=None, equipment_hours=None, status=None, overrides=None` | Generates a drying record with moisture readings, dry goal, equipment hours, cost, VAT and total. |
| **Generate Restoration Warranty** | `company=None, job=None, quote=None, customer=None, warranty_years=None, start_date=None, status=None, overrides=None` | Generates a restoration warranty with coverage, dates, fee, VAT and total. |
| **Generate Restoration Invoice** | `company=None, quote=None, job=None, inspection=None, drying_record=None, warranty=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled restoration invoice from quotes, jobs, inspections, drying records and warranties. |

### 238. Zipline Parks — `ZiplineParkDataGenerator`

Zipline parks, courses, guides, riders, ticket orders, ride bookings, memberships, group events, safety inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/ZiplineParkDataGenerator.py`

**Example:**

```robot
    ${park}=    Generate Zipline Park    city=Riyadh
    ${booking}=    Generate Zipline Ride Booking    participants=4
    ${event}=    Generate Zipline Group Event    guests=20
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Zipline Park Courses** | — | Returns supported zipline park course types. |
| **Get Zipline Rider Levels** | — | Returns supported zipline rider levels. |
| **Generate Zipline Park** | `name=None, city=None, status=None, overrides=None` | Generates a zipline park with courses, lines, guides, safety features and pricing. |
| **Generate Zipline Course** | `park=None, name=None, length_m=None, lines_count=None, height_m=None, duration_minutes=None, difficulty=None, price=None, status=None, overrides=None` | Generates a zipline course with lines, length, height, duration, difficulty, price and status. |
| **Generate Zipline Guide** | `park=None, name=None, specialty=None, status=None, overrides=None` | Generates a zipline guide with specialty, certifications, experience, languages and rate. |
| **Generate Zipline Rider** | `park=None, name=None, rider_level=None, status=None, overrides=None` | Generates a zipline rider with level, weight, age, safety waiver, history and status. |
| **Generate Zipline Ticket Order** | `park=None, rider=None, ticket_type=None, visit_date=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a zipline ticket order with ticket type, visitors, discount, VAT and total. |
| **Generate Zipline Ride Booking** | `park=None, course=None, rider=None, guide=None, booking_date=None, participants=None, discount_percent=None, status=None, overrides=None` | Generates a zipline ride booking with participants, course price, discount, VAT and total. |
| **Generate Zipline Membership** | `park=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a zipline membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Zipline Group Event** | `park=None, customer_name=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a zipline group event with guests, per-guest price, discount, VAT and total. |
| **Generate Zipline Safety Inspection** | `park=None, course=None, inspector=None, inspection_date=None, status=None, overrides=None` | Generates a safety inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Zipline Park Invoice** | `park=None, ticket_order=None, booking=None, membership=None, event=None, inspection=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled zipline invoice from ticket orders, bookings, memberships, events and inspections. |

### 239. Poke Bowl Shops — `PokeBowlShopDataGenerator`

Poke bowl shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/PokeBowlShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Poke Bowl Shop    city=Riyadh
    ${product}=    Generate Poke Bowl Product    base=White Rice    protein=Salmon
    ${order}=    Generate Poke Bowl Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Poke Bowl Bases** | — | Returns supported poke bowl bases. |
| **Get Poke Bowl Toppings** | — | Returns supported poke bowl toppings. |
| **Generate Poke Bowl Shop** | `name=None, city=None, status=None, overrides=None` | Generates a poke bowl shop with bases, proteins, toppings, services and pricing. |
| **Generate Poke Bowl Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a poke bowl chef with specialty, certifications, experience, languages and status. |
| **Generate Poke Bowl Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a poke bowl customer with type, contact, preferences, history and status. |
| **Generate Poke Bowl Product** | `shop=None, name=None, base=None, protein=None, toppings_count=None, price=None, overrides=None` | Generates a poke bowl product with base, protein, toppings, price, cost, margin and calories. |
| **Generate Poke Bowl Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a poke bowl order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Poke Bowl Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a poke bowl delivery with distance, timing, fee, tip and status. |
| **Generate Poke Bowl Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a poke bowl combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Poke Bowl Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a poke bowl catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Poke Bowl Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a poke bowl quality check with temperature, defects, score, grade, passed and status. |
| **Generate Poke Bowl Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled poke bowl invoice from orders, deliveries, combos and catering orders. |

### 240. Cybersecurity Platforms — `CybersecurityPlatformDataGenerator`

Cybersecurity platforms, consultants, customers, security assessments, incidents, remediation tasks, subscriptions, compliance audits, threat alerts and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/CybersecurityPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate Cybersecurity Platform    city=Riyadh
    ${assessment}=    Generate Security Assessment    findings=3
    ${incident}=    Generate Cybersecurity Incident    severity=High    downtime_hours=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cybersecurity Modules** | — | Returns supported cybersecurity platform modules. |
| **Get Cybersecurity Plans** | — | Returns supported cybersecurity subscription plans. |
| **Generate Cybersecurity Platform** | `name=None, city=None, status=None, overrides=None` | Generates a cybersecurity platform with modules, plans, features, integrations and status. |
| **Generate Cybersecurity Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a cybersecurity consultant with specialty, certifications, experience, languages and rate. |
| **Generate Cybersecurity Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a cybersecurity customer with business details, endpoints, spend, compliance and status. |
| **Generate Security Assessment** | `platform=None, customer=None, consultant=None, assessment_date=None, findings=None, status=None, overrides=None` | Generates a security assessment with findings, score, grade, pass status, fee, VAT and total. |
| **Generate Cybersecurity Incident** | `platform=None, customer=None, consultant=None, title=None, incident_date=None, severity=None, downtime_hours=None, status=None, overrides=None` | Generates a security incident with severity, downtime, affected assets, response cost, VAT and total. |
| **Generate Remediation Task** | `platform=None, incident=None, customer=None, consultant=None, title=None, due_date=None, priority=None, estimated_hours=None, status=None, overrides=None` | Generates a remediation task with priority, estimated hours, hourly rate, VAT and total. |
| **Generate Cybersecurity Subscription** | `platform=None, customer_name=None, plan=None, months=None, endpoints=None, start_date=None, status=None, overrides=None` | Generates a cybersecurity subscription with plan, endpoints, discount, VAT and total. |
| **Generate Compliance Audit** | `platform=None, customer=None, consultant=None, framework=None, audit_date=None, controls_failed=None, status=None, overrides=None` | Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total. |
| **Generate Threat Alert** | `platform=None, customer=None, alert_name=None, alert_date=None, severity=None, status=None, overrides=None` | Generates a threat alert with severity, source, affected assets, risk score, response cost, VAT and total. |
| **Generate Cybersecurity Platform Invoice** | `platform=None, subscription=None, assessment=None, incident=None, remediation_task=None, compliance_audit=None, threat_alert=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cybersecurity invoice from subscriptions, assessments, incidents, remediation, audits and alerts. |

### 241. Ultimate Frisbee Clubs — `UltimateFrisbeeClubDataGenerator`

Ultimate frisbee clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, field bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/UltimateFrisbeeClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Ultimate Frisbee Club    city=Riyadh
    ${game}=    Generate Ultimate Frisbee Game    scores_home=15    scores_away=11
    ${booking}=    Generate Ultimate Frisbee Field Booking    duration_minutes=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Ultimate Frisbee Disc Types** | — | Returns supported ultimate frisbee disc types. |
| **Get Ultimate Frisbee Formats** | — | Returns supported ultimate frisbee match formats. |
| **Generate Ultimate Frisbee Club** | `name=None, city=None, status=None, overrides=None` | Generates an ultimate frisbee club with fields, teams, players, coaches, facilities and pricing. |
| **Generate Ultimate Frisbee Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates an ultimate frisbee player with position, level, win percentage, stats and contacts. |
| **Generate Ultimate Frisbee Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates an ultimate frisbee coach with specialty, certifications, experience, languages and rate. |
| **Generate Ultimate Frisbee Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates an ultimate frisbee team with division, roster size, coach, format and status. |
| **Generate Ultimate Frisbee Game** | `club=None, home_team=None, away_team=None, game_date=None, scores_home=None, scores_away=None, status=None, overrides=None` | Generates an ultimate frisbee game with teams, scores, winner, margin and status. |
| **Generate Ultimate Frisbee Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, entry_fee=None, status=None, overrides=None` | Generates an ultimate frisbee tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Ultimate Frisbee Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Ultimate Frisbee Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Ultimate Frisbee Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates an ultimate frisbee membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Ultimate Frisbee Field Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a field booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Ultimate Frisbee Club Invoice** | `club=None, field_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled ultimate frisbee invoice from field bookings, entries, training and memberships. |

### 242. Cosmetic Clinics — `CosmeticClinicDataGenerator`

Cosmetic clinics, cosmetic doctors, patients, consultations, skin tests, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/CosmeticClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Cosmetic Clinic    city=Riyadh
    ${patient}=    Generate Cosmetic Patient    concern=Acne    severity_score=6
    ${plan}=    Generate Cosmetic Treatment Plan    weeks=8
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Cosmetic Conditions** | — | Returns supported cosmetic skin conditions and concerns. |
| **Get Cosmetic Procedures** | — | Returns supported cosmetic procedures and treatments. |
| **Generate Cosmetic Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a cosmetic clinic with doctors, treatment rooms, equipment, services and fees. |
| **Generate Cosmetic Doctor** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a cosmetic doctor with specialty, certifications, languages, experience and fee. |
| **Generate Cosmetic Patient** | `clinic=None, name=None, concern=None, severity_score=None, status=None, overrides=None` | Generates a cosmetic patient with concern, severity level, skin details and contacts. |
| **Generate Cosmetic Consultation** | `clinic=None, patient=None, doctor=None, concern=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a cosmetic consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Cosmetic Skin Test** | `clinic=None, patient=None, doctor=None, test_name=None, test_date=None, status=None, overrides=None` | Generates a cosmetic skin test with skin score, moisture, pigmentation, flag, cost, VAT and total. |
| **Generate Cosmetic Treatment Plan** | `clinic=None, patient=None, doctor=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a cosmetic treatment plan with sessions, goals, products, cost, discount, VAT and total. |
| **Generate Cosmetic Procedure** | `clinic=None, patient=None, doctor=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a cosmetic procedure with type, duration, cost, VAT and total. |
| **Generate Cosmetic Prescription** | `clinic=None, patient=None, doctor=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a cosmetic prescription with product, dosage, quantity, cost, VAT and total. |
| **Generate Cosmetic Appointment** | `clinic=None, patient=None, doctor=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Cosmetic Clinic Invoice** | `clinic=None, consultation=None, skin_test=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled cosmetic invoice from consultations, skin tests, plans, procedures, prescriptions and appointments. |

### 243. Elevator Maintenance — `ElevatorMaintenanceDataGenerator`

Elevator maintenance companies, technicians, customers, crews, inspections, quotes, jobs, safety certificates, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/ElevatorMaintenanceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Elevator Company    city=Riyadh
    ${quote}=    Generate Elevator Maintenance Quote    elevators_count=3    floors=12
    ${job}=    Generate Elevator Maintenance Job    hours=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Elevator Services** | — | Returns supported elevator maintenance service types. |
| **Get Elevator Types** | — | Returns supported elevator and lift types. |
| **Generate Elevator Company** | `name=None, city=None, status=None, overrides=None` | Generates an elevator maintenance company with crews, services, certifications and pricing. |
| **Generate Elevator Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates an elevator technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Elevator Customer** | `company=None, name=None, building_type=None, status=None, overrides=None` | Generates an elevator customer with building type, floors, elevator count, contract and status. |
| **Generate Elevator Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates an elevator maintenance crew with leader, member count, skills, vehicle, capacity and status. |
| **Generate Elevator Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates an elevator inspection with issues, score, grade, fee, VAT and total. |
| **Generate Elevator Maintenance Quote** | `company=None, customer=None, service_type=None, elevators_count=None, floors=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates an elevator maintenance quote with elevators, floors, materials, labor, discount, VAT and total. |
| **Generate Elevator Maintenance Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, emergency_call=None, status=None, overrides=None` | Generates an elevator maintenance job with schedule, crew, materials, labor, emergency fee, VAT and total. |
| **Generate Elevator Safety Certificate** | `company=None, job=None, quote=None, customer=None, valid_months=None, start_date=None, status=None, overrides=None` | Generates an elevator safety certificate with dates, coverage, fee, VAT and total. |
| **Generate Elevator Maintenance Visit** | `company=None, job=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a maintenance visit with labor, materials, VAT and total. |
| **Generate Elevator Company Invoice** | `company=None, quote=None, job=None, inspection=None, certificate=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled elevator invoice from quotes, jobs, inspections, certificates and maintenance visits. |

### 244. Axe Throwing — `AxeThrowingDataGenerator`

Axe throwing venues, coaches, players, lanes, ticket orders, bookings, memberships, leagues, league entries and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/AxeThrowingDataGenerator.py`

**Example:**

```robot
    ${venue}=    Generate Axe Throwing Venue    city=Riyadh
    ${booking}=    Generate Axe Throwing Booking    duration_minutes=90
    ${league}=    Generate Axe Throwing League    teams=5    entry_fee=400
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Axe Throwing Axe Types** | — | Returns supported axe and throwing tool types. |
| **Get Axe Throwing Formats** | — | Returns supported axe throwing game formats. |
| **Generate Axe Throwing Venue** | `name=None, city=None, status=None, overrides=None` | Generates an axe throwing venue with lanes, coaches, axes, amenities and pricing. |
| **Generate Axe Throwing Coach** | `venue=None, name=None, specialty=None, status=None, overrides=None` | Generates an axe throwing coach with specialty, certifications, experience, languages and rate. |
| **Generate Axe Throwing Player** | `venue=None, name=None, throwing_level=None, status=None, overrides=None` | Generates an axe throwing player with level, accuracy, bullseyes, league wins and contacts. |
| **Generate Axe Throwing Lane** | `venue=None, name=None, distance_m=None, capacity=None, hourly_rate=None, status=None, overrides=None` | Generates an axe throwing lane with distance, capacity, hourly rate and status. |
| **Generate Axe Throwing Ticket Order** | `venue=None, player=None, ticket_type=None, visit_date=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates an axe throwing ticket order with type, visitors, discount, VAT and total. |
| **Generate Axe Throwing Booking** | `venue=None, lane=None, player=None, coach=None, booking_date=None, duration_minutes=None, participants=None, discount_percent=None, status=None, overrides=None` | Generates an axe throwing booking with duration, participants, discount, VAT and total. |
| **Generate Axe Throwing Membership** | `venue=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates an axe throwing membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Axe Throwing League** | `venue=None, name=None, start_date=None, weeks=None, teams=None, entry_fee=None, status=None, overrides=None` | Generates an axe throwing league with dates, teams, entry fees, prize pool and status. |
| **Generate Axe Throwing League Entry** | `venue=None, league=None, player=None, team_name=None, entry_date=None, status=None, overrides=None` | Generates a league entry with team, seed, fee, payment state and status. |
| **Generate Axe Throwing Venue Invoice** | `venue=None, ticket_order=None, booking=None, membership=None, league_entry=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled axe throwing invoice from ticket orders, bookings, memberships and league entries. |

### 245. Shawarma Shops — `ShawarmaShopDataGenerator`

Shawarma shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/ShawarmaShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Shawarma Shop    city=Riyadh
    ${product}=    Generate Shawarma Product    shawarma_type=Chicken    bread=Saj
    ${order}=    Generate Shawarma Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Shawarma Types** | — | Returns supported shawarma types. |
| **Get Shawarma Sauces** | — | Returns supported shawarma sauces. |
| **Generate Shawarma Shop** | `name=None, city=None, status=None, overrides=None` | Generates a shawarma shop with grills, chefs, breads, sauces, services and pricing. |
| **Generate Shawarma Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a shawarma chef with specialty, certifications, experience, languages and status. |
| **Generate Shawarma Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a shawarma customer with type, contact, preferences, history and status. |
| **Generate Shawarma Product** | `shop=None, name=None, shawarma_type=None, bread=None, size=None, price=None, overrides=None` | Generates a shawarma product with type, bread, size, price, cost, margin and calories. |
| **Generate Shawarma Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a shawarma order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Shawarma Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a shawarma delivery with distance, timing, fee, tip and status. |
| **Generate Shawarma Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a shawarma combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Shawarma Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a shawarma catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Shawarma Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a shawarma quality check with temperature, defects, score, grade, passed and status. |
| **Generate Shawarma Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled shawarma invoice from orders, deliveries, combos and catering orders. |

### 246. ConstructionTech Platforms — `ConstructionTechPlatformDataGenerator`

Construction technology platforms, consultants, customers, projects, site reports, equipment rentals, change orders, subscriptions, safety inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/ConstructionTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate ConstructionTech Platform    city=Riyadh
    ${project}=    Generate ConstructionTech Project    budget=1000000
    ${rental}=    Generate ConstructionTech Equipment Rental    units=2    days=7
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get ConstructionTech Modules** | — | Returns supported construction technology platform modules. |
| **Get ConstructionTech Plans** | — | Returns supported construction technology subscription plans. |
| **Generate ConstructionTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a construction technology platform with modules, plans, features, integrations and status. |
| **Generate ConstructionTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a construction technology consultant with specialty, certifications, experience and rate. |
| **Generate ConstructionTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a construction technology customer with business details, project portfolio, spend and status. |
| **Generate ConstructionTech Project** | `platform=None, customer=None, name=None, project_type=None, budget=None, start_date=None, duration_days=None, spent=None, progress_percent=None, status=None, overrides=None` | Generates a construction project with budget, spend, cost variance, progress and status. |
| **Generate ConstructionTech Site Report** | `platform=None, project=None, report_date=None, workers=None, hours=None, weather=None, progress_percent=None, incidents=None, status=None, overrides=None` | Generates a site report with workers, hours, labor and equipment costs, progress, delays and incidents. |
| **Generate ConstructionTech Equipment Rental** | `platform=None, project=None, equipment_name=None, rental_date=None, units=None, days=None, daily_rate=None, discount_percent=None, status=None, overrides=None` | Generates a construction equipment rental with units, days, daily rate, discount, VAT and total. |
| **Generate ConstructionTech Change Order** | `platform=None, project=None, title=None, order_date=None, amount=None, days_added=None, status=None, overrides=None` | Generates a change order with scope, amount, days added, VAT and total. |
| **Generate ConstructionTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, units=None, start_date=None, status=None, overrides=None` | Generates a construction technology subscription with plan, units, discount, VAT and total. |
| **Generate ConstructionTech Safety Inspection** | `platform=None, project=None, inspector=None, inspection_date=None, issues=None, status=None, overrides=None` | Generates a safety inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate ConstructionTech Platform Invoice** | `platform=None, subscription=None, equipment_rental=None, change_order=None, safety_inspection=None, project=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled construction technology invoice from subscriptions, rentals, change orders and inspections. |

### 247. Kabaddi Clubs — `KabaddiClubDataGenerator`

Kabaddi clubs, players, coaches, teams, matches, tournaments, entries, training sessions, memberships, court bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/KabaddiClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Kabaddi Club    city=Riyadh
    ${match}=    Generate Kabaddi Match    points_home=38    points_away=31
    ${booking}=    Generate Kabaddi Court Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Kabaddi Positions** | — | Returns supported kabaddi player positions. |
| **Get Kabaddi Formats** | — | Returns supported kabaddi match formats. |
| **Generate Kabaddi Club** | `name=None, city=None, status=None, overrides=None` | Generates a kabaddi club with courts, teams, players, coaches, facilities and pricing. |
| **Generate Kabaddi Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a kabaddi player with position, level, win percentage, raid/tackle stats and contacts. |
| **Generate Kabaddi Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a kabaddi coach with specialty, certifications, experience, languages and rate. |
| **Generate Kabaddi Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a kabaddi team with division, roster size, coach, format and status. |
| **Generate Kabaddi Match** | `club=None, home_team=None, away_team=None, match_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a kabaddi match with teams, points, winner, margin and status. |
| **Generate Kabaddi Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, entry_fee=None, status=None, overrides=None` | Generates a kabaddi tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Kabaddi Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Kabaddi Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Kabaddi Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a kabaddi membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Kabaddi Court Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Kabaddi Club Invoice** | `club=None, court_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled kabaddi invoice from court bookings, entries, training and memberships. |

### 248. Radiology Clinics — `RadiologyClinicDataGenerator`

Radiology clinics, radiologists, patients, orders, scans, reports, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/RadiologyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Radiology Clinic    city=Riyadh
    ${scan}=    Generate Radiology Scan    modality=MRI    body_part=Brain
    ${report}=    Generate Radiology Report    critical=True
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Radiology Modalities** | — | Returns supported radiology imaging modalities. |
| **Get Radiology Procedures** | — | Returns supported radiology and interventional procedures. |
| **Generate Radiology Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a radiology clinic with radiologists, modalities, scanners, services and fees. |
| **Generate Radiologist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a radiologist with specialty, certifications, languages, experience and fee. |
| **Generate Radiology Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a radiology patient with condition, severity level, body area, contrast flags and contacts. |
| **Generate Radiology Order** | `clinic=None, patient=None, radiologist=None, modality=None, body_part=None, order_date=None, priority=None, status=None, overrides=None` | Generates a radiology order with modality, body part, priority, clinical notes and status. |
| **Generate Radiology Scan** | `clinic=None, order=None, patient=None, radiologist=None, modality=None, body_part=None, scan_date=None, duration_minutes=None, status=None, overrides=None` | Generates a radiology scan with modality, findings score, critical flag, cost, VAT and total. |
| **Generate Radiology Report** | `clinic=None, scan=None, radiologist=None, report_date=None, critical=None, status=None, overrides=None` | Generates a radiology report with findings, impression, critical flag, fee, VAT and total. |
| **Generate Radiology Procedure** | `clinic=None, patient=None, radiologist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a radiology procedure with type, duration, cost, VAT and total. |
| **Generate Radiology Prescription** | `clinic=None, patient=None, radiologist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a radiology-related prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Radiology Appointment** | `clinic=None, patient=None, radiologist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates a radiology appointment with schedule, duration, fee, VAT and status. |
| **Generate Radiology Clinic Invoice** | `clinic=None, order=None, scan=None, report=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled radiology invoice from orders, scans, reports, procedures, prescriptions and appointments. |

### 249. Fire Safety Inspections — `FireSafetyInspectionDataGenerator`

Fire safety companies, technicians, customers, crews, inspections, quotes, jobs, certificates, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/FireSafetyInspectionDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Fire Safety Company    city=Riyadh
    ${quote}=    Generate Fire Safety Quote    equipment_count=8
    ${inspection}=    Generate Fire Safety Inspection    issues=2
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Fire Safety Services** | — | Returns supported fire safety service types. |
| **Get Fire Safety Equipment** | — | Returns supported fire safety equipment types. |
| **Generate Fire Safety Company** | `name=None, city=None, status=None, overrides=None` | Generates a fire safety company with crews, services, certifications, equipment and pricing. |
| **Generate Fire Safety Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a fire safety technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Fire Safety Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a fire safety customer with property type, rooms, equipment count, risk and status. |
| **Generate Fire Safety Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a fire safety crew with leader, member count, skills, vehicle and status. |
| **Generate Fire Safety Inspection** | `company=None, customer=None, technician=None, inspection_date=None, issues=None, status=None, overrides=None` | Generates a fire safety inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Fire Safety Quote** | `company=None, customer=None, service_type=None, equipment_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a fire safety quote with equipment, materials, labor, discount, VAT and total. |
| **Generate Fire Safety Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a fire safety job with schedule, crew, materials, labor, VAT and total. |
| **Generate Fire Safety Certificate** | `company=None, job=None, quote=None, customer=None, valid_months=None, start_date=None, status=None, overrides=None` | Generates a fire safety certificate with dates, coverage, fee, VAT and total. |
| **Generate Fire Safety Maintenance Visit** | `company=None, job=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a fire safety maintenance visit with labor, materials, VAT and total. |
| **Generate Fire Safety Company Invoice** | `company=None, quote=None, job=None, inspection=None, certificate=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled fire safety invoice from quotes, jobs, inspections, certificates and visits. |

### 250. FootGolf — `FootGolfDataGenerator`

Footgolf clubs, players, coaches, courses, rounds, tournaments, entries, training sessions, memberships and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/FootGolfDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate FootGolf Club    city=Riyadh
    ${round}=    Generate FootGolf Round    holes=18    par=72    strokes=76
    ${course}=    Generate FootGolf Course    holes=9    par=36
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get FootGolf Formats** | — | Returns supported footgolf match formats. |
| **Get FootGolf Ball Types** | — | Returns supported footgolf ball types. |
| **Generate FootGolf Club** | `name=None, city=None, status=None, overrides=None` | Generates a footgolf club with courses, players, coaches, facilities and pricing. |
| **Generate FootGolf Player** | `club=None, name=None, level=None, dominant_foot=None, status=None, overrides=None` | Generates a footgolf player with level, win percentage, scoring stats and contacts. |
| **Generate FootGolf Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a footgolf coach with specialty, certifications, experience, languages and rate. |
| **Generate FootGolf Course** | `club=None, name=None, holes=None, par=None, length_m=None, difficulty=None, status=None, overrides=None` | Generates a footgolf course with holes, par, length, difficulty and status. |
| **Generate FootGolf Round** | `club=None, player=None, course=None, round_date=None, holes=None, par=None, strokes=None, status=None, overrides=None` | Generates a footgolf round with holes, par, strokes, score to par, birdies and status. |
| **Generate FootGolf Tournament** | `club=None, name=None, format=None, start_date=None, days=None, players=None, entry_fee=None, status=None, overrides=None` | Generates a footgolf tournament with dates, players, entry fees, prize pool and status. |
| **Generate FootGolf Tournament Entry** | `club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate FootGolf Training Session** | `club=None, coach=None, player=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, player, duration, attendees, cost, VAT and total. |
| **Generate FootGolf Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a footgolf membership with tier, fees, benefits, discount, VAT and total. |
| **Generate FootGolf Club Invoice** | `club=None, round_record=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled footgolf invoice from rounds, entries, training and memberships. |

### 251. Crepe Shops — `CrepeShopDataGenerator`

Crepe shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/CrepeShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Crepe Shop    city=Riyadh
    ${product}=    Generate Crepe Product    crepe_type=Sweet    filling=Nutella
    ${order}=    Generate Crepe Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Crepe Types** | — | Returns supported crepe types. |
| **Get Crepe Fillings** | — | Returns supported crepe fillings and toppings. |
| **Generate Crepe Shop** | `name=None, city=None, status=None, overrides=None` | Generates a crepe shop with griddles, chefs, fillings, services and pricing. |
| **Generate Crepe Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a crepe chef with specialty, certifications, experience, languages and status. |
| **Generate Crepe Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a crepe customer with type, contact, preferences, history and status. |
| **Generate Crepe Product** | `shop=None, name=None, crepe_type=None, filling=None, price=None, overrides=None` | Generates a crepe product with type, filling, price, cost, margin and calories. |
| **Generate Crepe Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a crepe order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Crepe Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a crepe delivery with distance, timing, fee, tip and status. |
| **Generate Crepe Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a crepe combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Crepe Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a crepe catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Crepe Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a crepe quality check with temperature, defects, score, grade, passed and status. |
| **Generate Crepe Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled crepe-shop invoice from orders, deliveries, combos and catering orders. |

### 252. FinTech Platforms — `FinTechPlatformDataGenerator`

FinTech platforms, consultants, customers, payment transactions, refunds, settlements, subscriptions, compliance audits, risk assessments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/FinTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate FinTech Platform    city=Riyadh
    ${transaction}=    Generate FinTech Payment Transaction    amount=1000    fee_percent=1.5
    ${settlement}=    Generate FinTech Settlement    transactions_count=25    gross_amount=50000
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get FinTech Modules** | — | Returns supported fintech platform modules. |
| **Get FinTech Plans** | — | Returns supported fintech subscription plans. |
| **Generate FinTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a fintech platform with modules, plans, features, compliance frameworks and status. |
| **Generate FinTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a fintech consultant with specialty, certifications, experience, languages and rate. |
| **Generate FinTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a fintech customer with business details, accounts, merchants, spend, risk and status. |
| **Generate FinTech Payment Transaction** | `platform=None, customer=None, transaction_date=None, amount=None, currency=None, fee_percent=None, status=None, overrides=None` | Generates a payment transaction with gross amount, fee, VAT on fee, net amount and status. |
| **Generate FinTech Refund** | `platform=None, transaction=None, customer=None, refund_date=None, amount=None, reason=None, status=None, overrides=None` | Generates a refund with refund amount, VAT, total and status. |
| **Generate FinTech Settlement** | `platform=None, customer=None, settlement_date=None, transactions_count=None, gross_amount=None, fee_percent=None, status=None, overrides=None` | Generates a merchant settlement with transaction count, gross amount, fee, VAT and net payout. |
| **Generate FinTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, units=None, start_date=None, status=None, overrides=None` | Generates a fintech subscription with plan, units, discount, VAT and total. |
| **Generate FinTech Compliance Audit** | `platform=None, customer=None, consultant=None, framework=None, audit_date=None, controls_failed=None, status=None, overrides=None` | Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total. |
| **Generate FinTech Risk Assessment** | `platform=None, customer=None, consultant=None, assessment_date=None, findings=None, status=None, overrides=None` | Generates a risk assessment with findings, risk score, level, approval, fee, VAT and total. |
| **Generate FinTech Platform Invoice** | `platform=None, subscription=None, payment_transaction=None, refund=None, settlement=None, compliance_audit=None, risk_assessment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled fintech invoice from subscriptions, transactions, refunds, settlements, audits and risk assessments. |

### 253. Sepak Takraw Clubs — `SepakTakrawClubDataGenerator`

Sepak takraw clubs, players, coaches, teams, matches, tournaments, entries, training sessions, memberships, court bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SepakTakrawClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Sepak Takraw Club    city=Riyadh
    ${match}=    Generate Sepak Takraw Match    points_home=21    points_away=18
    ${booking}=    Generate Sepak Takraw Court Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Sepak Takraw Positions** | — | Returns supported sepak takraw positions. |
| **Get Sepak Takraw Formats** | — | Returns supported sepak takraw match formats. |
| **Generate Sepak Takraw Club** | `name=None, city=None, status=None, overrides=None` | Generates a sepak takraw club with courts, teams, players, coaches, facilities and pricing. |
| **Generate Sepak Takraw Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a sepak takraw player with position, level, win percentage, spikes and contacts. |
| **Generate Sepak Takraw Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a sepak takraw coach with specialty, certifications, experience, languages and rate. |
| **Generate Sepak Takraw Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a sepak takraw team with division, roster size, coach, format and status. |
| **Generate Sepak Takraw Match** | `club=None, home_team=None, away_team=None, match_date=None, points_home=None, points_away=None, status=None, overrides=None` | Generates a sepak takraw match with teams, points, winner, margin and status. |
| **Generate Sepak Takraw Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, entry_fee=None, status=None, overrides=None` | Generates a sepak takraw tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Sepak Takraw Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Sepak Takraw Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Sepak Takraw Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a sepak takraw membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Sepak Takraw Court Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a court booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Sepak Takraw Club Invoice** | `club=None, court_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled sepak takraw invoice from court bookings, entries, training and memberships. |

### 254. Endoscopy Clinics — `EndoscopyClinicDataGenerator`

Endoscopy clinics, endoscopists, patients, consultations, procedures, biopsies, treatment plans, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/EndoscopyClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Endoscopy Clinic    city=Riyadh
    ${procedure}=    Generate Endoscopy Procedure    procedure_type=Colonoscopy
    ${biopsy}=    Generate Endoscopy Biopsy    pathology=Benign
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Endoscopy Procedures** | — | Returns supported endoscopy procedures. |
| **Get Endoscopy Sedations** | — | Returns supported endoscopy sedation levels. |
| **Generate Endoscopy Clinic** | `name=None, city=None, status=None, overrides=None` | Generates an endoscopy clinic with specialists, procedure rooms, equipment, services and fees. |
| **Generate Endoscopist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates an endoscopist with specialty, certifications, languages, experience and fee. |
| **Generate Endoscopy Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates an endoscopy patient with condition, severity level, prep status and contacts. |
| **Generate Endoscopy Consultation** | `clinic=None, patient=None, endoscopist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Endoscopy Procedure** | `clinic=None, patient=None, endoscopist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates an endoscopy procedure with type, sedation, findings, grade, cost, VAT and total. |
| **Generate Endoscopy Biopsy** | `clinic=None, patient=None, endoscopist=None, procedure=None, biopsy_date=None, pathology=None, status=None, overrides=None` | Generates an endoscopy biopsy with pathology result, grade, fee, VAT and total. |
| **Generate Endoscopy Treatment Plan** | `clinic=None, patient=None, endoscopist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total. |
| **Generate Endoscopy Prescription** | `clinic=None, patient=None, endoscopist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates an endoscopy prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Endoscopy Appointment** | `clinic=None, patient=None, endoscopist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Endoscopy Clinic Invoice** | `clinic=None, consultation=None, procedure=None, biopsy=None, treatment_plan=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled endoscopy invoice from consultations, procedures, biopsies, plans, prescriptions and appointments. |

### 255. Radon Testing — `RadonTestingDataGenerator`

Radon testing companies, technicians, customers, crews, inspections, quotes, testing jobs, lab results, mitigation certificates and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/RadonTestingDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Radon Testing Company    city=Riyadh
    ${result}=    Generate Radon Lab Result    radon_bq_m3=180
    ${quote}=    Generate Radon Quote    rooms_count=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Radon Services** | — | Returns supported radon testing and mitigation services. |
| **Get Radon Test Types** | — | Returns supported radon test device types. |
| **Generate Radon Testing Company** | `name=None, city=None, status=None, overrides=None` | Generates a radon testing company with crews, services, devices, certifications and pricing. |
| **Generate Radon Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a radon technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Radon Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a radon customer with property type, basement details, rooms, risk and status. |
| **Generate Radon Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a radon crew with leader, member count, skills, vehicle and status. |
| **Generate Radon Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a radon inspection with issues, score, grade, fee, VAT and total. |
| **Generate Radon Quote** | `company=None, customer=None, service_type=None, rooms_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a radon quote with rooms, test devices, material, labor, discount, VAT and total. |
| **Generate Radon Testing Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a radon testing job with schedule, crew, material, labor, equipment, VAT and total. |
| **Generate Radon Lab Result** | `company=None, job=None, technician=None, test_date=None, radon_bq_m3=None, status=None, overrides=None` | Generates a radon lab result with concentration, action level, risk level, mitigation flag, cost, VAT and total. |
| **Generate Radon Mitigation Certificate** | `company=None, job=None, quote=None, customer=None, valid_years=None, start_date=None, status=None, overrides=None` | Generates a radon mitigation certificate with dates, coverage, fee, VAT and total. |
| **Generate Radon Invoice** | `company=None, quote=None, job=None, inspection=None, lab_result=None, certificate=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled radon invoice from quotes, jobs, inspections, lab results and certificates. |

### 256. Driving Ranges — `DrivingRangeDataGenerator`

Driving range venues, coaches, players, bays, ball bucket orders, bay bookings, memberships, lesson packages, tournaments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/DrivingRangeDataGenerator.py`

**Example:**

```robot
    ${venue}=    Generate Driving Range Venue    city=Riyadh
    ${order}=    Generate Driving Range Ball Bucket Order    buckets=2
    ${booking}=    Generate Driving Range Bay Booking    duration_minutes=90
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Driving Range Ball Types** | — | Returns supported driving range ball types. |
| **Get Driving Range Services** | — | Returns supported driving range services. |
| **Generate Driving Range Venue** | `name=None, city=None, status=None, overrides=None` | Generates a driving range venue with bays, coaches, ball types, services and pricing. |
| **Generate Driving Range Coach** | `venue=None, name=None, specialty=None, status=None, overrides=None` | Generates a driving range coach with specialty, certifications, experience, languages and rate. |
| **Generate Driving Range Player** | `venue=None, name=None, level=None, status=None, overrides=None` | Generates a driving range player with level, swing stats, handicap, membership and contacts. |
| **Generate Driving Range Bay** | `venue=None, name=None, bay_type=None, distance_m=None, capacity=None, hourly_rate=None, status=None, overrides=None` | Generates a driving range bay with type, distance, capacity, hourly rate and status. |
| **Generate Driving Range Ball Bucket Order** | `venue=None, player=None, ball_type=None, order_date=None, buckets=None, discount_percent=None, status=None, overrides=None` | Generates a ball bucket order with buckets, balls, discount, VAT and total. |
| **Generate Driving Range Bay Booking** | `venue=None, bay=None, player=None, coach=None, booking_date=None, duration_minutes=None, participants=None, discount_percent=None, status=None, overrides=None` | Generates a bay booking with duration, participants, discount, VAT and total. |
| **Generate Driving Range Membership** | `venue=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a driving range membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Driving Range Lesson Package** | `venue=None, coach=None, player=None, purchase_date=None, lessons_count=None, duration_minutes=None, discount_percent=None, status=None, overrides=None` | Generates a lesson package with lessons, duration, discount, VAT and total. |
| **Generate Driving Range Tournament** | `venue=None, name=None, format=None, start_date=None, days=None, players=None, entry_fee=None, status=None, overrides=None` | Generates a driving range tournament with dates, players, entry fees, prize pool and status. |
| **Generate Driving Range Venue Invoice** | `venue=None, bucket_order=None, bay_booking=None, membership=None, lesson_package=None, tournament=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled driving range invoice from bucket orders, bookings, memberships, lesson packages and tournaments. |

### 257. Falafel Shops — `FalafelShopDataGenerator`

Falafel shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/FalafelShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Falafel Shop    city=Riyadh
    ${product}=    Generate Falafel Product    falafel_type=Classic    bread=Pita
    ${order}=    Generate Falafel Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Falafel Types** | — | Returns supported falafel types. |
| **Get Falafel Sauces** | — | Returns supported falafel sauces. |
| **Generate Falafel Shop** | `name=None, city=None, status=None, overrides=None` | Generates a falafel shop with fryers, chefs, breads, sauces, services and pricing. |
| **Generate Falafel Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a falafel chef with specialty, certifications, experience, languages and status. |
| **Generate Falafel Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a falafel customer with type, contact, preferences, history and status. |
| **Generate Falafel Product** | `shop=None, name=None, falafel_type=None, bread=None, size=None, price=None, overrides=None` | Generates a falafel product with type, bread, size, price, cost, margin and calories. |
| **Generate Falafel Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a falafel order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Falafel Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a falafel delivery with distance, timing, fee, tip and status. |
| **Generate Falafel Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a falafel combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Falafel Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a falafel catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Falafel Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a falafel quality check with temperature, defects, score, grade, passed and status. |
| **Generate Falafel Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled falafel-shop invoice from orders, deliveries, combos and catering orders. |

### 258. AgriTech Platforms — `AgriTechPlatformDataGenerator`

AgriTech platforms, consultants, customers, farms, crop plans, sensor readings, subscriptions, yield forecasts, quality inspections and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/AgriTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate AgriTech Platform    city=Riyadh
    ${farm}=    Generate AgriTech Farm    area_hectares=50    crop_type=Wheat
    ${forecast}=    Generate AgriTech Yield Forecast    area_hectares=50    yield_per_hectare=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get AgriTech Modules** | — | Returns supported agritech platform modules. |
| **Get AgriTech Plans** | — | Returns supported agritech subscription plans. |
| **Generate AgriTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates an agritech platform with modules, plans, features, integrations and status. |
| **Generate AgriTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates an agritech consultant with specialty, certifications, experience, languages and rate. |
| **Generate AgriTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates an agritech customer with business details, farm count, hectares, spend and status. |
| **Generate AgriTech Farm** | `platform=None, customer=None, name=None, crop_type=None, area_hectares=None, fields_count=None, irrigation=None, soil_type=None, expected_yield_tons=None, status=None, overrides=None` | Generates an agritech farm with area, fields, crop, irrigation, soil, sensors and expected yield. |
| **Generate AgriTech Crop Plan** | `platform=None, farm=None, crop_type=None, planting_date=None, harvest_date=None, seed_cost=None, fertilizer_cost=None, labor_cost=None, discount_percent=None, status=None, overrides=None` | Generates a crop plan with dates, costs, discount, VAT and total. |
| **Generate AgriTech Sensor Reading** | `platform=None, farm=None, sensor_type=None, reading_date=None, reading=None, unit=None, threshold=None, status=None, overrides=None` | Generates a sensor reading with value, threshold, alert flag, battery and status. |
| **Generate AgriTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, hectares=None, start_date=None, status=None, overrides=None` | Generates an agritech subscription with plan, hectares, discount, VAT and total. |
| **Generate AgriTech Yield Forecast** | `platform=None, farm=None, crop_type=None, forecast_date=None, area_hectares=None, yield_per_hectare=None, price_per_ton=None, cost_per_hectare=None, status=None, overrides=None` | Generates a yield forecast with total yield, revenue, cost, net profit and margin. |
| **Generate AgriTech Quality Inspection** | `platform=None, farm=None, inspector=None, inspection_date=None, issues=None, status=None, overrides=None` | Generates a produce quality inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate AgriTech Platform Invoice** | `platform=None, subscription=None, crop_plan=None, quality_inspection=None, sensor_reading=None, yield_forecast=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled agritech invoice from subscriptions, crop plans, quality inspections, sensors and forecasts. |

### 259. Athletics Clubs — `AthleticsClubDataGenerator`

Athletics clubs, athletes, coaches, teams, meets, event entries, results, training sessions, memberships, track bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/AthleticsClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Athletics Club    city=Riyadh
    ${result}=    Generate Athletics Result    event_name=100m    place=1
    ${booking}=    Generate Athletics Track Booking    duration_minutes=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Athletics Events** | — | Returns supported athletics events. |
| **Get Athletics Disciplines** | — | Returns supported athletics disciplines. |
| **Generate Athletics Club** | `name=None, city=None, status=None, overrides=None` | Generates an athletics club with tracks, teams, athletes, coaches, facilities and pricing. |
| **Generate Athlete** | `club=None, name=None, event_name=None, level=None, status=None, overrides=None` | Generates an athlete with event, level, win percentage, personal bests and contacts. |
| **Generate Athletics Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates an athletics coach with specialty, certifications, experience, languages and rate. |
| **Generate Athletics Team** | `club=None, coach=None, name=None, division=None, athletes_count=None, status=None, overrides=None` | Generates an athletics team with division, roster size, coach, discipline and status. |
| **Generate Athletics Meet** | `club=None, name=None, meet_date=None, events_count=None, participants=None, spectators=None, ticket_price=None, status=None, overrides=None` | Generates an athletics meet with date, events, participants, spectators, ticket revenue and status. |
| **Generate Athletics Event Entry** | `club=None, meet=None, athlete=None, event_name=None, entry_date=None, status=None, overrides=None` | Generates an event entry with seed, lane, heat, entry fee and status. |
| **Generate Athletics Result** | `club=None, meet=None, event_entry=None, athlete=None, event_name=None, result_date=None, result_value=None, place=None, status=None, overrides=None` | Generates a meet result with mark, unit, place, points, personal-best flag and status. |
| **Generate Athletics Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Athletics Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates an athletics membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Athletics Track Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a track booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Athletics Club Invoice** | `club=None, event_entry=None, training_session=None, membership=None, track_booking=None, result=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled athletics invoice from entries, training, memberships and track bookings. |

### 260. Rehabilitation Clinics — `RehabilitationClinicDataGenerator`

Rehabilitation clinics, therapists, patients, consultations, assessments, treatment plans, therapy sessions, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/RehabilitationClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Rehabilitation Clinic    city=Riyadh
    ${assessment}=    Generate Rehabilitation Assessment    pain_score=6
    ${plan}=    Generate Rehabilitation Treatment Plan    weeks=8
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Rehabilitation Therapies** | — | Returns supported rehabilitation therapy types. |
| **Get Rehabilitation Conditions** | — | Returns supported rehabilitation conditions. |
| **Generate Rehabilitation Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a rehabilitation clinic with therapists, gym, treatment rooms, services and fees. |
| **Generate Rehabilitation Therapist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a rehabilitation therapist with specialty, certifications, experience, languages and rate. |
| **Generate Rehabilitation Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a rehabilitation patient with condition, severity level, pain score and contacts. |
| **Generate Rehabilitation Consultation** | `clinic=None, patient=None, therapist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up. |
| **Generate Rehabilitation Assessment** | `clinic=None, patient=None, therapist=None, assessment_date=None, pain_score=None, mobility_score=None, status=None, overrides=None` | Generates a functional assessment with pain, mobility, function scores, grade, fee, VAT and total. |
| **Generate Rehabilitation Treatment Plan** | `clinic=None, patient=None, therapist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a treatment plan with sessions, goals, therapies, cost, discount, VAT and total. |
| **Generate Rehabilitation Therapy Session** | `clinic=None, plan=None, therapist=None, patient=None, session_date=None, duration_minutes=None, status=None, overrides=None` | Generates a therapy session with therapist, patient, duration, cost, VAT and total. |
| **Generate Rehabilitation Prescription** | `clinic=None, patient=None, therapist=None, item_name=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a rehabilitation prescription for assistive devices or supplies with cost, VAT and total. |
| **Generate Rehabilitation Appointment** | `clinic=None, patient=None, therapist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates an appointment with schedule, duration, fee, VAT and status. |
| **Generate Rehabilitation Clinic Invoice** | `clinic=None, consultation=None, assessment=None, treatment_plan=None, therapy_session=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled rehabilitation invoice from consultations, assessments, plans, sessions, prescriptions and appointments. |

### 261. Water Softener Services — `WaterSoftenerServiceDataGenerator`

Water softener companies, technicians, customers, crews, inspections, quotes, jobs, maintenance visits, salt deliveries and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/WaterSoftenerServiceDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Water Softener Company    city=Riyadh
    ${quote}=    Generate Water Softener Quote    rooms_count=6
    ${delivery}=    Generate Water Softener Salt Delivery    bags=6
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Water Softener Services** | — | Returns supported water softener services. |
| **Get Water Softener Types** | — | Returns supported water softener system types. |
| **Generate Water Softener Company** | `name=None, city=None, status=None, overrides=None` | Generates a water softener company with crews, services, system types, certifications and pricing. |
| **Generate Water Softener Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a water softener technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Water Softener Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a water softener customer with property type, water hardness, system details and status. |
| **Generate Water Softener Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a water softener crew with leader, member count, skills, vehicle and status. |
| **Generate Water Softener Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a water softener inspection with hardness, issues, score, grade, fee, VAT and total. |
| **Generate Water Softener Quote** | `company=None, customer=None, service_type=None, rooms_count=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a water softener quote with rooms, materials, labor, equipment, discount, VAT and total. |
| **Generate Water Softener Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a water softener job with schedule, crew, materials, labor, equipment, VAT and total. |
| **Generate Water Softener Maintenance Visit** | `company=None, job=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a maintenance visit with labor, materials, VAT and total. |
| **Generate Water Softener Salt Delivery** | `company=None, customer=None, delivery_date=None, bags=None, price_per_bag=None, delivery_fee=None, status=None, overrides=None` | Generates a salt delivery with bags, price per bag, delivery fee, discount, VAT and total. |
| **Generate Water Softener Company Invoice** | `company=None, quote=None, job=None, inspection=None, maintenance_visit=None, salt_delivery=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled water softener invoice from quotes, jobs, inspections, maintenance visits and salt deliveries. |

### 262. GlowGolf Venues — `GlowGolfDataGenerator`

Glow-golf venues, courses, players, ticket orders, bookings, memberships, tournaments, entries, party events and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/GlowGolfDataGenerator.py`

**Example:**

```robot
    ${venue}=    Generate GlowGolf Venue    city=Riyadh
    ${booking}=    Generate GlowGolf Booking    participants=4
    ${party}=    Generate GlowGolf Party Event    guests=20
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get GlowGolf Formats** | — | Returns supported glow-golf formats. |
| **Get GlowGolf Ball Types** | — | Returns supported glow-golf ball types. |
| **Generate GlowGolf Venue** | `name=None, city=None, status=None, overrides=None` | Generates a glow-golf venue with courses, party rooms, ball types, formats and pricing. |
| **Generate GlowGolf Course** | `venue=None, name=None, holes=None, par=None, length_m=None, difficulty=None, price=None, status=None, overrides=None` | Generates a glow-golf course with holes, par, length, difficulty, price and status. |
| **Generate GlowGolf Player** | `venue=None, name=None, level=None, status=None, overrides=None` | Generates a glow-golf player with level, win percentage, scoring stats and contacts. |
| **Generate GlowGolf Ticket Order** | `venue=None, player=None, ticket_type=None, visit_date=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a glow-golf ticket order with type, visitors, discount, VAT and total. |
| **Generate GlowGolf Booking** | `venue=None, course=None, player=None, booking_date=None, participants=None, discount_percent=None, status=None, overrides=None` | Generates a glow-golf booking with participants, course price, discount, VAT and total. |
| **Generate GlowGolf Membership** | `venue=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a glow-golf membership with tier, fees, benefits, discount, VAT and total. |
| **Generate GlowGolf Tournament** | `venue=None, name=None, format=None, start_date=None, days=None, players=None, entry_fee=None, status=None, overrides=None` | Generates a glow-golf tournament with dates, players, entry fees, prize pool and status. |
| **Generate GlowGolf Tournament Entry** | `venue=None, tournament=None, player=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate GlowGolf Party Event** | `venue=None, customer_name=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a glow-golf party event with guests, per-guest price, discount, VAT and total. |
| **Generate GlowGolf Venue Invoice** | `venue=None, ticket_order=None, booking=None, membership=None, tournament_entry=None, party_event=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled glow-golf invoice from ticket orders, bookings, memberships, entries and party events. |

### 263. Gelato Shops — `GelatoShopDataGenerator`

Gelato shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/GelatoShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Gelato Shop    city=Riyadh
    ${product}=    Generate Gelato Product    flavor=Pistachio    serving=Cup
    ${order}=    Generate Gelato Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Gelato Flavors** | — | Returns supported gelato flavors. |
| **Get Gelato Toppings** | — | Returns supported gelato toppings. |
| **Generate Gelato Shop** | `name=None, city=None, status=None, overrides=None` | Generates a gelato shop with freezers, chefs, flavors, toppings, services and pricing. |
| **Generate Gelato Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a gelato chef with specialty, certifications, experience, languages and status. |
| **Generate Gelato Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a gelato customer with type, contact, preferences, history and status. |
| **Generate Gelato Product** | `shop=None, name=None, flavor=None, serving=None, toppings_count=None, price=None, overrides=None` | Generates a gelato product with flavor, serving, toppings, price, cost, margin and calories. |
| **Generate Gelato Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a gelato order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Gelato Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a gelato delivery with distance, timing, fee, tip and status. |
| **Generate Gelato Combo** | `shop=None, product=None, name=None, drink=None, topping=None, price=None, combo_date=None, status=None, overrides=None` | Generates a gelato combo with drink, topping, price, cost, margin, VAT and total. |
| **Generate Gelato Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a gelato catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Gelato Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a gelato quality check with temperature, defects, score, grade, passed and status. |
| **Generate Gelato Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled gelato-shop invoice from orders, deliveries, combos and catering orders. |

### 264. HealthTech Platforms — `HealthTechPlatformDataGenerator`

Health-tech platforms, consultants, provider customers, patient enrollments, remote readings, care plans, appointments, subscriptions, compliance audits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/HealthTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate HealthTech Platform    city=Riyadh
    ${reading}=    Generate HealthTech Remote Reading    metric=Blood Glucose    value=180
    ${plan}=    Generate HealthTech Care Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get HealthTech Modules** | — | Returns supported health-tech platform modules. |
| **Get HealthTech Plans** | — | Returns supported health-tech subscription plans. |
| **Generate HealthTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates a health-tech platform with modules, plans, features, integrations and status. |
| **Generate HealthTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates a health-tech consultant with specialty, certifications, experience, languages and rate. |
| **Generate HealthTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates a health-tech customer with provider type, patients, clinicians, spend and status. |
| **Generate HealthTech Enrollment** | `platform=None, customer=None, patient_name=None, program=None, start_date=None, risk_score=None, status=None, overrides=None` | Generates a patient enrollment with program, risk score, risk level, fee and status. |
| **Generate HealthTech Remote Reading** | `platform=None, enrollment=None, metric=None, reading_date=None, value=None, threshold=None, status=None, overrides=None` | Generates a remote monitoring reading with value, threshold, alert flag, unit and status. |
| **Generate HealthTech Care Plan** | `platform=None, enrollment=None, clinician=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a care plan with visits, goals, cost, discount, VAT and total. |
| **Generate HealthTech Appointment** | `platform=None, customer=None, enrollment=None, provider_name=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates a health-tech appointment with schedule, duration, fee, VAT and status. |
| **Generate HealthTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, patients=None, start_date=None, status=None, overrides=None` | Generates a health-tech subscription with plan, patients, discount, VAT and total. |
| **Generate HealthTech Compliance Audit** | `platform=None, customer=None, consultant=None, framework=None, audit_date=None, controls_failed=None, status=None, overrides=None` | Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total. |
| **Generate HealthTech Platform Invoice** | `platform=None, subscription=None, care_plan=None, appointment=None, compliance_audit=None, enrollment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled health-tech invoice from subscriptions, care plans, appointments and compliance audits. |

### 265. Softball Clubs — `SoftballClubDataGenerator`

Softball clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, field bookings and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Sports/SoftballClubDataGenerator.py`

**Example:**

```robot
    ${club}=    Generate Softball Club    city=Riyadh
    ${game}=    Generate Softball Game    runs_home=7    runs_away=4
    ${booking}=    Generate Softball Field Booking    duration_minutes=120
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Softball Positions** | — | Returns supported softball positions. |
| **Get Softball Formats** | — | Returns supported softball match formats. |
| **Generate Softball Club** | `name=None, city=None, status=None, overrides=None` | Generates a softball club with fields, teams, players, coaches, facilities and pricing. |
| **Generate Softball Player** | `club=None, name=None, position=None, level=None, status=None, overrides=None` | Generates a softball player with position, level, win percentage, batting stats and contacts. |
| **Generate Softball Coach** | `club=None, name=None, specialty=None, status=None, overrides=None` | Generates a softball coach with specialty, certifications, experience, languages and rate. |
| **Generate Softball Team** | `club=None, coach=None, name=None, division=None, players_count=None, status=None, overrides=None` | Generates a softball team with division, roster size, coach, format and status. |
| **Generate Softball Game** | `club=None, home_team=None, away_team=None, game_date=None, runs_home=None, runs_away=None, status=None, overrides=None` | Generates a softball game with teams, runs, winner, margin and status. |
| **Generate Softball Tournament** | `club=None, name=None, format=None, start_date=None, days=None, teams=None, entry_fee=None, status=None, overrides=None` | Generates a softball tournament with dates, teams, entry fees, prize pool and status. |
| **Generate Softball Tournament Entry** | `club=None, tournament=None, team=None, entry_date=None, status=None, overrides=None` | Generates a tournament entry with seed, fee, payment state and status. |
| **Generate Softball Training Session** | `club=None, coach=None, team=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None` | Generates a training session with coach, team, duration, attendees, cost, VAT and total. |
| **Generate Softball Membership** | `club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a softball membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Softball Field Booking** | `club=None, team=None, booking_date=None, duration_minutes=None, status=None, overrides=None` | Generates a field booking with date, duration, hourly rate, discount, VAT and total. |
| **Generate Softball Club Invoice** | `club=None, field_booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled softball invoice from field bookings, entries, training and memberships. |

### 266. Pain Management Clinics — `PainManagementClinicDataGenerator`

Pain management clinics, pain specialists, patients, consultations, assessments, treatment plans, procedures, prescriptions, appointments and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HealthAndBeauty/PainManagementClinicDataGenerator.py`

**Example:**

```robot
    ${clinic}=    Generate Pain Management Clinic    city=Riyadh
    ${assessment}=    Generate Pain Assessment    pain_score=7
    ${plan}=    Generate Pain Treatment Plan    weeks=12
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pain Conditions** | — | Returns supported pain conditions. |
| **Get Pain Procedures** | — | Returns supported pain management procedures. |
| **Generate Pain Management Clinic** | `name=None, city=None, status=None, overrides=None` | Generates a pain management clinic with specialists, procedure rooms, equipment, services and fees. |
| **Generate Pain Specialist** | `clinic=None, name=None, specialty=None, status=None, overrides=None` | Generates a pain specialist with specialty, certifications, languages, experience and fee. |
| **Generate Pain Patient** | `clinic=None, name=None, condition=None, severity_score=None, status=None, overrides=None` | Generates a pain patient with condition, severity level, pain score, history and contacts. |
| **Generate Pain Management Consultation** | `clinic=None, patient=None, specialist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None` | Generates a consultation with diagnosis, pain score, plan, fee, VAT, total and follow-up. |
| **Generate Pain Assessment** | `clinic=None, patient=None, specialist=None, assessment_date=None, pain_score=None, function_score=None, status=None, overrides=None` | Generates a pain assessment with pain and function scores, grade, fee, VAT and total. |
| **Generate Pain Treatment Plan** | `clinic=None, patient=None, specialist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None` | Generates a pain treatment plan with visits, goals, procedures, cost, discount, VAT and total. |
| **Generate Pain Procedure** | `clinic=None, patient=None, specialist=None, procedure_type=None, procedure_date=None, duration_minutes=None, status=None, overrides=None` | Generates a pain procedure with type, guidance, duration, cost, VAT and total. |
| **Generate Pain Prescription** | `clinic=None, patient=None, specialist=None, medication=None, start_date=None, quantity=None, status=None, overrides=None` | Generates a pain prescription with medication, dosage, quantity, cost, VAT and total. |
| **Generate Pain Appointment** | `clinic=None, patient=None, specialist=None, appointment_type=None, start_date=None, status=None, overrides=None` | Generates a pain clinic appointment with schedule, duration, fee, VAT and status. |
| **Generate Pain Clinic Invoice** | `clinic=None, consultation=None, assessment=None, treatment_plan=None, procedure=None, prescription=None, appointment=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pain clinic invoice from consultations, assessments, plans, procedures, prescriptions and appointments. |

### 267. Pressure Washing — `PressureWashingDataGenerator`

Pressure washing companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/HomeServices/PressureWashingDataGenerator.py`

**Example:**

```robot
    ${company}=    Generate Pressure Washing Company    city=Riyadh
    ${quote}=    Generate Pressure Washing Quote    area_sqm=120
    ${job}=    Generate Pressure Washing Job    hours=4
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pressure Washing Services** | — | Returns supported pressure washing services. |
| **Get Pressure Washing Surfaces** | — | Returns supported pressure washing surface types. |
| **Generate Pressure Washing Company** | `name=None, city=None, status=None, overrides=None` | Generates a pressure washing company with crews, services, equipment, certifications and pricing. |
| **Generate Pressure Washing Technician** | `company=None, name=None, specialty=None, status=None, overrides=None` | Generates a pressure washing technician with specialty, certifications, experience, languages and hourly rate. |
| **Generate Pressure Washing Customer** | `company=None, name=None, property_type=None, status=None, overrides=None` | Generates a pressure washing customer with property type, surfaces, area, concerns and status. |
| **Generate Pressure Washing Crew** | `company=None, name=None, leader=None, members=None, status=None, overrides=None` | Generates a pressure washing crew with leader, member count, skills, vehicle and status. |
| **Generate Pressure Washing Inspection** | `company=None, customer=None, technician=None, inspection_date=None, status=None, overrides=None` | Generates a pressure washing inspection with issues, score, grade, fee, VAT and total. |
| **Generate Pressure Washing Quote** | `company=None, customer=None, service_type=None, area_sqm=None, quote_date=None, discount_percent=None, status=None, overrides=None` | Generates a pressure washing quote with area, materials, labor, equipment, discount, VAT and total. |
| **Generate Pressure Washing Job** | `company=None, quote=None, technician=None, crew=None, start_date=None, hours=None, status=None, overrides=None` | Generates a pressure washing job with schedule, crew, materials, labor, equipment, VAT and total. |
| **Generate Pressure Washing Warranty** | `company=None, job=None, quote=None, customer=None, warranty_months=None, start_date=None, status=None, overrides=None` | Generates a pressure washing warranty with dates, coverage, fee, VAT and total. |
| **Generate Pressure Washing Maintenance Visit** | `company=None, job=None, customer=None, visit_date=None, hours=None, status=None, overrides=None` | Generates a pressure washing maintenance visit with labor, materials, VAT and total. |
| **Generate Pressure Washing Company Invoice** | `company=None, quote=None, job=None, inspection=None, warranty=None, maintenance_visit=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pressure washing invoice from quotes, jobs, inspections, warranties and maintenance visits. |

### 268. Bumper Cars — `BumperCarsDataGenerator`

Bumper car venues, arenas, attendants, drivers, ticket orders, bookings, memberships, safety inspections, party events and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Leisure/BumperCarsDataGenerator.py`

**Example:**

```robot
    ${venue}=    Generate Bumper Cars Venue    city=Riyadh
    ${booking}=    Generate Bumper Cars Booking    participants=4
    ${party}=    Generate Bumper Cars Party Event    guests=20
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Bumper Car Ticket Types** | — | Returns supported bumper car ticket types. |
| **Get Bumper Car Modes** | — | Returns supported bumper car arena modes. |
| **Generate Bumper Cars Venue** | `name=None, city=None, status=None, overrides=None` | Generates a bumper car venue with arenas, modes, ticket types, party rooms and pricing. |
| **Generate Bumper Cars Arena** | `venue=None, name=None, mode=None, capacity=None, ride_minutes=None, price_per_ride=None, status=None, overrides=None` | Generates a bumper car arena with mode, capacity, ride duration, price and status. |
| **Generate Bumper Cars Attendant** | `venue=None, name=None, specialty=None, status=None, overrides=None` | Generates a bumper car attendant with specialty, certifications, experience, languages and rate. |
| **Generate Bumper Cars Driver** | `venue=None, name=None, level=None, status=None, overrides=None` | Generates a bumper car driver with level, age, height, rides count and contacts. |
| **Generate Bumper Cars Ticket Order** | `venue=None, driver=None, ticket_type=None, visit_date=None, visitors=None, discount_percent=None, status=None, overrides=None` | Generates a bumper car ticket order with type, visitors, discount, VAT and total. |
| **Generate Bumper Cars Booking** | `venue=None, arena=None, driver=None, booking_date=None, participants=None, discount_percent=None, status=None, overrides=None` | Generates a bumper car booking with participants, ride price, discount, VAT and total. |
| **Generate Bumper Cars Membership** | `venue=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None` | Generates a bumper car membership with tier, fees, benefits, discount, VAT and total. |
| **Generate Bumper Cars Safety Inspection** | `venue=None, arena=None, inspector=None, inspection_date=None, issues=None, status=None, overrides=None` | Generates a safety inspection with issues, score, grade, pass status, fee, VAT and total. |
| **Generate Bumper Cars Party Event** | `venue=None, customer_name=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a bumper car party event with guests, per-guest price, discount, VAT and total. |
| **Generate Bumper Cars Venue Invoice** | `venue=None, ticket_order=None, booking=None, membership=None, safety_inspection=None, party_event=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled bumper car invoice from ticket orders, bookings, memberships, inspections and party events. |

### 269. Pancake Shops — `PancakeShopDataGenerator`

Pancake shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/FoodAndBeverage/PancakeShopDataGenerator.py`

**Example:**

```robot
    ${shop}=    Generate Pancake Shop    city=Riyadh
    ${product}=    Generate Pancake Product    pancake_type=Buttermilk    topping=Maple Syrup
    ${order}=    Generate Pancake Order    items_count=3
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get Pancake Types** | — | Returns supported pancake types. |
| **Get Pancake Toppings** | — | Returns supported pancake toppings. |
| **Generate Pancake Shop** | `name=None, city=None, status=None, overrides=None` | Generates a pancake shop with griddles, chefs, pancake types, toppings, services and pricing. |
| **Generate Pancake Chef** | `shop=None, name=None, specialty=None, status=None, overrides=None` | Generates a pancake chef with specialty, certifications, experience, languages and status. |
| **Generate Pancake Customer** | `shop=None, name=None, customer_type=None, status=None, overrides=None` | Generates a pancake customer with type, contact, preferences, history and status. |
| **Generate Pancake Product** | `shop=None, name=None, pancake_type=None, topping=None, size=None, price=None, overrides=None` | Generates a pancake product with type, topping, size, price, cost, margin and calories. |
| **Generate Pancake Order** | `shop=None, product=None, customer=None, items_count=None, order_date=None, discount_percent=None, status=None, overrides=None` | Generates a pancake order with item count, subtotal, discount, delivery, VAT and total. |
| **Generate Pancake Delivery** | `shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None` | Generates a pancake delivery with distance, timing, fee, tip and status. |
| **Generate Pancake Combo** | `shop=None, product=None, name=None, side=None, drink=None, price=None, combo_date=None, status=None, overrides=None` | Generates a pancake combo with side, drink, price, cost, margin, VAT and total. |
| **Generate Pancake Catering Order** | `shop=None, customer=None, event_date=None, guests=None, per_guest=None, discount_percent=None, status=None, overrides=None` | Generates a pancake catering order with guests, per-guest price, discount, VAT and total. |
| **Generate Pancake Quality Check** | `shop=None, product=None, inspector=None, check_date=None, status=None, overrides=None` | Generates a pancake quality check with temperature, defects, score, grade, passed and status. |
| **Generate Pancake Shop Invoice** | `shop=None, order=None, delivery=None, combo=None, catering_order=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled pancake-shop invoice from orders, deliveries, combos and catering orders. |

### 270. HRTech Platforms — `HRTechPlatformDataGenerator`

HR technology platforms, consultants, customers, job requisitions, candidates, applications, payroll runs, subscriptions, compliance audits and invoices.

**Import:** `Library    Libraries/Utilities/DataGenerators/Technology/HRTechPlatformDataGenerator.py`

**Example:**

```robot
    ${platform}=    Generate HRTech Platform    city=Riyadh
    ${requisition}=    Generate HRTech Job Requisition    openings=3    posting_fee=750
    ${payroll}=    Generate HRTech Payroll Run    employees_count=50
```

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Get HRTech Modules** | — | Returns supported HR technology platform modules. |
| **Get HRTech Plans** | — | Returns supported HR technology subscription plans. |
| **Generate HRTech Platform** | `name=None, city=None, status=None, overrides=None` | Generates an HR-tech platform with modules, plans, features, integrations and status. |
| **Generate HRTech Consultant** | `platform=None, name=None, specialty=None, status=None, overrides=None` | Generates an HR-tech consultant with specialty, certifications, experience, languages and rate. |
| **Generate HRTech Customer** | `platform=None, name=None, customer_type=None, status=None, overrides=None` | Generates an HR-tech customer with company details, employees, spend, modules and status. |
| **Generate HRTech Job Requisition** | `platform=None, customer=None, title=None, department=None, location=None, openings=None, salary_per_hire=None, posting_fee=None, status=None, overrides=None` | Generates a job requisition with openings, salary budget, posting fee and status. |
| **Generate HRTech Candidate** | `platform=None, name=None, target_title=None, experience_years=None, source=None, status=None, overrides=None` | Generates a candidate with target title, experience, salary expectations, rating and contacts. |
| **Generate HRTech Application** | `platform=None, requisition=None, candidate=None, application_date=None, stage=None, match_score=None, status=None, overrides=None` | Generates a job application with stage, match score, interview score, fee and status. |
| **Generate HRTech Payroll Run** | `platform=None, customer=None, pay_period=None, employees_count=None, gross_total=None, deductions_total=None, status=None, overrides=None` | Generates a payroll run with gross, deductions, net pay, employer contributions and service fee. |
| **Generate HRTech Subscription** | `platform=None, customer_name=None, plan=None, months=None, employees=None, start_date=None, status=None, overrides=None` | Generates an HR-tech subscription with plan, employees, discount, VAT and total. |
| **Generate HRTech Compliance Audit** | `platform=None, customer=None, consultant=None, framework=None, audit_date=None, controls_failed=None, status=None, overrides=None` | Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total. |
| **Generate HRTech Platform Invoice** | `platform=None, subscription=None, job_requisition=None, payroll_run=None, compliance_audit=None, application=None, discount_percent=None, status=None, overrides=None` | Generates a reconciled HR-tech invoice from subscriptions, requisitions, payroll runs, audits and applications. |

## Return value conventions

- Generator keywords return a `dict`; list/getter keywords return a `list` or scalar metadata.
- Most generated dictionaries include an ID and a human-readable code/reference (for example `vessel_id`, `registration_number`, `quote_number`, `booking_reference`).
- Monetary amounts use `SAR` and include `currency`; totals include VAT where applicable.
- Dates are ISO-8601 strings (`YYYY-MM-DD`) and timestamps are UTC ISO-8601 strings ending in `Z`.
- `Get *` keywords return the supported domain values (types, categories, packages, plans) so tests can loop over valid options.
