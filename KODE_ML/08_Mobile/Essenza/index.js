/**
 * @format
 */

import { AppRegistry } from 'react-native';
import App from './App';
import { name as appName } from './app.json';

// A | Entrypoint Android. Nama komponen dari app.json harus cocok dengan nama di MainActivity.kt.
AppRegistry.registerComponent(appName, () => App);
