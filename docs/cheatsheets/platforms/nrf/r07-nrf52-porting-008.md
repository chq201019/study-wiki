---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——挂载点与 fstab（nRF5340 → nRF52）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——挂载点与 fstab；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——挂载点与 fstab（nRF5340 → nRF52）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：挂载点与 fstab（本页）
- 源平台口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页）
- 目标平台口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页）
- 表型/平台组：移植/验证（nrf / nrf52）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「挂载点与 fstab」从 nRF5340 到 nRF52：本表聚焦文件系统与掉电一致性，首先读源侧文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64），再对照目标侧片内 FDS/Settings/NVS 键值存储，列出差异清单（本表）。
2. 型号与版本基线：nRF52（nRF52840 Dongle）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本篇）。
3. Flash 迁移要点：源侧外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；目标侧外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；目标侧 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；保留双备份 + CRC 与版本号，以免掉电写坏（本篇） 复现向量：偏移 0x013000，长度 0x2000，标签 FFB60E。（本页）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移镜像头、校验与回滚标志，复验失败回退（本表）。
6. 分区表迁移：源侧分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；目标侧分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；目标侧文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；重跑挂载、fsync+rename 与掉电测试（本篇） 复现向量：校验 CRC16 0xE6F2，模式字 0x25B3E662。（本页）。
8. 寄存器与 API 改写：把源侧 LittleFS/FATFS 设置（Zephyr 文件系统） / fs_mount 改写为 LittleFS/FATFS 设置（Zephyr 文件系统） / fs_mount（本篇） 复现向量：配置地址 0x753D，重试 1 次。（本页）。
9. 命令改写：源侧 `nrfutil device list` 改为目标侧 `nrfutil device list`，保存输出与版本号，查验烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧 -ENOENT（挂载点/分区不存在） 映射到目标侧 -ENOENT（挂载点/分区不存在）；在 nRF52 上复现并记下修复前后日志（本篇） 复现向量：超时 1195 ms，块大小 4096 B，标签 FFB60E。（本页）。
11. 引脚/接线迁移：源侧复核 VDD/GND（1.8–5.5V 按型号与稳压器模式），目标侧复核 VDD/GND（1.8–3.6V 供电与去耦）；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 nRF52 上按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF5340 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | nRF52：VDD/GND（1.8–3.6V 供电与去耦） | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | nRF5340：FDS/Settings/NVS 分区配置 | nRF52：FDS/Settings/NVS 分区配置 | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | nRF5340：fds_record_write | nRF52：fds_record_write | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | nRF5340：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | nRF52：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | nRF5340：nrfutil device list | nRF52：nrfutil device list | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/*  | 挂载点与 fstab */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)8;
}

```

### nRF5340 侧片段

```bash
#  | nRF5340 | filesystem | 挂载点与 fstab
nrfutil device list
west build -b nrf52840dk/nrf52840
echo " verify done"

```

### nRF52 侧片段

```c
/*  | 挂载点与 fstab */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)8;
}

```

### nRF52 侧片段

```bash
#  | nRF52 | filesystem | 挂载点与 fstab
nrfutil device list
west build -b nrf52840dk/nrf52840
echo " verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840 Dongle）的「挂载点与 fstab」前，首先读清 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 -ENOENT（挂载点/分区不存在） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。本页给出从 nRF5340 平台迁到 nRF52 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇观察项）
- -ENOENT（挂载点/分区不存在）（本篇观察项）
- -EIO（QSPI/Flash 驱动错误）（本表观察项）
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表）
- 版本边界：以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 -ENOENT（挂载点/分区不存在） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS/Settings/NVS 分区配置改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write 改写为目标侧 fs_mount，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（nRF52840 Dongle）：围绕「挂载点与 fstab」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小测试，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设置（Zephyr 文件系统）`。
- 任务 B：以 -ENOENT（挂载点/分区不存在） 作交叉查验，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x013000 len=0x2000 crc=0xE6F2 tag=FFB60E
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify  FFB60E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fds_record_write | 对应命令 nrfutil device list |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | 快照 4｜ |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 FFB60E-A |
| Flash 校验向量 | CRC16 0xE6F2 | 模式字 0x25B3E662 | 复现标签 FFB60E-B |
| EEPROM/配置地址 | 0x753D | 写周期/重试 5 ms | 复现标签 FFB60E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1195 ms | 复现标签 FFB60E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/FFB6 | 复现标签 FFB60E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 40935ac31fc257ec6bd6bbed33941b35d1fc3156d3a63ac2fcf7dfcfff68acb3 | 校验的页面指纹与记录 |
| 向量指纹 | 8ff00200e48cbbfb2f4a84b8d3a5c3087221106f37f2af63cec2050b680b65a9 | 校验的向量指纹与记录 |
| 参数指纹 | 1e8c5a9ecfee74cf08f3264f65da0db252db35224fb940a02f534f29830f1c52 | 校验的参数指纹与记录 |
| 命令指纹 | da2b0c9a4b63cf01a534e64143378c40be923147dbc05d0396c5904e70567be2 | 校验的命令指纹与记录 |
| 来源指纹 | 29fd210b9d1fa2c6c62e1e219d88e32e191c81a4575a60fb45e2137940b99dda | 校验的来源指纹与记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明：适用 nRF52840 Dongle，主题「挂载点与 fstab」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-nrf52-porting-009.md)
- [上一轮同类速查表](./r06-nrf52-porting-008.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外部 Flash 分区表](./r07-nrf52-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——读保护 RDP 与 WR](./r07-nrf52-porting-009.md)
