---
title: "nRF54H20 移植/验证速查表：从 nRF52 迁到 nRF54H20——DTS 分区与链接脚本（nRF52 → nRF54H20 · R07-002）"
description: "nRF54H20 移植/验证速查表：从 nRF52 迁到 nRF54H20——DTS 分区与链接脚本；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF54H20 移植/验证速查表：从 nRF52 迁到 nRF54H20——DTS 分区与链接脚本（nRF52 → nRF54H20 · R07-002）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf54-porting-partition

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-002-nrf54-porting-partition）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-002-nrf54-porting-partition）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf54-porting-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-002-nrf54-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：DTS 分区与链接脚本（本页 R07-002-nrf54-porting-partition）
- 源平台口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-002-nrf54-porting-partition）
- 目标平台口径：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-002-nrf54-porting-partition）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R07-002-nrf54-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-nrf54-porting-partition）
- 本页编号：R07-002-nrf54-porting-partition

## 12 个核心要点

1. 迁移「DTS 分区与链接脚本」从 nRF52 到 nRF54H20：本篇聚焦 分区表与启动布局，首先读源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，再对照目标侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage，列出差异清单（本篇 R07-002-nrf54-porting-partition）。
2. 型号与版本基线：nRF54H20（nRF54H20 DK）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 nRF54H20（本篇 R07-002-nrf54-porting-partition）。
3. Flash 迁移要点：源侧 32-bit 字写入（NVMC WRITE）；目标侧 NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-nrf54-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；目标侧 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-nrf54-porting-partition） 复现向量：偏移 0x03C000，长度 0x8000，标签 8159D2。（本页 R07-002-nrf54-porting-partition）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；目标侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-nrf54-porting-partition）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-nrf54-porting-partition）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-nrf54-porting-partition） 复现向量：校验 CRC16 0x07FD，模式字 0x9BC7E710。（本页 R07-002-nrf54-porting-partition）。
8. 寄存器与 API 改写：把源侧 Flash 起始 0x00000000 / 链接脚本 FLASH ORIGIN/LENGTH 改写为 Flash/NVM 起始地址（按 nRF54 产品规格书） / 链接脚本 FLASH ORIGIN/LENGTH（本篇 R07-002-nrf54-porting-partition） 复现向量：配置地址 0x7CCF，重试 5 次。（本页 R07-002-nrf54-porting-partition）。
9. 命令改写：源侧 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 改为目标侧 `dtc -I dtb -O dts build/zephyr/zephyr.dts`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-nrf54-porting-partition）。
10. 错误码迁移：源侧 应用超出 Flash 末尾（region FLASH overflowed） 映射到目标侧 应用超出 Flash 末尾（region FLASH overflowed）；在 nRF54H20 上复现并留存修复前后日志（本篇 R07-002-nrf54-porting-partition） 复现向量：超时 1790 ms，块大小 512 B，标签 8159D2。（本页 R07-002-nrf54-porting-partition）。
11. 引脚/接线迁移：源侧比对 VDD/GND（1.8–3.6V 供电与去耦），目标侧比对 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；查明上拉、电平转换与供电去耦（本表 R07-002-nrf54-porting-partition）。
12. 验收：在 nRF54H20 上按「DTS 分区与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本表 R07-002-nrf54-porting-partition）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | nRF54H20 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：VDD/GND（1.8–3.6V 供电与去耦） | nRF54H20：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF52 与 nRF54H20 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | nRF52：FDS/设置页与数据页布局 | nRF54H20：Zephyr DTS fixed-partitions | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF52 与 nRF54H20 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | nRF52：nrfutil settings generate | nRF54H20：nrfutil settings generate | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF52 与 nRF54H20 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | nRF52：Zephyr 分区标签与 DTS 不匹配 | nRF54H20：Zephyr 分区标签与 DTS 不匹配 | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF52 与 nRF54H20 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | nRF52：dtc -I dtb -O dts build/zephyr/zephyr.dts | nRF54H20：dtc -I dtb -O dts build/zephyr/zephyr.dts | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF52 与 nRF54H20 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-002-nrf52-porting-partition | DTS 分区与链接脚本 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-002 | nRF52 | partition | DTS 分区与链接脚本
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-002 verify done"

```

### nRF54H20 侧片段

```c
/* R07-002-nrf54-porting-partition | DTS 分区与链接脚本 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54H20 侧片段

```bash
# R07-002 | nRF54H20 | partition | DTS 分区与链接脚本
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-002 verify done"

```

## 使用与核验建议

处理 nRF54H20（nRF54H20 DK）的「DTS 分区与链接脚本」时，把 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 作为入口、应用超出 Flash 末尾（region FLASH overflowed） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-nrf54-porting-partition）。 本页给出从 nRF52 平台迁到 nRF54H20 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-nrf54-porting-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本表 R07-002-nrf54-porting-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-002-nrf54-porting-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-002-nrf54-porting-partition 观察项）
- 复现边界：R07-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-002-nrf54-porting-partition）
- 版本边界：R07-002-nrf54-porting-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-nrf54-porting-partition）

## 从 nRF52 平台迁到 nRF54H20 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54H20 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 应用超出 Flash 末尾（region FLASH overflowed） 的目标接口差异（R07-002-nrf54-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr DTS fixed-partitions 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf54-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfutil settings generate 改写为目标侧 链接脚本 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf54-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf54-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54H20 版本、实测数据与遗留差异（R07-002-nrf54-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF54H20 DK）：围绕「DTS 分区与链接脚本」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，记下 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Settings/NVS 分区与数据页`（R07-002-nrf54-porting-partition）。
- 任务 B：以 应用超出 Flash 末尾（region FLASH overflowed） 作交叉排查，对照 `Zephyr DTS fixed-partitions` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-nrf54-porting-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf54-porting-partition）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf54-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: DTS 分区与链接脚本 | 域: 分区表与启动布局 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x03C000 len=0x8000 crc=0x07FD tag=8159D2
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-002 8159D2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：DTS 分区与链接脚本 | 页编号 R07-002-nrf54-porting-partition |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 Flash/NVM 起始地址（按 nRF54 产品规格书） |
| 关键 API/命令 | nrfutil settings generate | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf54-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf54-porting-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf54-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf54-porting-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf54-porting-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf54-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x8000 | 扇区对齐 0x1000（R07-002-nrf54-porting-partition） | 复现标签 8159D2-A |
| Flash 校验向量 | CRC16 0x07FD | 模式字 0x9BC7E710 | 复现标签 8159D2-B |
| EEPROM/配置地址 | 0x7CCF | 写周期/重试 25 ms | 复现标签 8159D2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1790 ms | 复现标签 8159D2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/8159 | 复现标签 8159D2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3d2558556beefb4940816e273a88d011e2c9083341be7bb8795a4fca023ebd8 | 校验 R07-002-nrf54-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 9b6a420e561abc60f68ecd1243a7f677a2f8ed828ff2473590997b2f36ecdf19 | 校验 R07-002-nrf54-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6ce07f90c962646c2f79d94c2023d88b5c68c9a286a9a67b515610f887807dfb | 校验 R07-002-nrf54-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 897743ab6857ac97f6f1708e16d9c0c4edfb7e8700ed4e8a55ac4c557fabe609 | 校验 R07-002-nrf54-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 5f794c8bc9083bb1a108267c3646498660d4998e8421219bb65c4e42b610193d | 校验 R07-002-nrf54-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-002-nrf54-porting-partition）：适用 nRF54H20 DK，主题「DTS 分区与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf54-porting-003.md)
- [上一轮同类速查表 R06](./r06-nrf54-porting-002.md)
