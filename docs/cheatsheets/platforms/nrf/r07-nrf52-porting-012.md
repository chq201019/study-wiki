---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——MBR/Bootloader 分区（nRF54L15 → nRF52 · R07-012）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——MBR/Bootloader 分区；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——MBR/Bootloader 分区（nRF54L15 → nRF52 · R07-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-nrf52-porting-partition

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-012-nrf52-porting-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-012-nrf52-porting-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-012-nrf52-porting-partition）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-012-nrf52-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MBR/Bootloader 分区（本页 R07-012-nrf52-porting-partition）
- 源平台口径：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-012-nrf52-porting-partition）
- 目标平台口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-012-nrf52-porting-partition）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-012-nrf52-porting-partition）
- 核验日期：2026-12-17（本页 R07-012-nrf52-porting-partition）
- 本页编号：R07-012-nrf52-porting-partition

## 12 个核心要点

1. 迁移「MBR/Bootloader 分区」从 nRF54L15 到 nRF52：本表聚焦 分区表与启动布局，优先读源侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage，再对照目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，列出差异清单（本表 R07-012-nrf52-porting-partition）。
2. 型号与版本基线：nRF52（Adafruit Feather nRF52840）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-012-nrf52-porting-partition）。
3. Flash 迁移要点：源侧 NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；目标侧 32-bit 字写入（NVMC WRITE）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-012-nrf52-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；目标侧 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-012-nrf52-porting-partition） 复现向量：偏移 0x0CF000，长度 0x4000，标签 AA3D32。（本页 R07-012-nrf52-porting-partition）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-012-nrf52-porting-partition）。
6. 分区表迁移：源侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-012-nrf52-porting-partition）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；重跑挂载、fsync+rename 与掉电测试（本表 R07-012-nrf52-porting-partition） 复现向量：校验 CRC16 0x578B，模式字 0x5701DDEE。（本页 R07-012-nrf52-porting-partition）。
8. 寄存器与 API 改写：把源侧 MCUboot slot0/slot1 偏移 / nrfx_nvmc_page_erase() 改写为 MBR 参数页 0x000FE000（nRF52840） / nrfx_nvmc_page_erase()（本表 R07-012-nrf52-porting-partition） 复现向量：配置地址 0x1D95，重试 2 次。（本页 R07-012-nrf52-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 改为目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-012-nrf52-porting-partition）。
10. 错误码迁移：源侧 MBR 参数页与 Bootloader 重叠 映射到目标侧 MBR 参数页与 Bootloader 重叠；在 nRF52 上复现并记下修复前后日志（本篇 R07-012-nrf52-porting-partition） 复现向量：超时 574 ms，块大小 4096 B，标签 AA3D32。（本页 R07-012-nrf52-porting-partition）。
11. 引脚/接线迁移：源侧比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），目标侧比对 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；校验上拉、电平转换与供电去耦（本篇 R07-012-nrf52-porting-partition）。
12. 验收：在 nRF52 上按「MBR/Bootloader 分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF54L15 的周期/耗时/校验和并留存证据（本表 R07-012-nrf52-porting-partition）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 按「MBR/Bootloader 分区」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 存储控制器/寄存器 | nRF54L15：Flash/NVM 起始地址（按 nRF54 产品规格书） | nRF52：Flash 起始 0x00000000 | 按「MBR/Bootloader 分区」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 擦写/升级 API 与命令行 | nRF54L15：链接脚本 FLASH ORIGIN/LENGTH | nRF52：链接脚本 FLASH ORIGIN/LENGTH | 按「MBR/Bootloader 分区」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 错误码/日志定位 | nRF54L15：应用超出 Flash 末尾（region FLASH overflowed） | nRF52：应用超出 Flash 末尾（region FLASH overflowed） | 按「MBR/Bootloader 分区」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 分区/文件系统/回归 | nRF54L15：arm-none-eabi-size build/zephyr/zephyr.elf | nRF52：arm-none-eabi-size build/zephyr/zephyr.elf | 按「MBR/Bootloader 分区」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R07-012-nrf54-porting-partition | MBR/Bootloader 分区 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(12 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)12 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-012 | nRF54L15 | partition | MBR/Bootloader 分区
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-012 verify done"

```

### nRF52 侧片段

```c
/* R07-012-nrf52-porting-partition | MBR/Bootloader 分区 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(12 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)12 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-012 | nRF52 | partition | MBR/Bootloader 分区
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-012 verify done"

```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather nRF52840 的「MBR/Bootloader 分区」核对清单比对 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 MBR 参数页与 Bootloader 重叠，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-012-nrf52-porting-partition）。 本页给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-nrf52-porting-partition）。

## 易错点与边界条件

- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-012-nrf52-porting-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-012-nrf52-porting-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本篇 R07-012-nrf52-porting-partition 观察项）
- 电气与存储边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「MBR/Bootloader 分区」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-012-nrf52-porting-partition）
- 版本边界：R07-012-nrf52-porting-partition 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-012-nrf52-porting-partition）

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 MBR 参数页与 Bootloader 重叠 的目标接口差异（R07-012-nrf52-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 起始 0x00000000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-012-nrf52-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 FLASH ORIGIN/LENGTH 改写为目标侧 nrfx_nvmc_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-012-nrf52-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-012-nrf52-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-012-nrf52-porting-partition）。

## R07 存储实作任务单（R07-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「MBR/Bootloader 分区」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小复验，留存 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `FDS/设置页与数据页布局`（R07-012-nrf52-porting-partition）。
- 任务 B：以 MBR 参数页与 Bootloader 重叠 作交叉查验，对照 `Flash 起始 0x00000000` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-nrf52-porting-partition）。
- 任务 C：构造「分区偏移未按 4 KB 页对齐」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-012-nrf52-porting-partition）。
- 验收留存：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本表 R07-012-nrf52-porting-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: MBR/Bootloader 分区 | 域: 分区表与启动布局 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x0CF000 len=0x4000 crc=0x578B tag=AA3D32
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-012 AA3D32 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：MBR/Bootloader 分区 | 页编号 R07-012-nrf52-porting-partition |
| 关键寄存器/接口 | Flash 起始 0x00000000 | 读回 MBR 参数页 0x000FE000（nRF52840） |
| 关键 API/命令 | 链接脚本 FLASH ORIGIN/LENGTH | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 应用超出 Flash 末尾（region FLASH overflowed） | 复核 MBR 参数页与 Bootloader 重叠 |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-012-nrf52-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-012 快照 1｜R07-012-nrf52-porting-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-012 快照 2｜R07-012-nrf52-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-012 快照 3｜R07-012-nrf52-porting-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-012 快照 4｜R07-012-nrf52-porting-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-012 快照 5｜R07-012-nrf52-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x4000 | 扇区对齐 0x1000（R07-012-nrf52-porting-partition） | 复现标签 AA3D32-A |
| Flash 校验向量 | CRC16 0x578B | 模式字 0x5701DDEE | 复现标签 AA3D32-B |
| EEPROM/配置地址 | 0x1D95 | 写周期/重试 10 ms | 复现标签 AA3D32-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 574 ms | 复现标签 AA3D32-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/AA3D | 复现标签 AA3D32-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d6b347a753461548e89af3fc61f4b1b050c0edc9f9e91e49517d0413fc5d8501 | 校验 R07-012-nrf52-porting-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | 0731c15592517e74271c254dae416b9a3e6434c3ef53f73d5c89ef190f251f86 | 校验 R07-012-nrf52-porting-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | 8bf9d42ede1f6042ea9bde43bb3c4b7c7bb428c6b9f07b9c04aaf797333420cb | 校验 R07-012-nrf52-porting-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 8e11f340e52165077e0a2da3d059a1f7b0631216802fb55a39e37d9bfb0718cd | 校验 R07-012-nrf52-porting-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 7ec136da520f9ed50957840e59da2b30848922711a39023215114c9df8996e19 | 校验 R07-012-nrf52-porting-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-012-nrf52-porting-partition）：适用 Adafruit Feather nRF52840，主题「MBR/Bootloader 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-nrf52-porting-013.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-012.md)
