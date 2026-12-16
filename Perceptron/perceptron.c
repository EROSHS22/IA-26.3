// Perceptrón simple entrenado con la regla de aprendizaje de Rosenblatt.
// Aprende AND y OR, y muestra que XOR no converge porque no es linealmente separable.
#include <stdio.h>

#define NUMBER_OF_SAMPLES 4
#define NUMBER_OF_INPUTS 2
#define MAX_EPOCHS 100
#define LEARNING_RATE 0.1

typedef struct {
    double weights[NUMBER_OF_INPUTS];
    double bias;
} Perceptron;

static const double INPUTS[NUMBER_OF_SAMPLES][NUMBER_OF_INPUTS] = {
    {0, 0}, {0, 1}, {1, 0}, {1, 1}
};

int predict(const Perceptron *perceptron, const double *input);
int train(Perceptron *perceptron, const int *expected_outputs);
void report(const char *gate_name, const int *expected_outputs);

int main(void) {
    const int and_outputs[NUMBER_OF_SAMPLES] = {0, 0, 0, 1};
    const int or_outputs[NUMBER_OF_SAMPLES] = {0, 1, 1, 1};
    const int xor_outputs[NUMBER_OF_SAMPLES] = {0, 1, 1, 0};

    report("AND", and_outputs);
    report("OR", or_outputs);
    report("XOR", xor_outputs);
    return 0;
}

void report(const char *gate_name, const int *expected_outputs) {
    Perceptron perceptron = {{0.0, 0.0}, 0.0};
    int epochs = train(&perceptron, expected_outputs);

    printf("== %s\n", gate_name);
    if (epochs < 0) {
        printf("No convergió en %d épocas (no es linealmente separable)\n", MAX_EPOCHS);
    } else {
        printf("Convergió en %d épocas\n", epochs);
    }
    printf("Pesos: w1=%.2f w2=%.2f bias=%.2f\n",
           perceptron.weights[0], perceptron.weights[1], perceptron.bias);

    for (int sample = 0; sample < NUMBER_OF_SAMPLES; sample++) {
        printf("  %.0f %.0f -> %d (esperado %d)\n",
               INPUTS[sample][0], INPUTS[sample][1],
               predict(&perceptron, INPUTS[sample]), expected_outputs[sample]);
    }
    printf("\n");
}

// Devuelve las épocas que tardó en no cometer errores, o -1 si no lo logró.
int train(Perceptron *perceptron, const int *expected_outputs) {
    for (int epoch = 1; epoch <= MAX_EPOCHS; epoch++) {
        int errors = 0;
        for (int sample = 0; sample < NUMBER_OF_SAMPLES; sample++) {
            int error = expected_outputs[sample] - predict(perceptron, INPUTS[sample]);
            if (error == 0) continue;

            errors++;
            for (int input = 0; input < NUMBER_OF_INPUTS; input++) {
                perceptron->weights[input] += LEARNING_RATE * error * INPUTS[sample][input];
            }
            perceptron->bias += LEARNING_RATE * error;
        }
        if (errors == 0) return epoch;
    }
    return -1;
}

int predict(const Perceptron *perceptron, const double *input) {
    double sum = perceptron->bias;
    for (int index = 0; index < NUMBER_OF_INPUTS; index++) {
        sum += perceptron->weights[index] * input[index];
    }
    return sum >= 0 ? 1 : 0;
}
