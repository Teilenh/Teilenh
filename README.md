<h1 align="center">OTP Linux</h1>

<p align="center">
  <a href="#ws-rice"><img alt="01 · sway" src="https://img.shields.io/badge/01-sway-8bd5e6?style=flat-square&amp;labelColor=172130"></a>
  <a href="#ws-projects"><img alt="02 · projects" src="https://img.shields.io/badge/02-projects-bac6d7?style=flat-square&amp;labelColor=172130"></a>
  <a href="#ws-lab"><img alt="03 · lab" src="https://img.shields.io/badge/03-lab-bac6d7?style=flat-square&amp;labelColor=172130"></a>
  <a href="#ws-activity"><img alt="04 · git" src="https://img.shields.io/badge/04-git-bac6d7?style=flat-square&amp;labelColor=172130"></a>
</p>

<a name="ws-rice"></a>

**Au départ, je voulais juste personnaliser mon bureau. Maintenant, je construis l’image Fedora qui va avec.**

J’étudie l’administration système. J’ai découvert Linux par le ricing, en peaufinant mes raccourcis Sway, ma config Waybar et mes menus Rofi. Aujourd’hui, je veux retrouver tout ça dès le premier démarrage après une réinstallation.

En ce moment, je travaille surtout sur les images OCI de Fedora. J’utilise Podman pour les conteneurs et Toolbx pour mes environnements de travail. En parallèle, j’approfondis le réseau et j’explore Terraform et Puppet pour automatiser l’administration de mes machines.

<details>
<summary><b>EN</b> · Read in English</summary>

**I started out tweaking my desktop. Now I build the Fedora image that goes with it.**

I’m a systems administration student. I got into Linux through ricing, tweaking my Sway keybindings, Waybar config and Rofi menus. These days, I want all of it back on the first boot after a reinstall.

I like automating routine admin tasks. Right now I’m working on Fedora OCI images, using Podman and Toolbx, and learning more about networking and infrastructure as code with Terraform and Puppet.

**Current project** · I’m setting up Terraform so I can recreate resources in my Proxmox lab from version-controlled HCL files.

| Project | Where it stands |
| --- | --- |
| [custom-sericea][sericea] | **Active development.** My daily driver, a Fedora Sway Atomic image built from the uBlue template with my desktop configuration baked in. |
| [tm-server-oci][tm] | **Up and running.** I adapted a Dockerfile into a Containerfile that packages a Trackmania 2020 server, PyPlanet and MariaDB together. |
| [ubiquitous-system][docs] | **Updated occasionally.** My notes on Proxmox VE, storage and the services I host. |
| [Web-CV][cv] | **Finished.** My Hugo portfolio, with a Nord-inspired palette and a layout borrowed from my Linux desktop. |

**My setup** · I run custom-sericea on my desktop, PikaOS on my laptop and Proxmox VE on a repurposed PC. The lab hosts Pi-hole, SearXNG, Nginx with Cloudflare Tunnel, Prometheus, Grafana, personal Python projects, websites and game servers including Trackmania 2020, BeamMP and Minecraft.

</details>

<a name="ws-projects"></a>

## `~/projects`

**En cours · Terraform**

Je prépare l’intégration de Terraform à mon homelab. Je veux pouvoir recréer mes ressources Proxmox à partir de fichiers HCL versionnés.

| Dépôt · CI / Git | Où j’en suis |
| --- | --- |
| [custom-sericea][sericea]<br>[![Build Fedora][ci-fedora]][runs-fedora] | **Développement actif** · Mon image Fedora Sway Atomic (Sericea), basée sur le template uBlue. J’y intègre mes paquets et ma config Sway, Waybar et Rofi. Je l’utilise au quotidien. |
| [tm-server-oci][tm]<br>[![Build Trackmania][ci-tm]][runs-tm] | **En service** · J’ai adapté un Dockerfile en Containerfile pour regrouper le serveur Trackmania 2020, PyPlanet et MariaDB dans une image OCI. Depuis, ça tourne tout seul. |
| [ubiquitous-system][docs]<br>[![Dernier commit][git-docs]][history] | **Mises à jour ponctuelles** · Mes notes sur Proxmox VE, le stockage et les services que j’héberge. Je les complète au fil des changements. |
| [Web-CV][cv]<br>[![Déploiement Hugo][ci-hugo]][runs-hugo] | **Terminé** · Mon CV et portfolio sous Hugo. J’y ai repris l’esthétique de mon bureau Linux et une palette inspirée de Nord. |

<a name="ws-lab"></a>

## `~/homelab`

J’ai récupéré un vieux PC pour en faire mon hôte **Proxmox VE**. J’y fais tourner mes services dans des conteneurs LXC et des VM.

| Usage | Ce que j’administre |
| --- | --- |
| Services | Pi-hole · SearXNG |
| Reverse proxy et tunnel | Nginx · Cloudflare Tunnel (`cloudflared`) |
| Monitoring | Prometheus · Grafana |
| Projets perso | Applications Python et pages web |
| Serveurs de jeux | Trackmania 2020 · BeamMP · Minecraft, entre autres |

<details>
<summary><b>Mes machines et outils</b> · Machines &amp; tools</summary>

| | |
| --- | --- |
| Desktop | [custom-sericea][sericea] · Sway · Waybar · Rofi |
| Laptop | PikaOS (Debian) |
| Virtualisation | Proxmox VE · KVM · LXC |
| Conteneurs | Podman · Toolbx · OCI |
| Shell & scripts | Zsh · Bash · Python |
| Autres OS / Other systems | Debian · Alpine Linux · Windows Server |

</details>

<a name="ws-activity"></a>

## `~/activity`

[![Contributions GitHub · GitHub contributions][activity-chart]][contributions]

<!-- Lors du renommage du compte, remplacer l’ancien identifiant dans les liens ci-dessous. -->
[sericea]: https://github.com/Teilenh/custom-sericea
[tm]: https://github.com/Teilenh/tm-server-oci
[docs]: https://github.com/Teilenh/ubiquitous-system
[cv]: https://github.com/Teilenh/Web-CV
[runs-fedora]: https://github.com/Teilenh/custom-sericea/actions/workflows/build.yml
[runs-tm]: https://github.com/Teilenh/tm-server-oci/actions/workflows/build.yml
[runs-hugo]: https://github.com/Teilenh/Web-CV/actions/workflows/hugo.yml
[history]: https://github.com/Teilenh/ubiquitous-system/commits/main/
[ci-fedora]: https://img.shields.io/github/actions/workflow/status/Teilenh/custom-sericea/build.yml?branch=main&style=flat-square&label=OCI&labelColor=172130
[ci-tm]: https://img.shields.io/github/actions/workflow/status/Teilenh/tm-server-oci/build.yml?branch=main&style=flat-square&label=OCI&labelColor=172130
[ci-hugo]: https://img.shields.io/github/actions/workflow/status/Teilenh/Web-CV/hugo.yml?branch=main&style=flat-square&label=Hugo&labelColor=172130
[git-docs]: https://img.shields.io/github/last-commit/Teilenh/ubiquitous-system?style=flat-square&label=docs&labelColor=172130&color=8bd5e6
[contributions]: https://github.com/Teilenh?tab=overview
[activity-chart]: https://ghchart.rshah.org/11667e/Teilenh
