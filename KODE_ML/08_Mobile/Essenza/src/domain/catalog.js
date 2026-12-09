import catalog from '../assets/catalog/compounds.json';
import demoCatalog from '../assets/catalog/demo-compounds.json';

// B | Pembanding struktur data penelitian. Pemilih senyawa memakai katalog demo Sharma secara terpisah.
const datasetStructures = new Set(catalog.compounds.map(item => item.smiles));

// B | Katalog demo yang sama dengan pencarian lokal di API.
export const compounds = demoCatalog.compounds;
export const demoSource = demoCatalog.source;

export const isOutsideDataset = smiles => Boolean(smiles) && !datasetStructures.has(smiles);
