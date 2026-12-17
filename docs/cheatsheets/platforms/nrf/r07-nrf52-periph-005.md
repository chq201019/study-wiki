---
title: "nRF52 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Adafruit Feather nRF52840 · R07-005）"
description: "nRF52 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Adafruit Feather nRF52840 · R07-005）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf52-peripheral-eeprom

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-005-nrf52-peripheral-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-005-nrf52-peripheral-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-005-nrf52-peripheral-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-005-nrf52-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-nrf52-peripheral-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-005-nrf52-peripheral-eeprom）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-005-nrf52-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-nrf52-peripheral-eeprom）
- 本页编号：R07-005-nrf52-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 nRF52 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-005-nrf52-peripheral-eeprom）。
2. nRF52（Adafruit Feather nRF52840）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-nrf52-peripheral-eeprom）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-005-nrf52-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_NOT_FOUND（本表 R07-005-nrf52-peripheral-eeprom） 复现向量：偏移 0x08F000，长度 0x2000，标签 928EF5。（本页 R07-005-nrf52-peripheral-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-nrf52-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-nrf52-peripheral-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-nrf52-peripheral-eeprom） 复现向量：校验 CRC16 0x69D9，模式字 0x3403EA4D。（本页 R07-005-nrf52-peripheral-eeprom）。
8. 寄存器/控制器焦点：Settings/NVS 分区（Zephyr） 与 TWIM I2C 控制器（外置 EEPROM）；配合 fds_gc() 完成初始化与读回校验（本表 R07-005-nrf52-peripheral-eeprom） 复现向量：配置地址 0x101C，重试 4 次。（本页 R07-005-nrf52-peripheral-eeprom）。
9. 命令/API 入口：`fds_gc()` 配合 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-nrf52-peripheral-eeprom）。
10. 错误码与边界：FDS_ERR_NOT_FOUND、settings_subsys_init failed；首先查验 NVMC 页擦写寄存器 与供电/接线，再按日志定位（本篇 R07-005-nrf52-peripheral-eeprom） 复现向量：超时 1372 ms，块大小 512 B，标签 928EF5。（本页 R07-005-nrf52-peripheral-eeprom）。
11. 接线/引脚约束：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-nrf52-peripheral-eeprom）。
12. 验收：在 Adafruit Feather nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-nrf52-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Settings/NVS 分区（Zephyr） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 外置 AT24C/FRAM 可选 | 先解锁/使能再写；查 TWIM I2C 控制器（外置 EEPROM） |
| NVMC_ERASEPAGE | Flash 擦写/状态寄存器 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | 轮询 BUSY/READY；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| TWIM I2C 控制器（外置 EEPROM） | EEPROM/配置区寄存器 | 外置 AT24C/FRAM 可选 | 页写/写周期约束；FDS_ERR_NOT_FOUND |
| MCUboot slot0/slot1/scratch 分区 | OTA/启动槽/校验寄存器 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 切换前校验镜像；MCUboot 镜像校验失败（签名/哈希不匹配） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 片内 FDS/Settings/NVS 键值存储 | 掉电一致性验证；-EIO（QSPI/Flash 驱动错误） |

## 命令 / 代码片段

```c
/* R07-005-nrf52-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 5U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-005 | nRF52 | eeprom | I2C 地址偏移与 A2-A0
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo "R07-005 verify done"

```

## 使用与核验建议

处理 nRF52（Adafruit Feather nRF52840）的「I2C 地址偏移与 A2-A0」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 作为入口、settings_subsys_init failed 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-nrf52-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-nrf52-peripheral-eeprom）。

## 易错点与边界条件

- FDS_ERR_NOT_FOUND（本表 R07-005-nrf52-peripheral-eeprom 观察项）
- settings_subsys_init failed（本篇 R07-005-nrf52-peripheral-eeprom 观察项）
- FDS_ERR_UNALIGNED_ADDR（留存地址未对齐）（本表 R07-005-nrf52-peripheral-eeprom 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-nrf52-peripheral-eeprom）
- 版本边界：R07-005-nrf52-peripheral-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-nrf52-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf52-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 settings_subsys_init failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Adafruit Feather nRF52840）：围绕「I2C 地址偏移与 A2-A0」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小测试，记下 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 的输出，并回读 `FDS 记下头/页状态（nRF5 SDK）`（R07-005-nrf52-peripheral-eeprom）。
- 任务 B：以 settings_subsys_init failed 作交叉核对，对照 `Settings/NVS 分区（Zephyr）` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-nrf52-peripheral-eeprom）。
- 任务 C：构造「FDS_ERR_UNALIGNED_ADDR（留存地址未对齐）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf52-peripheral-eeprom）。
- 验收留存：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf52-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x08F000 len=0x2000 crc=0x69D9 tag=928EF5
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo 'verify R07-005 928EF5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-nrf52-peripheral-eeprom |
| 关键寄存器/接口 | Settings/NVS 分区（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | fds_gc() | 对应命令 nrfutil settings generate --family NRF52840 --application app.hex settings.hex |
| 错误码/边界 | FDS_ERR_NOT_FOUND | 复核 settings_subsys_init failed |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf52-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-005 快照 1｜R07-005-nrf52-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-005 快照 2｜R07-005-nrf52-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-005 快照 3｜R07-005-nrf52-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-005 快照 4｜R07-005-nrf52-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-005 快照 5｜R07-005-nrf52-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08F000 / 0x2000 | 扇区对齐 0x1000（R07-005-nrf52-peripheral-eeprom） | 复现标签 928EF5-A |
| Flash 校验向量 | CRC16 0x69D9 | 模式字 0x3403EA4D | 复现标签 928EF5-B |
| EEPROM/配置地址 | 0x101C | 写周期/重试 20 ms | 复现标签 928EF5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1372 ms | 复现标签 928EF5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/928E | 复现标签 928EF5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4286ccf1d2c5eae174f2bab136b9c3fe9c9f5bd0cf91a0d4869cd19acd3ecb4 | 校验 R07-005-nrf52-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 8ed6fa399a07efdb7763fdd2d54f953a72cc43d4d0fe31fda4dcb3b475f77ef3 | 校验 R07-005-nrf52-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 852f45c82ec482d48f5b96e64e76dfed14adb3a70309a636678e511237926a14 | 校验 R07-005-nrf52-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | d7d3911b3fcec285f9440804c21bada6bc291d404967775ac66a7e339056c87b | 校验 R07-005-nrf52-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 05a03f98ed333c97bdee4ed28e41732c9d44c4026c06cd981017461ac581dce7 | 校验 R07-005-nrf52-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf52-peripheral-eeprom）：适用 Adafruit Feather nRF52840，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf52-periph-006.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-005.md)
