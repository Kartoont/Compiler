enum State { OFF, ON };

struct Device {
    enum State st;
};

int main() {
    struct Device d = { ON };
    return d.st;  // verwacht 1
}