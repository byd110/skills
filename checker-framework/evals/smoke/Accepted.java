package smoke;

class Accepted {
    void check(@EmptyText String empty) {
        @AnyText String wide = empty;      // E-WIDEN
        @EmptyText String literal = "";    // E-EMPTY
    }
}
