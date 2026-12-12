# Anthracite Bordeaux

Deux presets additionnels, sans suppression des anciens thèmes :

```sh
apply-theme anthracite-bordeaux-dark
apply-theme anthracite-bordeaux-light
```

Ils sont disponibles dans le sélecteur `Super+T`. Le bouton Light Mode de DMS
bascule entre les deux variantes tant que cette famille est sélectionnée.
La police Lilex est conservée. Une application manuelle du preset sélectionne
son fond abstrait assorti dans `~/Pictures/Wallpapers/anthracite-bordeaux-*.jpg`.
Le bouton clair/sombre DMS sélectionne lui aussi le fond assorti. Il reste
possible de remplacer le fond dans DMS ou de modifier les associations dans
`wallpapers/anthracite-bordeaux-{dark,light}.env`. L'ancien fond Gruvbox n'est
pas supprimé.

Le prompt Starship associé reprend `[utilisateur@machine chemin]$`.
Son template séparé, `anthracite-bordeaux-starship.toml.tmpl`, n'est utilisé
que par les deux nouveaux presets. Le template des anciens prompts est intact.

## Revenir au thème précédent

Le thème actif avant l'installation était Gruvbox Soft Dark :

```sh
apply-theme gruvbox-soft-dark
```

Cette commande restaure la palette et le prompt Gruvbox. DMS rebascule alors
entre Gruvbox Soft Dark et Gruvbox Soft Light.

La sauvegarde antérieure à l'installation se trouve dans :

```text
~/.local/state/theme-backups/before-anthracite-bordeaux-20261101-171656/
```

`previous.env` conserve le preset précédent ; `configuration.tar.gz` contient
les fichiers de configuration concernés avant modification. Éviter de restaurer
l'archive entière après d'autres changements : extraire seulement les fichiers
nécessaires pour ne pas écraser des modifications plus récentes.

## Organisation

- `presets/anthracite-bordeaux-{dark,light}.env` : palettes partagées.
- `dms-anthracite-bordeaux-pair.json` : les deux variantes pour DMS.
- `~/.config/DankMaterialShell/themes/desktop-palette/theme.json` : thème DMS
  actif, alimenté par `apply-theme`.
- `dms-theme-sync` : lit le mode DMS actif via IPC, sans renvoyer le mode à
  DMS (`APPLY_THEME_SYNC_DMS=0`). Il relit le mode après génération pour respecter
  le dernier toggle, même si plusieurs changements surviennent pendant le rendu.
  Le fond d'écran assorti suit la palette.
- `anthracite-bordeaux-vivaldi.json.tmpl` : génère des thèmes Vivaldi
  importables, avec surfaces neutres, barre bordeaux et sélections roses.
  **L'interface Vivaldi doit rester sur son vrai thème sombre, indépendamment
  du PC** : sélectionner `anthracite-bordeaux-dark` et désactiver la planification
  (`vivaldi.theme.schedule.enabled = 0`). `apply-theme` ne modifie plus le profil
  du navigateur et ne génère plus de CSS d'interface. Les anciennes surcharges
  de couleurs ont été retirées ; les autres personnalisations sont conservées.
- `~/.local/share/themes/Anthracite-Bordeaux-{Dark,Light}` : deux thèmes GTK
  locaux qui importent les variantes natives d'Adwaita. Le changement de nom
  via GSettings permet aux applications déjà ouvertes de détecter le mode.
  Les fichiers GTK 3/4 reçoivent aussi la préférence dark/light correspondante.
- `~/.config/nvim/lua/ugzher/core/theme-preview.lua` : coloration Neovim,
  avec mots-clés roses, fonctions cyan et types dorés. Les propriétés utilisent
  un rose grisé ; les variables locales et `this` restent neutres. Les décorateurs
  NestJS et les imports sont rouges, les instructions Docker bordeaux.
  Pour TS/JS, la couleur sémantique des fonctions/méthodes est transparente :
  Tree-sitter garde ainsi la distinction entre fonction et décorateur, même
  lorsque tsgo rapporte les deux comme des fonctions.

Les fichiers terminal suivis par mise (dont Starship et Neovim) peuvent être
propagés aux serveurs par l'historique partagé. Cela ne déploie pas le bureau
Niri/DMS sur les serveurs.
