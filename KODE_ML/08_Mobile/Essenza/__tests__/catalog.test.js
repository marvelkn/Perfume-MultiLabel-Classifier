import catalog from '../src/assets/catalog/compounds.json';
import demoCatalog from '../src/assets/catalog/demo-compounds.json';
import { compounds, demoSource, isOutsideDataset } from '../src/domain/catalog';

test('frozen dataset catalog preserves unique structure identities', () => {
  expect(catalog.version).toBe(1);
  expect(catalog.count).toBe(6686);
  expect(catalog.compounds).toHaveLength(catalog.count);
  expect(new Set(catalog.compounds.map(item => item.smiles)).size).toBe(catalog.count);
  for (const name of ['Vanillin', 'Linalool', 'Geraniol']) {
    const matches = catalog.compounds.filter(item => item.name === name);
    expect(matches).toHaveLength(1);
    expect(matches[0].smiles).toBeTruthy();
  }
});

test('the selectable catalog contains only the external demo asset', () => {
  expect(demoSource).toBe(demoCatalog.source);
  expect(compounds).toEqual(demoCatalog.compounds);
  expect(compounds.length).toBeGreaterThan(0);
  expect(new Set(compounds.map(item => item.id)).size).toBe(compounds.length);
  expect(new Set(compounds.map(item => item.smiles)).size).toBe(compounds.length);
  expect(compounds.every(item => isOutsideDataset(item.smiles))).toBe(true);
  expect(isOutsideDataset(catalog.compounds[0].smiles)).toBe(false);
});
