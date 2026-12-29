# 25.1 The tensor product

**Question.** How many amplitudes describe 10 qubits?

**You need:** 18.1, 3.4. **You get:** how systems are put together.

## The picture

The product of two states is a table of all products of their amplitudes.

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
a = [0.6; 0.8];
b = [1; 2; 2] / 3;
table = a * b';
figure('Position', [100 100 700 400])
imagesc([0.5 2.5], [0.5 1.5], flipud(table)), axis xy, colormap('viridis')
xlabel('state of B'), ylabel('state of A'), title('amplitudes of the pair'), colorbar
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Rule 5.** The space of two systems is the tensor product:

$$|a\rangle\otimes|b\rangle = (a_1b_1, a_1b_2, \dots, a_2b_1, \dots), \qquad \dim = \dim A \cdot \dim B \tag{1}$$

So $n$ qubits need $2^n$ amplitudes.

## Compute

```matlab
pair = kron(a, b);
fprintf('a⊗b = %s\n', show(pair, 3))
fprintf('10 qubits: %d amplitudes; 50 qubits: %s\n', 2 ^ 10, regexprep(sprintf('%.1E', 2 ^ 50), 'E[+]0*', 'E'))
```

```text
a⊗b = [0.2 0.4 0.4 0.267 0.533 0.533]
10 qubits: 1024 amplitudes; 50 qubits: 1.1E15
```

## Check

```matlab
check(numel(pair) == 6 && abs(norm(pair) - 1) < 1e-12, 'a unit vector of length 6')
check(abs(pair(5) - a(2) * b(2)) < 1e-12, 'ordering')
disp('1024 amplitudes for 10 qubits')
```

```text
1024 amplitudes for 10 qubits
```

### Answer

$2^{10} = 1024$.

## Limits

Most vectors of the product space are *not* of the form $a\otimes b$: that is entanglement.

## Exercises

1. $|1\rangle\otimes|0\rangle$ as a vector.
2. Dimension of three qutrits?

### Solutions

1. $(0,0,1,0)$.
2. 27.

## Summary

- Dimensions multiply, they do not add.
