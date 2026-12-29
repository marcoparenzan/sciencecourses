# 26.20 Quantum computing

**Question.** Which two gates create two entangled qubits from 00?

**You need:** 18.4, 18.7, 18.9.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| State of n qubits | vector of 2ⁿ complex amplitudes | unit vectors (18.1) |
| Gates | unitary matrices | composition (18.4) |
| Measurement | projectors | squared amplitudes (18.6) |
| Quantum algorithms | Fourier matrix | quantum Fourier transform (19.4) |

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x * (1 + 4 * eps));     % ties go away from zero, as in the C# lessons
  if any(s == '.'), s = regexprep(s, '\.?0+$', ''); end
  if strcmp(s, '-0'), s = '0'; end
end

function s = show(v, digits)
  s = '[';
  for k = 1:numel(v)
    if k > 1, s = [s ' ']; end
    if nargin < 2          % four decimals, or at most this many
      t = sprintf('%.4f', v(k) + 0);
      if strcmp(t, '-0.0000'), t = '0.0000'; end
    else
      t = num(v(k), digits);
    end
    s = [s t];
  end
  s = [s ']'];
end
```

```matlab
s = sqrt(0.5);
H = [s s; s -s];
first = zeros(4, 4);                      % H on the first qubit, nothing on the second
for i = 0:3
  for j = 0:3
    if mod(i, 2) == mod(j, 2), first(i + 1, j + 1) = H(floor(i / 2) + 1, floor(j / 2) + 1); end
  end
end
cnot = [1 0 0 0; 0 1 0 0; 0 0 0 1; 0 0 1 0];
state = cnot * (first * [1; 0; 0; 0]);
figure('Position', [100 100 700 400])
bar(0:3, state .* state, 'FaceColor', '#2a78d6', 'EdgeColor', 'none')
xlabel('outcome: 00, 01, 10, 11'), ylabel('probability'), ylim([0 1])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A Hadamard on the first qubit, then a controlled NOT:

$$|00\rangle \;\to\; \tfrac{1}{\sqrt2}\big(|00\rangle + |10\rangle\big) \;\to\; \tfrac1{\sqrt2}\big(|00\rangle + |11\rangle\big) \tag{1}$$

The result is not a product of one state per qubit: the two are **entangled**.

## Compute

```matlab
amplitudes = [state(1) state(2); state(3) state(4)];
singular = svd(amplitudes);
fprintf('amplitudes %s\n', show(state, 4))
fprintf('singular values of the 2x2 table: %s\n', show(singular, 4))
```

```text
amplitudes [0.7071 0 0 0.7071]
singular values of the 2x2 table: [0.7071 0.7071]
```

## Check

```matlab
check(abs(state(1) - s) < 1e-12 && abs(state(4) - s) < 1e-12 && state(2) == 0 && state(3) == 0, 'Bell state')
check(sum(singular > 1e-9) == 2, 'two singular values: entangled')
disp('entangled')
```

```text
entangled
```

### Answer

A Hadamard gate followed by a controlled NOT.

## Limits

A simulation like this needs memory that doubles with each qubit.
