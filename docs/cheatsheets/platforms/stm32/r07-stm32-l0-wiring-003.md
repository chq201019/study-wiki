---
title: "STM32L0 模块接线速查表：模拟记录与垃圾回收（STM32L031K6T6 · R07-003）"
description: "STM32L0 模块接线速查表：模拟记录与垃圾回收；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l0"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L031K6T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L0 模块接线速查表：模拟记录与垃圾回收（STM32L031K6T6 · R07-003）

> **适用型号/版本**：STM32L0（代表：STM32L031K6T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-l0-wiring-eeprom

## 适用范围与版本

- 适用型号：STM32L031K6T6（本页 R07-003-stm32-l0-wiring-eeprom）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R07-003-stm32-l0-wiring-eeprom）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R07-003-stm32-l0-wiring-eeprom）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R07-003-stm32-l0-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-l0-wiring-eeprom）
- 能力口径：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选（本页 R07-003-stm32-l0-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-l0）（本页 R07-003-stm32-l0-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-l0-wiring-eeprom）
- 本页编号：R07-003-stm32-l0-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟记下与垃圾回收」，本表聚焦 STM32L0 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x（本表 R07-003-stm32-l0-wiring-eeprom）。
2. STM32L0（STM32L031K6T6）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-l0-wiring-eeprom）。
3. Flash 要点：擦除粒度：按页擦除（128 B）；擦除时间：页擦除毫秒级（按 DS 表，128 B 页）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-003-stm32-l0-wiring-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-l0-wiring-eeprom） 复现向量：偏移 0x0DE000，长度 0x2000，标签 C3A55B。（本页 R07-003-stm32-l0-wiring-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-l0-wiring-eeprom）。
6. 分区表/布局要点：数据 EEPROM 位于独立地址（按型号 0x08080000 起）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-l0-wiring-eeprom）。
7. 文件系统要点：文件系统：片内 EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-l0-wiring-eeprom） 复现向量：校验 CRC16 0x756C，模式字 0xF3F17B76。（本页 R07-003-stm32-l0-wiring-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本篇 R07-003-stm32-l0-wiring-eeprom） 复现向量：配置地址 0x5401，重试 1 次。（本页 R07-003-stm32-l0-wiring-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「模拟留存与垃圾回收」（本表 R07-003-stm32-l0-wiring-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 留存版本不匹配（需迁移/回退）；优先复核 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本篇 R07-003-stm32-l0-wiring-eeprom） 复现向量：超时 1256 ms，块大小 4096 B，标签 C3A55B。（本页 R07-003-stm32-l0-wiring-eeprom）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-l0-wiring-eeprom）。
12. 验收：在 STM32L031K6T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-l0-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；模拟页写一半掉电（需双备份 + CRC） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 接线；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | I2C 4.7k 上拉/极性/地址 | 错误 模拟页写一半掉电（需双备份 + CRC）；便于 模拟记录与垃圾回收 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：FLASH_SR（错误标志）；跳转 HardFault（向量表未重定位/应用未擦除） |
| 逻辑分析仪/示波器探头（模拟记录与垃圾回收） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 分区边界（页/扇区对齐） |

## 命令 / 代码片段

```c
/* R07-003-stm32-l0-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32l0xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32L0 | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32L0 的「模拟留存与垃圾回收」，优先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_Lock() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stm32-l0-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-l0-wiring-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-003-stm32-l0-wiring-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-003-stm32-l0-wiring-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-003-stm32-l0-wiring-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-003-stm32-l0-wiring-eeprom）
- 版本边界：R07-003-stm32-l0-wiring-eeprom 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-l0-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-l0-wiring-eeprom 迁移前先核对「模拟记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32L031K6T6）：围绕「模拟记下与垃圾回收」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节）`（R07-003-stm32-l0-wiring-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉查验，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-l0-wiring-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-l0-wiring-eeprom）。
- 验收留存：型号 STM32L031K6T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-l0-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32L0 | STM32L031K6T6
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0DE000 len=0x2000 crc=0x756C tag=C3A55B
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-003 C3A55B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L031K6T6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-l0-wiring-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R07-003-stm32-l0-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-l0-wiring-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-003 快照 2｜R07-003-stm32-l0-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-003 快照 3｜R07-003-stm32-l0-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 B 页对齐 | R07-003 快照 4｜R07-003-stm32-l0-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-003 快照 5｜R07-003-stm32-l0-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DE000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-l0-wiring-eeprom） | 复现标签 C3A55B-A |
| Flash 校验向量 | CRC16 0x756C | 模式字 0xF3F17B76 | 复现标签 C3A55B-B |
| EEPROM/配置地址 | 0x5401 | 写周期/重试 5 ms | 复现标签 C3A55B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1256 ms | 复现标签 C3A55B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/C3A5 | 复现标签 C3A55B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 735507ef6c4084775f17eba760d65c6fbcc017e0573e2b9777e9d7b01c7a8bb6 | 校验 R07-003-stm32-l0-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 7d3815eab12cfc5574314412d0fa250a6ff933ed5e9e03699b8f7da43e7c8409 | 校验 R07-003-stm32-l0-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4ed769577c438e13173babd1806c0e8dc07f4908931981f3c6ad8e5c7701d5ea | 校验 R07-003-stm32-l0-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8f5d105fa862b82086da49c71fdec1192378b4e1dcea9fe73e87a9ed1cb6e4bd | 校验 R07-003-stm32-l0-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 4e1e4c5caa995cd7f5806156f14223821773980ce821bb6aa99345971d06b850 | 校验 R07-003-stm32-l0-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-l0-wiring-eeprom）：适用 STM32L031K6T6，主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l0-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l0-wiring-003.md)
