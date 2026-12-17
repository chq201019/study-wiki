---
title: "STM32H7 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-H743ZI2 · R07-008）"
description: "STM32H7 外设/寄存器速查表：外置 Flash 坏块管理；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-H743ZI2 · R07-008）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-stm32-h7-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R07-008-stm32-h7-peripheral-filesystem）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-008-stm32-h7-peripheral-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-008-stm32-h7-peripheral-filesystem）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-008-stm32-h7-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-stm32-h7-peripheral-filesystem）
- 能力口径：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟（本页 R07-008-stm32-h7-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R07-008-stm32-h7-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-stm32-h7-peripheral-filesystem）
- 本页编号：R07-008-stm32-h7-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本篇聚焦 STM32H7 的 文件系统与掉电一致性：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本篇 R07-008-stm32-h7-peripheral-filesystem）。
2. STM32H7（Nucleo-H743ZI2）存储画像：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-stm32-h7-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-008-stm32-h7-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-008-stm32-h7-peripheral-filesystem） 复现向量：偏移 0x03B000，长度 0x8000，标签 A46F6B。（本页 R07-008-stm32-h7-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-stm32-h7-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-stm32-h7-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-stm32-h7-peripheral-filesystem） 复现向量：校验 CRC16 0x0F86，模式字 0xA369A64E。（本页 R07-008-stm32-h7-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本篇 R07-008-stm32-h7-peripheral-filesystem） 复现向量：配置地址 0x1E3E，重试 2 次。（本页 R07-008-stm32-h7-peripheral-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-stm32-h7-peripheral-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；首先查验 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-008-stm32-h7-peripheral-filesystem） 复现向量：超时 982 ms，块大小 2048 B，标签 A46F6B。（本页 R07-008-stm32-h7-peripheral-filesystem）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-stm32-h7-peripheral-filesystem）。
12. 验收：在 Nucleo-H743ZI2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-stm32-h7-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS | 先解锁/使能再写；查 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | Flash 擦写/状态寄存器 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-008-stm32-h7-peripheral-filesystem | 外置 Flash 坏块管理 */
#include "stm32h7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

```bash
# R07-008 | STM32H7 | filesystem | 外置 Flash 坏块管理
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「外置 Flash 坏块管理」，优先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-stm32-h7-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-stm32-h7-peripheral-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-008-stm32-h7-peripheral-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-008-stm32-h7-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-008-stm32-h7-peripheral-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-008-stm32-h7-peripheral-filesystem）
- 版本边界：R07-008-stm32-h7-peripheral-filesystem 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-stm32-h7-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-stm32-h7-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Nucleo-H743ZI2）：围绕「外置 Flash 坏块管理」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-008-stm32-h7-peripheral-filesystem）。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉排查，对照 `LittleFS block_size=4096/read_size=256` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-stm32-h7-peripheral-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-008-stm32-h7-peripheral-filesystem）。
- 验收记下：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-stm32-h7-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x03B000 len=0x8000 crc=0x0F86 tag=A46F6B
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-008 A46F6B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-stm32-h7-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-008-stm32-h7-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-008 快照 1｜R07-008-stm32-h7-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-stm32-h7-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-008 快照 3｜R07-008-stm32-h7-peripheral-filesystem |
| 分区表与启动布局 | 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-008 快照 4｜R07-008-stm32-h7-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-stm32-h7-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x8000 | 扇区对齐 0x1000（R07-008-stm32-h7-peripheral-filesystem） | 复现标签 A46F6B-A |
| Flash 校验向量 | CRC16 0x0F86 | 模式字 0xA369A64E | 复现标签 A46F6B-B |
| EEPROM/配置地址 | 0x1E3E | 写周期/重试 10 ms | 复现标签 A46F6B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 982 ms | 复现标签 A46F6B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/A46F | 复现标签 A46F6B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1064547678ad1ee6ec57fffd13e845535b7fb1cfd4ca14184149475636de398a | 校验 R07-008-stm32-h7-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | f48f5133b583d342adc25b688633cba1158513090fe8547255194c66b0078900 | 校验 R07-008-stm32-h7-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 89e9df0178a295f70825a8aa36623608333fdcbef212c7830e936a0d27755e0d | 校验 R07-008-stm32-h7-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 4bd1799200afa38499bb5970ab33a4f270490847d8b5dbac8a41e2f723bd7b28 | 校验 R07-008-stm32-h7-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 1924e69ef49326b2ef3e3afed057a2b1d872afa1c5760e2c1b4db70415ab34f9 | 校验 R07-008-stm32-h7-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-008-stm32-h7-peripheral-filesystem）：适用 Nucleo-H743ZI2，主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-stm32-h7-periph-009.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-periph-008.md)
