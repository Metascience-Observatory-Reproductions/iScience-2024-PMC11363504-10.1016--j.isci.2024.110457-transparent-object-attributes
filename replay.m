% Regenerate the middle column group (group 2) of Supplementary Table S2 in MATLAB or GNU Octave.
% MATLAB: rng(42); rand(40, 3). Octave's own seeding differs, so it loads the same
% Mersenne Twister state from mt19937_seed42_state.txt (NumPy RandomState(42)).

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed42_state.txt'));
else
  rng(42);
end
X = rand(40, 3);   % columns: Brightness, Transparency, Color saturation

fid = fopen('table_S2.csv', 'r');
fgetl(fid);                                   % header
pub = zeros(40, 3);
for i = 1:40
  parts = strsplit(fgetl(fid), ',');
  pub(i, :) = str2double(parts(6:8));         % group 2 columns
end
fclose(fid);

names = {'Brightness', 'Transparency', 'Color saturation'};
ok = 0;
for k = 1:3
  hit = abs(round(X(:, k) * 1000) / 1000 - pub(:, k)) < 1e-9;
  fprintf('  %-17s %d of 40 cells reproduced\n', names{k}, nnz(hit));
  ok = ok + nnz(hit);
end
fprintf('%d of 120 published cells reproduced at the printed 3 decimals (MATLAB/Octave).\n', ok);
if ok ~= 120
  exit(1);
end
