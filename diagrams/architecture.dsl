workspace "University Locker System" "Mission 01 - architecture under pressure" {
    model {
        student = person "Student" "Checks capacity, books and presents a registered card."
        admin = person "University Administrator" "Configures sites, inventory and policy."
        operator = person "Locker Operator" "Inspects assigned sites and confirms release."
        identity = softwareSystem "University identity provider" "Verifies a university identity. A test provider stands in during development." "External"
        device = softwareSystem "NFC reader and lock" "Requests authorization and reports physical evidence. Simulated in the prototype." "External"

        lockers = softwareSystem "University Locker System" "Allocates lockers and protects physical custody across locations." {
            web = container "Web application" "Presents role-specific student and staff workflows." "Browser"
            api = container "Locker application" "Coordinates policy, allocation, access, recovery and audit." "FastAPI modular monolith"
            db = container "Authoritative records" "Holds bookings, claims, custody and events." "PostgreSQL" "Store"
            cache = container "Metadata cache" "Caches public location labels only." "Redis" "Store"
        }

        student -> lockers "Checks capacity and manages own bookings"
        admin -> lockers "Configures sites and policy"
        operator -> lockers "Inspects and confirms release"
        student -> device "Presents registered card" "NFC"
        lockers -> identity "Verifies identity"
        device -> lockers "Requests decisions and reports outcomes"

        student -> web "Manages bookings" "HTTPS"
        admin -> web "Configures policy and inventory" "HTTPS"
        operator -> web "Records inspection and release" "HTTPS"
        web -> api "Sends scoped user requests" "HTTPS / JSON"
        api -> identity "Verifies identity via adapter" "Provider protocol TBD"
        device -> api "Requests decisions and reports physical evidence" "Authenticated HTTPS / JSON"
        api -> db "Reads state and commits transactions" "SQL"
        api -> cache "Reads and refreshes public metadata" "Redis protocol"
    }
    views {
        systemContext lockers "Context" {
            include *
            autoLayout lr
        }
        container lockers "Containers" {
            include *
            autoLayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #16324f
                color #ffffff
            }
            element "Software System" {
                background #00675f
                color #ffffff
            }
            element "Container" {
                background #00675f
                color #ffffff
            }
            element "External" {
                background #684791
                color #ffffff
            }
            element "Store" {
                shape Cylinder
                background #25568a
                color #ffffff
            }
        }
    }
}
