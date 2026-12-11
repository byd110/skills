package smoke;

class Rejected {
    void check(@AnyText String any) {
        @EmptyText String narrow = any;    // E-NARROW
        @EmptyText String other = "x";     // E-TEXT
        @EmptyText String space = " ";     // E-SPACE
    }
}
