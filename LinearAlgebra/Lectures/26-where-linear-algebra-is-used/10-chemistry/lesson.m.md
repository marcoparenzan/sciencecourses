# 26.10 Chemistry

**Question.** How many molecules of each kind balance the burning of propane?

**You need:** 7.2, 7.3.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Balance a reaction | atoms × substances | null space (7.3) |
| Independent reactions in a mixture | stoichiometric matrix | rank (6.4) |
| Reaction rates | rate matrix | exponential (15.6) |
| Molecular orbitals | Hamiltonian matrix | eigenvalues (13.2) |
| Molecular vibrations | stiffness and mass | normal modes (16.9) |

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

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
end
```

```matlab
A = [3 0 -1 0; 8 0 0 -2; 0 2 -2 -1];   % rows C, H, O; columns C3H8, O2, CO2, H2O
basis = special_solutions(A);
n = basis(:, 1) / basis(1, 1);
figure('Position', [100 100 700 400])
bar(1:4, n, 'FaceColor', '#2a78d6', 'EdgeColor', 'none')
text(0.8, 1.2, 'C3H8'), text(1.8, 5.2, 'O2'), text(2.8, 3.2, 'CO2'), text(3.8, 4.2, 'H2O')
ylim([0 6]), title('molecules in the balanced reaction')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$n_1\,\mathrm{C_3H_8} + n_2\,\mathrm{O_2} \to n_3\,\mathrm{CO_2} + n_4\,\mathrm{H_2O}$: atoms are conserved, one equation for each element.

$$An = 0 \tag{1}$$

## Compute

```matlab
fprintf('A =\n%s\n', showm(A))
fprintf('n = %s\n', show(n, 2))
```

```text
A =
[ 3  0  -1   0 ]
[ 8  0   0  -2 ]
[ 0  2  -2  -1 ]
n = [1 5 3 4]
```

## Check

```matlab
check(max(abs(A * n)) < 1e-9, 'atoms conserved')
check(max(abs(n - [1; 5; 3; 4])) < 1e-9, '1, 5, 3, 4')
disp('C3H8 + 5 O2 -> 3 CO2 + 4 H2O')
```

```text
C3H8 + 5 O2 -> 3 CO2 + 4 H2O
```

### Answer

$\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$.

## Limits

A null space of dimension 2 or more means that two independent reactions are mixed, and balancing alone does not fix the proportions.
