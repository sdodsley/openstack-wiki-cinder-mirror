---
title: "CrossProjectLiaisons"
source: https://wiki.openstack.org/wiki/CrossProjectLiaisons
wayback: https://web.archive.org/web/20260826175842/https://wiki.openstack.org/wiki/CrossProjectLiaisons
content_first_captured: 2026-08-26
content_last_captured: 2026-08-26
wiki_revision_id: 187872
distinct_versions_archived: 17
---

# CrossProjectLiaisons

Many of our cross-project teams need focused help for communicating with the other project teams. This page lists the people who have volunteered for that work.

## Oslo

There are far more projects consuming code from Oslo libraries than we have Oslo contributors. That means it is not possible for the Oslo team to keep track of how every project is using Oslo code. We are asking for one person from each project to serve as a liaison between the project and Oslo, to let us know when they are having issues with a library, and to assist with work like migrating off deprecated features.

- The liaison should be active in the project and familiar with the project-specific requirements for having patches accepted, but does not need to be a core reviewer or the PTL.
- The liaison should be prepared to assist with writing and reviewing patches in their project as libraries are adopted, and with discussions of API changes to the libraries to make them easier to use within the project.
- Liaisons should pay attention to [Oslo] tagged messages on the openstack-dev mailing list.
- It is also useful for liaisons to be able to attend the Oslo team meeting ([Meetings/Oslo](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Meetings/Oslo)) to participate in discussions and raise issues for real-time discussion.

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Barbican | Douglas Mendizábal | dmendiza[m] |
| Ceilometer | Julien Danjou | jd__ |
| Cinder | Jay Bryant | jungleboyj |
| Cloudkitty | Christophe Sauthier | huats |
| Congress | Eric Kao | ekcs |
| Cue | Min Pae | sputnik13 |
| Cyborg | Shaohe Feng | shaohe_feng |
| Designate | Michael Johnson | johnsom |
| Freezer | Saad Zaher | szaher |
| Glance | Abhishek Kekane | akekane |
| Heat | Thomas Herve | therve |
| Horizon | Ivan Kolodyazhny | e0ne |
| I18n | Frank Kloeker | eumel8 |
| Ironic |  |  |
| Keystone | Douglas Mendizábal | dmendiza[m] |
| Manila | Thomas Bechtold | toabctl |
| Mistral | Dougal Matthews | d0ugal |
| Murano | Rong Zhu | zhurong |
| Neutron | Bernard Cafarelli | bcafarel |
| Nova | Stephen Finucane | stephenfin |
| [Octavia](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Octavia) | Michael Johnson | johnsom |
| Placement | Chris Dent | cdent |
| Qinling | Lingxian Kong | kong |
| Rally | Andrey Kurilin | andreykurilin |
| Sahara | Telles Nobrega, Shu Yingya | tellesnobrega, shuyingya |
| Senlin | Yanyan Hu | Yanyanhu |
| Swift |  |  |
| Tricircle | Chaoyi Huang | joehuang |
| TripleO | Ben Nemec | bnemec |
| Trove | Lingxian Kong | lxkong |
| Zaqar | Flavio Percoco | flaper87 |
| Zun | Hongbin Lu | hongbin |

## Release management

The Release Management Liaison is responsible for communication with the Release Management team. Its tasks are described in the project team guide: <http://docs.openstack.org/project-team-guide/release-management.html> . That task has been traditionally filled by the PTL, but they may now delegate this task if they wish.

- By default, the liaison will be the PTL.
- The liaison may further delegate work to other subject matter experts

The liaisons list is now being maintained in the [governance repo here](https://opendev.org/openstack/governance/src/branch/master/reference/projects.yaml). If you want to add/update liaison info, please submit a patch to the governance repository.

## QA

There are now more projects that are being tested by Tempest, and Grenade or a part deployable by Devstack than we have QA contributors. That means we are going to need your help to keep on top of everything. We are asking for one person from each project to serve as a liaison between the project and QA, and to assist with integrating changes as we move forward.

The liaison should be a core reviewer for the project, but does not need to be the PTL. The liaison should be prepared to assist with writing and reviewing patches that interact with their project, and with discussions of changes to the QA projects to make them easier to use within the project.

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Barbican | Douglas Mendizábal | dmendiza[m] |
| Ceilometer | Chris Dent | cdent |
| Cinder | Scott DAngelo and Ivan Kolodyazhny | scottda and e0ne |
| Congress | Eric Kao | ekcs |
| Cyborg | Chenke | chenker |
| Freezer | Guillermo Garcia | m3mo |
| Glance | Abhishek Kekane | abhishekk |
| Heat | Steve Baker | stevebaker |
| Horizon | Ivan Kolodyazhny | e0ne |
| Ironic |  |  |
| Keystone | Douglas Mendizábal | dmendiza[m] |
| Manila | Dustin Schoenbrun | dustins |
| Murano | Rong Zhu | zhurong |
| Neutron | Slawek Kaplonski | slaweq |
| Nova | Ghanshyam Mann | gmann |
| Oslo | Davanum Srinivas | dims |
| Qinling | Lingxian Kong | kong |
| Sahara | Luigi Toscano | tosky |
| Senlin | Haiwei Xu | haiwei-xu |
| Swift | Thiago da Silva | tdasilva |
| Trove | Lingxian Kong | lxkong |
| Zaqar | Fei Long Wang | flwang |
| Zun | Hongbin Lu | hongbin |

## Documentation

The OpenStack Documentation is centralized on docs.openstack.org but often there's a need for specialty information when reviewing patches or triaging doc bugs. A doc liaison should be available to triage doc bugs when the docs team members don't know enough to triage accurately, and be added to doc reviews that affect your project. You'd be notified through email when you're added either to a doc bug or a doc review. We also would appreciate attendance at the [weekly doc team meeting](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Meetings/DocTeamMeeting), We meet weekly in #openstack-meeting every Wednesday at alternating times for different timezones:

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Barbican | Douglas Mendizábal | dmendiza[m] |
| Ceilometer | Ildiko Vancsa | ildikov |
| Cinder | Jay Bryant | jungleboyj |
| Congress | Aimee Ukasick | aimeeu |
| Cyborg | Yumeng Bao | Yumeng |
| Designate | Omer Schwartz | oschwart |
| Freezer | Guillermo Garcia | m3mo |
| Heat | Rabi Mishra | ramishra |
| Horizon | Ivan Kolodyazhny | e0ne |
| I18n | Frank Kloeker | eumel8 |
| Ironic | Julia Kreger | TheJulia |
| Keystone | Douglas Mendizábal | dmendiza[m] |
| Kolla | Michal Nasiadka | nasiadka |
| Magnum | Dale Smith | dalees |
| Manila | Tom Barron | tbarron |
| Mistral | Dougal Matthews | d0ugal |
| Murano | Rong Zhu | zhurong |
| Neutron | Akihiro Motoki | amotoki |
| Nova | Stephen Finucane | stephenfin |
| Octavia | Michael Johnson | johnsom |
| OpenStack-Ansible | Amy Marrich | spotz |
| Ops | Robert Starmer |  |
| Oslo | Stephen Finucane | stephenfin |
| Puppet OpenStack | Emilien Macchi | EmilienM |
| Qinling | Lingxian Kong | kong |
| Rally | Boris Pavlovic | boris-42 |
| Sahara | Telles Nobrega and Luigi Toscano | tellesnobrega, tosky |
| Senlin | Cindia Blue | lixinhui |
| Swift | John Dickinson | notmyname |
| Tripleo | Steven Hardy | shardy |
| Trove | Lingxian Kong | lxkong |
| Watcher | Prudhvi Rao Shedimbi | pshedimb |
| Zaqar | Fei Long Wang | flwang |
| Zun | Hongbin Lu | hongbin |

## Stable Branch

The Stable Branch Liaison is responsible for making sure backports are proposed for critical issues in their project, and make sure proposed backports are reviewed. They are also the contact point for stable branch release managers around point release times.

- By default, the liaison will be the PTL.
- The Stable Branch Liaison is considered a contributor to the Release Cycle Management Program and therefore is allowed to vote in its PTL election.
- The liaison may further delegate work to other subject matter experts

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Barbican | Douglas Mendizábal | dmendiza[m] |
| Ceilometer | Eoghan Glynn | eglynn |
| Cinder | Jay Bryant | jungleboyj |
| Congress | Masahito Muroi | masahito |
| Cyborg | Yumeng Bao | Yumeng |
| Freezer | Saad Zaher | szaher |
| Glance |  |  |
| Heat | Zane Bitter | zaneb |
| Horizon | Akihiro Motoki | amotoki |
| Ironic | Dmitry Tantsur | dtantsur |
| Keystone | Douglas Mendizábal | dmendiza[m] |
| Manila | Goutham Pacha Ravi | gouthamr |
| Mistral | Dougal Matthews | d0ugal |
| Murano | Rong Zhu | zhurong |
| Neutron | Brian Haley | haleyb |
| Nova | Lee Yarwood | lyarwood |
| Octavia | Michael Johnson | johnsom |
| Placement | Matt Riedemann | mriedem |
| Qinling | Lingxian Kong | kong |
| Sahara | Telles Nobrega | tellesnobrega |
| Senlin | Qiming Teng | Qiming |
| Swift | Matthew Oliver | mattoliverau |
| Trove | Lingxian Kong | lxkong |
| Watcher | David Tardivel | dtardivel |
| Zaqar | Fei Long Wang | flwang |
| Zun | Hongbin Lu | hongbin |

## Vulnerability management

The Vulnerability Management Team needs domain specialists to help assessing the impact of reported issues, coordinate the development of patches, review proposed patches and propose backports. The liaison should be familiar with the [Vulnerability Management process](https://security.openstack.org/vmt-process.html) and embargo rules, and have a good grasp of security issues in software design.

- The liaison should be a core reviewer for the project, but does not need to be the PTL.
- By default, the liaison will be the PTL unless explicitly listed.
- The liaison is the first line of contact for the Vulnerability Management team members
- The liaison is considered a contributor to the Release Cycle Management Program and therefore is allowed to vote in election its PTL
- The liaison may further delegate work to other subject matter experts
- The liaison maintains the members of the project's core security review team in Launchpad or StoryBoard (reviewers who will be given access to embargoed vulnerabilities by the VMT)
- If the project has multiple core security review teams for different deliverables they should be listed together in the appropriate column.

**The liaisons are maintained on the [Governance repository.](https://opendev.org/openstack/governance/src/branch/master/reference/projects.yaml)**

## API-SIG

The [API-SIG](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/API_SIG) seeks API subject matter experts for each project to communicate plans for API updates, review API guidelines with their project's view in mind, and review the API-SIG guidelines as they are drafted. The liaison should be familiar with the project's REST API design and future planning for changes to it.

The members of the [API-SIG Cross-Project Liaisons](http://specs.openstack.org/openstack/api-sig/liaisons.html) are maintained in our repo. If you want to read the entire list of CPLs or add/remove yourself from the list, you'll need to update the [liaisons.json](http://git.openstack.org/cgit/openstack/api-sig/tree/doc/source/liaisons.json) file. If you don't want to make the update yourself, please ask in #openstack-sdks on IRC and someone can make the change for you.

## Logging Working Group

The [Log Working Group](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/LogWorkingGroup) seeks experts for each project to assist with making the logging in projects match the new [Logging Guidelines](http://specs.openstack.org/openstack/openstack-specs/specs/log-guidelines.html)

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Ironic |  |  |
| Oslo | Doug Hellmann | dhellmann |
| Nova | John Garbutt | johnthetubaguy |
| Murano | Rong Zhu | zhurong |
| Sahara | Telles Nobrega | tellesnobrega |

## Infra

These are the project specific groups of people that Infra will look to ACK changes to that project's test configuration. Changes to project-config and devstack-gate should be +1'd by these groups when they are related to their project. Note that in an emergency this may not always be possible and Infra will ask for forgiveness but generally we should look for these +1s.

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Congress | Any Congress core reviewer may ACK: Anusha Ramineni, Eric Kao, Tim Hinrichs, Masahito Muroi | ramineni, ekcs, thinrichs, masahito |
| Freezer | Saad Zaher | szaher |
| Glance | Brian Rosmaita | rosmaita |
| I18n | Frank Kloeker | eumel8 |
| Ironic | Dmitry Tantsur | dtantsur |
| Kolla | Any Kolla Core Reviewer may ack an infra change on behalf of the PTL | mnasiadka, bbezak, frickler |
| Neutron | Slawek Kaplonski, YAMAMOTO Takashi | slaweq, yamamoto |
| Documentation | Andreas Jaeger | AJaeger |
| Trove | Lingxian Kong | lxkong |
| Murano | Rong Zhu | zhurong |
| Sahara | Telles Nobrega and Luigi Toscano | tellesnobrega, tosky |
| Fuel | Aleksandra Fedorova, Igor Belikov | bookwar, igorbelikov |
| OpenStack-Ansible | Jean-Philippe Evrard, Jesse Pretorius | evrardjp, odyssey4me |
| Puppet OpenStack | Emilien Macchi, Alex Schultz | EmilienM, mwhahaha |
| TripleO | Emilien Macchi | EmilienM |
| Airship | Matt McEuen | mattmceuen |

## I18n

I18n team is responsible for making OpenStack ubiquitously accessible to people of all language backgrounds. The team have translators from all over the world to translate OpenStack into different languages.

If you want to communicate with translators in I18n team, send email to openstack-i18n@lists.openstack.org.

- The liaison should be a core reviewer (or a person who is not a core reviewer but agreed & approved by PTL) for the project and understand i18n status of the project.
- The liaison should understand project release schedule very well.
- The liaison should notify I18n team happens of important moments in the project release in time. For example, happen of soft string freeze, happen of hard string freeze, and happen of RC1 cutting.
- The liaison should take care of translation patches to the project, and make sure the patches are successfully merged to the final release version. When the translation patch is failed, the liaison should notify I18n team.

| Project | Liaison | IRC Handle |
| --- | --- | --- |
| Barbican |  |  |
| Cinder | Brian Rosmaita | rosmaita |
| Designate | Graham Hayes | mugsie |
| Glance | Abhishek Kekane | akekane |
| Heat |  |  |
| Horizon | Akihiro Motoki | amotoki |
| Ironic |  |  |
| Keystone |  |  |
| Magnum | Shu Muto | shu-mutou |
| Manila |  |  |
| Monasca |  |  |
| Murano |  |  |
| Neutron | Akihiro Motoki | amotoki |
| Nova |  |  |
| Oslo |  |  |
| Sahara | Luigi Toscano, Jeremy Freudberg | tosky, jeremyfreudberg |
| Senlin |  |  |
| Swift |  |  |
| Tacker |  |  |
| Telemetry |  |  |
| TripleO |  |  |
| Trove |  |  |
| Watcher | Yumeng Bao | Yumeng |
| Zaqar |  |  |

## First Contact SIG

First Contact SIG aims to provide a place for new contributors to come for information and advice. This group will also analyze and document successful contribution models while seeking out and providing information to new members of the community. First Contact SIG project liaisons are important that they are connected with someone who can get them up to speed on a project.

By default, the liaison will be the PTL. More than one liaison covering different TZ is recommended.

| Name | IRC | Email | Timezone | Project |
| --- | --- | --- | --- | --- |
| Masahito Muroi | masahito | muroi.masahito@lab.ntt.co.jp |  | Blazar |
| Samuel Cassiba | scas | samuel@cassi.ba | UTC-7 | [Chef OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Chef) |
| Jay Bryant | jungleboyj | jungleboyj@gmail.com | UTC-6 | [Cinder](Cinder.md) |
| Ivan Kolodyazhny | e0ne | e0ne@e0ne.info | UTC+3 | [Cinder](Cinder.md) |
| Luka Peschke | peschk_l | luka.peschke@objectif-libre.com | CEST (UTC+2) | Cloudkitty |
| Eric Kao | ekcs | ekcs.openstack@gmail.com | UTC-8 | [Congress](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Congress) |
| Ivan Kolodyazhny | e0ne | e0ne@e0ne.info | UTC+3 | [Horizon](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Horizon) |
| Howard Huang | zhipeng | zhipengh512@gmail.com | UTC+8 | [Cyborg](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Cyborg/FirstContact) |
| Graham Hayes | mugsie | gr@ham.ie | UTC +1 | Designate |
| Petr Kovar | pkovar | pkovar@redhat.com | UTC +1 | Documentation |
| Andrey Pavlov | andrey-mp | andrey.mp@gmail.com |  | ec2-API |
| Saad Zaher | szaher | eng.szaher@gmail.com |  | Freezer |
|  |  |  |  | Glance |
| Rico Lin | ricolin | rico.lin.guanyu@gmail.com | UTC+8 | [Heat](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Heat) |
| Frank Kloeker | eumel8 | f.kloeker@telekom.de | UTC+1 | I18n |
| Clark Boylan | clarkb | clark.boylan@gmail.com | UTC+8 | Infrastructure |
| Julia Kreger | TheJulia | juliaashleykreger@gmail.com | UTC+8 | Ironic |
| Ying Chen | chenying | ying.chen@huawei.com |  | Karbor |
| Mark Goddard | mgoddard | mark@stackhpc.com | UTC | Kayobe |
| Kristi Nikolla | knikolla | knikolla@bu.edu | UTC-4 | Keystone |
| Sam Yaple | SamYaple | sam+git@yaple.net |  | LOCI |
| Spyros Trigazis | strigazi | spyridon.trigazis@cern.ch |  | Magnum |
| Sampath Priyankara | samP | sam47priya@gmail.com |  | Masakari |
| Stefano Canepa | sc | sc@linux.it | UTC | Monasca |
| Rong Zhu | zhurong | aaronzhu1121@gmail.com | UTC+8 | Murano |
| Miguel Lavalle | mlavalle | miguel.lavalle@huawei.com | UTC-6 | [Neutron](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Neutron) |
| Slawek Kaplonski | slaweq | skaplons@redhat.com | UTC+1 | [Neutron](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Neutron) |
| Eric Fried | efried | openstack@fried.cc | UTC-6 | Nova |
| Alex Xu | alex_xu | hejie.xu@intel.com | UTC+8 | Nova |
| Michael Johnson | johnsom | johnsomor@gmail.com | UTC-8 | [Octavia](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Octavia) |
| James Page | jamespage | james.page@ubuntu.com |  | OpenStack Charms |
| Jean-Philippe Evrard | evrardjp | jean-philippe@evrard.me | UTC+2 | OpenStack-Ansible |
| Matt McEuen | mattmceuen | matt.mceuen@att.com | UTC-6 | OpenStack-Helm |
| Chason Chan (chenxing) | chason | chason.chan@foxmail.com | UTC+8 | OpenStack-Manuals |
| Dean Troyer | dtroyer | dtroyer@gmail.com |  | OpenStackClient |
| Ben Nemec | bnemec | bnemec@redhat.com | UTC-6 | Oslo |
| Javier Peña | jpena | jpena@redhat.com |  | Packaging-rpm |
| Ed Leafe | edleafe | ed@leafe.com | UTC-6 | Placement |
| Matthew Edmonds | edmondsw | edmondsw@us.ibm.com | UTC-5 | PowerVMStackers |
| Ghanshyam Mann | gmann | gmann@ghanshyammann.com | UTC-6 | [QA](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/QA) |
| Andrey Kurilin | andreykurilin | andr.kurilin@gmail.com |  | Rally |
| Chris Hoge | hogepodge | chris@openstack.org |  | Refstack |
| Sean McGinnis | smcginnis | sean.mcginnis@huawei.com | UTC-6 | Release Management |
| Matthew Thode | prometheanfire | mthode@mthode.org |  | Requirements |
| Telles Mota Vidal Nobrega | tellesnobrega | tenobrebrega@redhat.com |  | Sahara |
| Trinh Nguyen | dangtrinhnt | dangtrinhnt@gmail.com | UTC+9 | [Searchlight](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Searchlight) |
| Duc Truong | dtruong | duc.openstack@gmail.com | UTC-8 | [Senlin](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Senlin) |
| Rong Zhu | zhurong | aaronzhu1121@gmail.com | UTC+8 | Solum |
| Tony Breeds | tonyb | tony@bakeyournoodle.com | UTC +10 | Stable Branch Maintenance |
| Kota Tsuyuzaki | kota_ | tsuyuzaki@lab.ntt.co.jp |  | Storlets |
| Matt Oliver | mattolverau | matt@oliver.net.au | UTC+10 | Swift |
| John Dickinson | notmyname | me@not.mn | UTC-8 | Swift |
| Yong Sheng Gong | gongysh | gong.yongsheng@99cloud.net |  | Tacker |
| Trinh Nguyen | dangtrinhnt | dangtrinhnt@gmail.com |  | Telemetry |
| Zhiyuan Cai | zhiyuan | luckyvega.g@gmail.com |  | Tricircle |
| Alex Schultz | mwhahaha | aschultz@redhat.com |  | TripleO |
| Lingxian Kong | lxkong | anlin.kong@gmail.com | UTC+12 | Trove |
| Alexander Chadin | alexchadin | a.chadin@servionica.ru | UTC+3 | Watcher |
| Claudiu Belu | claudiub | cbelu@cloudbasesolutions.com |  | Winstackers |
| Wang Hao | wanghao | szmatch1986@gmail.com |  | Zaqar |
| Hongbin Lu | hongbin | hongbin.lu@huawei.com | UTC-5 | Zun |
| Victoria Martinez de la Cruz | vkmc | victoria@redhat.com | UTC-3 | Manila |
| Dougal Matthews | d0ugal | dougal@redhat.com | UTC+0 | Mistral |
| Renat Akhmerov | rakhmerov | renat.akhmerov@nokia.com | UTC+7 | Mistral |
| Omer Anson | oanson | omer.anson@toganetworks.com | UTC+2 | [DragonFlow](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Dragonflow) |
| Surya Prakash Singh | spsurya | singh.surya64mnnit@gmail.com | UTC+9 | [Kolla](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Kolla) |
| Daniel Mellado | dmellado | dmellado@redhat.com | UTC+1 | [Kuryr](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Kuryr) |
| Irena Berezovsky | irenab | Irena.berezovsky@toganetworks.com | UTC+2 | [Kuryr](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Kuryr) |
| Mohammed Naser | mnaser | mnaser@vexxhost.com | UTC-5 | Puppet OpenStack |
| Ghanshyam Mann | gmann | gmann@ghanshyammann.com | UTC-6 | [Nova](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Nova) |
| Dharmendra Kushwaha | dkushwaha | dharmendra.kushwaha@india.nec.com | UTC+5:30 | [Tacker](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Tacker) |
| Jeffrey Zhang | Jeffrey4l | zhang.lei.fly@gmail.com | UTC+8 | [Kolla](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Kolla) |
| Canwei Li | licanwei | li.canwei2@zte.com.cn | UTC+8 | [Watcher](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Watcher) |
| Ade Lee | alee | alee@redhat.com | UTC-4 | [Barbican](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Barbican) |
| Lingxian Kong | lxkong | anlin.kong@gmail.com | UTC+12 | [Qinling](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Qinling) |
| Ifat Afek | ifat_afek | ifat.afek@nokia.com | UTC+3 | [Vitrage](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Vitrage) |
| Michal Nasiadka | mnasiadka | mnasiadka@gmail.com | UTC | [Kolla](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Kolla) |

## Inter-project Liaisons

In some cases, it is useful to have liaisons between projects. [For example, it is useful for the Nova and Neutron projects to have liaisons, because the projects have complex interactions and dependencies.](http://lists.openstack.org/pipermail/openstack-dev/2015-April/062327.html) Ideally, a cross-project effort should have two members, one from each project, to facilitate communication and knowledge transfer.

| Projects | Name | IRC Handle | Role |
| --- | --- | --- | --- |
| Nova / Neutron |  |  |  |
|  | Sean K. Mooney | sean-k-mooney | Neutron liaison for Nova |
| Nova / Cinder |  |  |  |
|  | Ildiko Vancsa | ildikov | Cinder liaison for Nova |
|  | Matt Riedemann | mriedem | Nova liason for Cinder |
| Nova / Ironic |  |  |  |
|  | Dmitry Tantsur | dtantsur | Ironic liaison for Nova |
| Neutron / Ironic |  |  |  |
|  | Sukhdev Kapur | sukhdev | Neutron liaison for Ironic |
|  | Sam Betts | sambetts | Ironic liaison for Neutron |
| Horizon / i18n |  |  |  |
|  | Akihiro Motoki | amotoki | Horizon liaison for i18n |
|  | TBD |  | Heat liaison for Sahara |
| Fuel / Puppet |  |  |  |
|  | Alex Schultz | mwhahaha | Fuel liaison for Puppet |
| Fuel / Ironic |  |  |  |
|  | Evgeny L | evgenyl | Fuel liaison for Ironic |
| Bareon / Ironic |  |  |  |
|  | Evgeny L | evgenyl | Bareon liaison for Ironic |
| Magnum / Kuryr |  |  |  |
|  | Ton Ngo | tango | Magnum liaison for Kuryr |
|  | Fawad Khaliq | fawadkhaliq | Kuryr liaison for Magnum |
| TripleO / Ironic |  |  |  |
|  | Dmitry Tantsur | dtantsur | Ironic liaison for TripleO |
| Nova / Watcher |  |  |  |
|  | Ed Leafe | edleafe | Nova liaison for Watcher |

### Etherpads

The following is a list of etherpads that are used for inter-project liaisons, and are continuously updated.

Nova - Neutron: <https://etherpad.openstack.org/p/nova-neutron>
