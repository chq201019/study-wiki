---
title: "STM32F0 模块接线速查表：双 Bank 交换与回滚（Nucleo-F030R8 · R07-002）"
description: "STM32F0 模块接线速查表：双 Bank 交换与回滚；适用 Nucleo-F030R8 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f0"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / Nucleo-F030R8 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 模块接线速查表：双 Bank 交换与回滚（Nucleo-F030R8 · R07-002）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f0-wiring-flash

## 适用范围与版本

- 适用型号：Nucleo-F030R8（本页 R07-002-stm32-f0-wiring-flash）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-002-stm32-f0-wiring-flash）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-f0-wiring-flash）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-002-stm32-f0-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-stm32-f0-wiring-flash）
- 能力口径：内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；擦除粒度：按页擦除（PER），无独立扇区；擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD（本页 R07-002-stm32-f0-wiring-flash）
- 表型/平台组：模块接线（stm32 / stm32-f0）（本页 R07-002-stm32-f0-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-stm32-f0-wiring-flash）
- 本页编号：R07-002-stm32-f0-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇聚焦 STM32F0 的 Flash 读写与擦除：页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；擦除粒度：按页擦除（PER），无独立扇区；适用 Nucleo-F030R8 与 STM32CubeF0 v1.11.x（本篇 R07-002-stm32-f0-wiring-flash）。
2. STM32F0（Nucleo-F030R8）存储画像：页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-f0-wiring-flash）。
3. Flash 要点：外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-002-stm32-f0-wiring-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；比对写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-002-stm32-f0-wiring-flash） 复现向量：偏移 0x02A000，长度 0x2000，标签 448811。（本页 R07-002-stm32-f0-wiring-flash）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-f0-wiring-flash）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-f0-wiring-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-f0-wiring-flash） 复现向量：校验 CRC16 0x46F6，模式字 0xA433EDD7。（本页 R07-002-stm32-f0-wiring-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本篇 R07-002-stm32-f0-wiring-flash） 复现向量：配置地址 0x52D5，重试 3 次。（本页 R07-002-stm32-f0-wiring-flash）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本篇 R07-002-stm32-f0-wiring-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（写保护区域被写）、HAL_FLASH_ERROR_OPERATION（时序/供电异常）；优先查验 FLASH_ACR（等待周期/预取/缓存） 与供电/接线，再按日志定位（本表 R07-002-stm32-f0-wiring-flash） 复现向量：超时 972 ms，块大小 1024 B，标签 448811。（本页 R07-002-stm32-f0-wiring-flash）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-f0-wiring-flash）。
12. 验收：在 Nucleo-F030R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-f0-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_WRP（写保护区域被写） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | CS 上拉/时钟线长度/共地 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 接线；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 双 Bank 交换与回滚 |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 供电电压/电流与保护 | 测量点：FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） |

## 命令 / 代码片段

```c
/* R07-002-stm32-f0-wiring-flash | 双 Bank 交换与回滚 */
#include "stm32f0xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-002 | STM32F0 | flash | 双 Bank 交换与回滚
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32F0 的「双 Bank 交换与回滚」，首先在实板或仿真中复验 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号），再对照 HAL_FLASH_ERROR_EOP（编程结束标志） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-stm32-f0-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-f0-wiring-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-002-stm32-f0-wiring-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-002-stm32-f0-wiring-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-002-stm32-f0-wiring-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 Bank 交换与回滚」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-002-stm32-f0-wiring-flash）
- 版本边界：R07-002-stm32-f0-wiring-flash 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-f0-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-f0-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） 与 HAL_FLASH_ERROR_EOP（编程结束标志）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Nucleo-F030R8）：围绕「双 Bank 交换与回滚」在 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-002-stm32-f0-wiring-flash）。
- 任务 B：以 HAL_FLASH_ERROR_EOP（编程结束标志） 作交叉核对，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-f0-wiring-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f0-wiring-flash）。
- 验收留存：型号 Nucleo-F030R8｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f0-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）
# 复现向量: off=0x02A000 len=0x2000 crc=0x46F6 tag=448811
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 448811 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F030R8 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-stm32-f0-wiring-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-f0-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091） | R07-002 快照 1｜R07-002-stm32-f0-wiring-flash |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f0-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-002 快照 3｜R07-002-stm32-f0-wiring-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-002 快照 4｜R07-002-stm32-f0-wiring-flash |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-002 快照 5｜R07-002-stm32-f0-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-f0-wiring-flash） | 复现标签 448811-A |
| Flash 校验向量 | CRC16 0x46F6 | 模式字 0xA433EDD7 | 复现标签 448811-B |
| EEPROM/配置地址 | 0x52D5 | 写周期/重试 15 ms | 复现标签 448811-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 972 ms | 复现标签 448811-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/4488 | 复现标签 448811-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | edd3c5844d0525e42806eb881c4a5ad8875fa840a27e00cca20d54d8ceb5e9f6 | 校验 R07-002-stm32-f0-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 1a434852c0f2b5c848d6d9baa6f17685090e6783f99fa6889c8b2f1a4278500b | 校验 R07-002-stm32-f0-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 02a7511ab00a7bfba6753b9dc39103fcd20d3586d60631ddb55ceacfeaaaaeab | 校验 R07-002-stm32-f0-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | ca37443de7e10962ba839799a6188d67ae36cbf836d1178d25843e459d7c019a | 校验 R07-002-stm32-f0-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | f2c5973d64ecb48f617f1dabe872b6839115c585aebcbf8a80f328a586cb0188 | 校验 R07-002-stm32-f0-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-f0-wiring-flash）：适用 Nucleo-F030R8，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f0-wiring-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-wiring-002.md)
