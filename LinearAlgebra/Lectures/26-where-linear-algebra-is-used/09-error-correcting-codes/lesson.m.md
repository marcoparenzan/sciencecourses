# 26.9 Error-correcting codes and ciphers

**Question.** One bit of a 7-bit word arrives wrong. Which one?

**You need:** 7.2, 6.5.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Detect and correct errors | parity-check matrix over 0 and 1 | null space (7.2) |
| QR codes, discs, space probes | matrices over finite fields | elimination (5.1) |
| Classical matrix ciphers | invertible matrix modulo 26 | inverse (5.5) |
| Sharing a secret among several people | Vandermonde matrix | solve (5.3) |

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
H = [0 0 0 1 1 1 1; 0 1 1 0 0 1 1; 1 0 1 0 1 0 1];
figure('Position', [100 100 700 350])
imagesc([1 7], [0.5 2.5], flipud(H)), axis xy, colormap('viridis')
title('column j is the number j written in binary')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Arithmetic with $1 + 1 = 0$. A valid word satisfies $Hc = 0$. If bit $j$ flips, the received word is $r = c + e_j$ and

$$Hr = He_j = \text{column } j \text{ of } H \tag{1}$$

which spells $j$.

## Compute

```matlab
sent = [0; 1; 1; 0; 0; 1; 1];
received = sent;
received(5) = 1 - received(5);
syndrome = mod(H * received, 2);
position = 4 * syndrome(1) + 2 * syndrome(2) + syndrome(3);
fprintf('syndrome %s: bit %d is wrong\n', show(syndrome, 0), position)
```

```text
syndrome [1 0 1]: bit 5 is wrong
```

## Check

```matlab
check(all(mod(H * sent, 2) == 0), 'a valid word')
check(position == 5, 'bit 5')
received(position) = 1 - received(position);
check(isequal(received, sent), 'corrected')
disp('corrected')
```

```text
corrected
```

### Answer

The fifth: the syndrome is 101, five in binary.

## Limits

This code corrects one error in seven bits; two errors are corrected wrongly.
