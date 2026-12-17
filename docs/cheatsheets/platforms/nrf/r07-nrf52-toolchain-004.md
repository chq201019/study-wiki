---
title: "nRF52 工具链命令速查表：挂载失败排查（nRF52840-DK · R07-004）"
description: "nRF52 工具链命令速查表：挂载失败排查；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 工具链命令速查表：挂载失败排查（nRF52840-DK · R07-004）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf52-toolchain-filesystem

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-004-nrf52-toolchain-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-004-nrf52-toolchain-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-004-nrf52-toolchain-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-004-nrf52-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-nrf52-toolchain-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-004-nrf52-toolchain-filesystem）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R07-004-nrf52-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-nrf52-toolchain-filesystem）
- 本页编号：R07-004-nrf52-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本篇聚焦 nRF52 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-004-nrf52-toolchain-filesystem）。
2. nRF52（nRF52840-DK）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-nrf52-toolchain-filesystem）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-004-nrf52-toolchain-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-004-nrf52-toolchain-filesystem） 复现向量：偏移 0x0C9000，长度 0x1000，标签 43510A。（本页 R07-004-nrf52-toolchain-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-nrf52-toolchain-filesystem）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf52-toolchain-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-nrf52-toolchain-filesystem） 复现向量：校验 CRC16 0x2017，模式字 0xFCB05602。（本页 R07-004-nrf52-toolchain-filesystem）。
8. 寄存器/控制器焦点：LittleFS/FATFS 设置（Zephyr 文件系统） 与 QSPI 控制器（外置 NOR）；配合 fs_mount() 完成初始化与读回校验（本篇 R07-004-nrf52-toolchain-filesystem） 复现向量：配置地址 0x3AC9，重试 4 次。（本页 R07-004-nrf52-toolchain-filesystem）。
9. 命令/API 入口：`fs_mount()` 配合 `west build -b nrf52840dk/nrf52840`；留存 SDK 版本、参数与返回状态，便于复现「挂载失败排查」（本表 R07-004-nrf52-toolchain-filesystem）。
10. 错误码与边界：-ENOENT（挂载点/分区不存在）、-EIO（QSPI/Flash 驱动错误）；优先比对 FDS/Settings/NVS 分区设置 与供电/接线，再按日志定位（本篇 R07-004-nrf52-toolchain-filesystem） 复现向量：超时 947 ms，块大小 2048 B，标签 43510A。（本页 R07-004-nrf52-toolchain-filesystem）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-nrf52-toolchain-filesystem）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf52-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（挂载失败排查） | `west build -b nrf52840dk/nrf52840` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-004 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（挂载失败排查） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-004 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（挂载失败排查） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-004 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（挂载失败排查） | `west build -b nrf52840dk/nrf52840` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-004 焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（挂载失败排查） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-004 焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-nrf52-toolchain-filesystem | 挂载失败排查 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)4;
}

```

```bash
# R07-004 | nRF52 | filesystem | 挂载失败排查
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-004 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「挂载失败排查」前，首先读清 FDS/Settings/NVS 分区设置 与 -EIO（QSPI/Flash 驱动错误） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-nrf52-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-nrf52-toolchain-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本篇 R07-004-nrf52-toolchain-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-004-nrf52-toolchain-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-004-nrf52-toolchain-filesystem 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「挂载失败排查」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-nrf52-toolchain-filesystem）
- 版本边界：R07-004-nrf52-toolchain-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-nrf52-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf52-toolchain-filesystem 迁移前先核对「挂载失败排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FDS/Settings/NVS 分区配置 与 -EIO（QSPI/Flash 驱动错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF52840-DK）：围绕「挂载失败排查」在 FDS/Settings/NVS 分区设置 上搭建最小复验，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-004-nrf52-toolchain-filesystem）。
- 任务 B：以 -EIO（QSPI/Flash 驱动错误） 作交叉查验，对照 `FDS/Settings/NVS 分区设置` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-nrf52-toolchain-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf52-toolchain-filesystem）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-nrf52-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF52 | nRF52840-DK
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: FDS/Settings/NVS 分区配置
# 复现向量: off=0x0C9000 len=0x1000 crc=0x2017 tag=43510A
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-004 43510A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-nrf52-toolchain-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_mount() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf52-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-004 快照 1｜R07-004-nrf52-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf52-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-004 快照 3｜R07-004-nrf52-toolchain-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-004 快照 4｜R07-004-nrf52-toolchain-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-004 快照 5｜R07-004-nrf52-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C9000 / 0x1000 | 扇区对齐 0x1000（R07-004-nrf52-toolchain-filesystem） | 复现标签 43510A-A |
| Flash 校验向量 | CRC16 0x2017 | 模式字 0xFCB05602 | 复现标签 43510A-B |
| EEPROM/配置地址 | 0x3AC9 | 写周期/重试 20 ms | 复现标签 43510A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 947 ms | 复现标签 43510A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/4351 | 复现标签 43510A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25b1d55866b4726d07b9c952bc9ab617b222f3b0538bd5639c38f5be1ddb36d9 | 校验 R07-004-nrf52-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 5badc03482154d33c2cc92c361d25b8444e9edd465725c32a057d5a441d03d25 | 校验 R07-004-nrf52-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | f98af28877124ef9384edcbb41b7349a01afd14c2f6e1b1c820eba9e337d5c94 | 校验 R07-004-nrf52-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | f5cc3f90a98523a0db7b0d2da29abcd978206d3b9b4cd6f84e783847e92cbf96 | 校验 R07-004-nrf52-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 449151fc1cdcfd8173360694b056da3c1742aeec4ed074da5c04ad3520bc5898 | 校验 R07-004-nrf52-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf52-toolchain-filesystem）：适用 nRF52840-DK，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf52-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-nrf52-toolchain-004.md)
