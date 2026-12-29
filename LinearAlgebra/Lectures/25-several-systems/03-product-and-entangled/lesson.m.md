# 25.3 Product states and entangled states

**Question.** Is $(|00\rangle + |11\rangle)/\sqrt2$ a state of qubit A together with a state of qubit B?

**You need:** 25.1, 11.1. **You get:** the test for entanglement.

## The picture

Arrange the four amplitudes in a $2\times2$ table. A product state has a table of rank 1.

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
```

```matlab
s = sqrt(0.5);
product = [s; s] * [1 0];
bell = [s 0; 0 s];
figure('Position', [100 100 800 350])
subplot(1, 2, 1), imagesc([0.5 1.5], [0.5 1.5], flipud(product)), axis xy, caxis([0 1]), colormap('viridis'), axis equal, title('product: rank 1')
subplot(1, 2, 2), imagesc([0.5 1.5], [0.5 1.5], flipud(bell)), axis xy, caxis([0 1]), colormap('viridis'), axis equal, title('entangled: rank 2')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$|\psi\rangle = \sum_{ij} c_{ij}|i\rangle|j\rangle \text{ is a product} \iff c_{ij} = a_ib_j \iff \operatorname{rank}C = 1 \tag{1}$$

For two qubits: $\det C = 0$.

## Compute

```matlab
fprintf('det of the product table %s, of the Bell table %s\n', num(det(product), 3), num(det(bell), 3))
```

```text
det of the product table 0, of the Bell table 0.5
```

## Check

```matlab
check(rank(product) == 1 && rank(bell) == 2, 'ranks')
disp('entangled')
```

```text
entangled
```

### Answer

No: its table has rank 2, so no $a$ and $b$ give it.

## Limits

This test is for pure states of two parts; for mixtures and many parts it is much harder.

## Exercises

1. Is $(|00\rangle+|01\rangle+|10\rangle+|11\rangle)/2$ entangled?
2. And with a minus on $|11\rangle$?

### Solutions

1. No: $|+\rangle|+\rangle$.
2. Yes: the determinant is not zero.

## Summary

- Entangled = amplitude table of rank above 1.
