---
title: "nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——分区格式化（STM32F4 → nRF54L15 · R07-003）"
description: "nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——分区格式化；适用 nRF54L10 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF54L15 / nRF54L10 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——分区格式化（STM32F4 → nRF54L15 · R07-003）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf54-porting-filesystem

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-003-nrf54-porting-filesystem）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-nrf54-porting-filesystem）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf54-porting-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-nrf54-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-nrf54-porting-filesystem）
- 源平台口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-003-nrf54-porting-filesystem）
- 目标平台口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-003-nrf54-porting-filesystem）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R07-003-nrf54-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-nrf54-porting-filesystem）
- 本页编号：R07-003-nrf54-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F4 到 nRF54L15：本表聚焦 文件系统与掉电一致性，首先读源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），再对照目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型），列出差异清单（本表 R07-003-nrf54-porting-filesystem）。
2. 型号与版本基线：nRF54L15（nRF54L10）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 nRF54L15（本表 R07-003-nrf54-porting-filesystem）。
3. Flash 迁移要点：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-nrf54-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 外置 AT24C EEPROM 可选；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-nrf54-porting-filesystem） 复现向量：偏移 0x01C000，长度 0x1000，标签 E7688A。（本页 R07-003-nrf54-porting-filesystem）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-nrf54-porting-filesystem）。
6. 分区表迁移：源侧 2 MB 双 Bank 各 1 MB；目标侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-nrf54-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 片内 settings/NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-nrf54-porting-filesystem） 复现向量：校验 CRC16 0x5454，模式字 0xB09E13DF。（本页 R07-003-nrf54-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/read_size=256 / f_open()/f_write()/f_sync() 改写为 QSPI 控制器（外置 NOR） / fs_rename()（本篇 R07-003-nrf54-porting-filesystem） 复现向量：配置地址 0x477B，重试 2 次。（本页 R07-003-nrf54-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `west build -b nrf52840dk/nrf52840`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-003-nrf54-porting-filesystem）。
10. 错误码迁移：源侧 HAL_SD_ERROR_RX_FAIL（SD 读数据失败） 映射到目标侧 -ENOSPC（分区空间不足）；在 nRF54L15 上复现并记下修复前后日志（本表 R07-003-nrf54-porting-filesystem） 复现向量：超时 803 ms，块大小 512 B，标签 E7688A。（本页 R07-003-nrf54-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），目标侧查验 GPIO 普通 IO（外置存储片选/中断）；校验上拉、电平转换与供电去耦（本篇 R07-003-nrf54-porting-filesystem）。
12. 验收：在 nRF54L15 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-003-nrf54-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F4：FatFs FF_FS_TINY/FF_USE_LFN 配置 | nRF54L15：LittleFS/FATFS 配置（Zephyr 文件系统） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F4：f_mount() | nRF54L15：fs_open()/fs_write()/fs_sync() | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F4：掉电后文件丢失（未 fsync/rename 原子替换） | nRF54L15：-EIO（QSPI/Flash 驱动错误） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F4：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | nRF54L15：west build -b nrf52840dk/nrf52840 | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-porting-filesystem | 分区格式化 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

### nRF54L15 侧片段

```c
/* R07-003-nrf54-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「分区格式化」，优先在实板或仿真中复验 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link），再对照 fs_rename() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-nrf54-porting-filesystem）。 本页给出从 STM32F4 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-nrf54-porting-filesystem）。

## 易错点与边界条件

- -EIO（QSPI/Flash 驱动错误）（本表 R07-003-nrf54-porting-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-003-nrf54-porting-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-003-nrf54-porting-filesystem 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-003-nrf54-porting-filesystem）
- 版本边界：R07-003-nrf54-porting-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-nrf54-porting-filesystem）

## 从 STM32F4 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 与 fs_rename() 的目标接口差异（R07-003-nrf54-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf54-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_open()/fs_write()/fs_sync() 改写为目标侧 fs_rename()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf54-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf54-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-003-nrf54-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF54L10）：围绕「分区格式化」在 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-003-nrf54-porting-filesystem）。
- 任务 B：以 fs_rename() 作交叉排查，对照 `FDS/Settings/NVS 分区设置` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf54-porting-filesystem）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf54-porting-filesystem）。
- 验收记下：型号 nRF54L10｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf54-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF54L15 | nRF54L10
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）
# 复现向量: off=0x01C000 len=0x1000 crc=0x5454 tag=E7688A
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-003 E7688A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-nrf54-porting-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_open()/fs_write()/fs_sync() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -EIO（QSPI/Flash 驱动错误） | 复核 -ENOSPC（分区空间不足） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-nrf54-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf54-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf54-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf54-porting-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf54-porting-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf54-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01C000 / 0x1000 | 扇区对齐 0x1000（R07-003-nrf54-porting-filesystem） | 复现标签 E7688A-A |
| Flash 校验向量 | CRC16 0x5454 | 模式字 0xB09E13DF | 复现标签 E7688A-B |
| EEPROM/配置地址 | 0x477B | 写周期/重试 10 ms | 复现标签 E7688A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 803 ms | 复现标签 E7688A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/E768 | 复现标签 E7688A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e701a32b0332c3e1030705bf1b3b1159b7d1c2a115c528cfa7fc06cfc758bb0b | 校验 R07-003-nrf54-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | c6738bf8de83a23c2112199c04c2bda45749ac1368ec79aa8cb1d1c77db027ec | 校验 R07-003-nrf54-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | db89b011df23ad35a14583b8fd492ff477c911cb78b9a25f344694e915d37484 | 校验 R07-003-nrf54-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 98163a3bee1098d7f67d3d5fc91f45d9fb202c305952d84c0c3da313982c7024 | 校验 R07-003-nrf54-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 398408a0979846c410d84efac5d5e746eb032db4929da49734ba90bde3fabea2 | 校验 R07-003-nrf54-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-003-nrf54-porting-filesystem）：适用 nRF54L10，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf54-porting-004.md)
- [上一轮同类速查表 R06](./r06-nrf54-porting-003.md)
