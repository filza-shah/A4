# Compiler options
CC = clang
CFLAGS = -Wall -pedantic -std=c99 -fPIC
LDFLAGS = -shared
PYTHON_INCLUDE = /usr/include/python3.11
PYTHON_LIB = /usr/lib/python3.11

# File names
LIBRARY = libphylib.so
WRAPPER = phylib_wrap.o
PYTHON_MODULE = _phylib.so

# Targets
all: $(LIBRARY) $(PYTHON_MODULE)

$(LIBRARY): phylib.o
	$(CC) $(LDFLAGS) -o $@ $^ -lm

$(PYTHON_MODULE): $(WRAPPER)
	$(CC) $(LDFLAGS) -o $@ $^ -L. -L$(PYTHON_LIB) -lpython3.11 -lphylib

phylib.o: phylib.c
	$(CC) $(CFLAGS) -c $< -o $@

$(WRAPPER): phylib_wrap.c
	$(CC) $(CFLAGS) -c $< -I$(PYTHON_INCLUDE) -o $@

clean:
	rm -f $(LIBRARY) $(WRAPPER) $(PYTHON_MODULE) phylib.o


