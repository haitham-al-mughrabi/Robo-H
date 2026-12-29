# Test Data Generator Libraries Reference

Reference for the recently added Python test-data libraries under `Libraries/Utilities/DataGenerators/<Category>/`. Every library:

- Uses only the Python standard library plus `robot.api.deco`.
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
| Agriculture & Fisheries | `Libraries/Utilities/DataGenerators/Agriculture/` | 7 |
| Animals | `Libraries/Utilities/DataGenerators/Animals/` | 5 |
| Arts & Media | `Libraries/Utilities/DataGenerators/ArtsAndMedia/` | 16 |
| Business | `Libraries/Utilities/DataGenerators/Business/` | 23 |
| Commerce | `Libraries/Utilities/DataGenerators/Commerce/` | 18 |
| Core & Shared | `Libraries/Utilities/DataGenerators/Core/` | 26 |
| Education | `Libraries/Utilities/DataGenerators/Education/` | 7 |
| Environment | `Libraries/Utilities/DataGenerators/Environment/` | 6 |
| Finance | `Libraries/Utilities/DataGenerators/Finance/` | 15 |
| Food & Beverage | `Libraries/Utilities/DataGenerators/FoodAndBeverage/` | 12 |
| Health & Beauty | `Libraries/Utilities/DataGenerators/HealthAndBeauty/` | 16 |
| Home Services | `Libraries/Utilities/DataGenerators/HomeServices/` | 18 |
| Industrial | `Libraries/Utilities/DataGenerators/Industrial/` | 7 |
| Leisure | `Libraries/Utilities/DataGenerators/Leisure/` | 20 |
| Public Services | `Libraries/Utilities/DataGenerators/PublicServices/` | 8 |
| Science | `Libraries/Utilities/DataGenerators/Science/` | 10 |
| Sports | `Libraries/Utilities/DataGenerators/Sports/` | 18 |
| Technology | `Libraries/Utilities/DataGenerators/Technology/` | 14 |
| Transport | `Libraries/Utilities/DataGenerators/Transport/` | 22 |
| Travel | `Libraries/Utilities/DataGenerators/Travel/` | 8 |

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

## Return value conventions

- Generator keywords return a `dict`; list/getter keywords return a `list` or scalar metadata.
- Most generated dictionaries include an ID and a human-readable code/reference (for example `vessel_id`, `registration_number`, `quote_number`, `booking_reference`).
- Monetary amounts use `SAR` and include `currency`; totals include VAT where applicable.
- Dates are ISO-8601 strings (`YYYY-MM-DD`) and timestamps are UTC ISO-8601 strings ending in `Z`.
- `Get *` keywords return the supported domain values (types, categories, packages, plans) so tests can loop over valid options.
