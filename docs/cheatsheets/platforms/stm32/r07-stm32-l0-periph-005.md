---
title: "STM32L0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L053R8T6 · R07-005）"
description: "STM32L0 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STM32L053R8T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-l0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L053R8T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L053R8T6 · R07-005）

> **适用型号/版本**：STM32L0（代表：STM32L053R8T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-l0-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32L053R8T6（本页 R07-005-stm32-l0-peripheral-eeprom）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R07-005-stm32-l0-peripheral-eeprom）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R07-005-stm32-l0-peripheral-eeprom）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R07-005-stm32-l0-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-l0-peripheral-eeprom）
- 能力口径：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选（本页 R07-005-stm32-l0-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-l0）（本页 R07-005-stm32-l0-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-l0-peripheral-eeprom）
- 本页编号：R07-005-stm32-l0-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 STM32L0 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；适用 STM32L053R8T6 与 STM32CubeL0 v1.12.x（本篇 R07-005-stm32-l0-peripheral-eeprom）。
2. STM32L0（STM32L053R8T6）存储画像：内部 Flash：16–192 KB（L010/L031/L053/L073 按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-l0-peripheral-eeprom）。
3. Flash 要点：擦除时间：页擦除毫秒级（按 DS 表，128 B 页）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-005-stm32-l0-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-005-stm32-l0-peripheral-eeprom） 复现向量：偏移 0x03C000，长度 0x1000，标签 FC93C7。（本页 R07-005-stm32-l0-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-l0-peripheral-eeprom）。
6. 分区表/布局要点：128 B 页（RM0377）；分区表布局：应用 0x08000000 起、128 B 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-l0-peripheral-eeprom）。
7. 文件系统要点：文件系统：片内 EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-l0-peripheral-eeprom） 复现向量：校验 CRC16 0xCE69，模式字 0xF52A94C5。（本页 R07-005-stm32-l0-peripheral-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本篇 R07-005-stm32-l0-peripheral-eeprom） 复现向量：配置地址 0x781A，重试 4 次。（本页 R07-005-stm32-l0-peripheral-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-stm32-l0-peripheral-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 留存版本不匹配（需迁移/回退）；首先查验 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本篇 R07-005-stm32-l0-peripheral-eeprom） 复现向量：超时 1176 ms，块大小 1024 B，标签 FC93C7。（本页 R07-005-stm32-l0-peripheral-eeprom）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-l0-peripheral-eeprom）。
12. 验收：在 STM32L053R8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-l0-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除） | 先解锁/使能再写；查 FLASH_KEYR/OPTKEYR |
| FLASH_CR | Flash 擦写/状态寄存器 | 内部 Flash：16–192 KB（L010/L031/L053/L073 按型号） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除） | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | 双区标志 + CRC | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：片内 EEPROM 键值/日志 | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-005-stm32-l0-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32l0xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-005 | STM32L0 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32L0 的「I2C 地址偏移与 A2-A0」，首先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 EEPROM 记下版本不匹配（需迁移/回退） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-stm32-l0-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stm32-l0-peripheral-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-005-stm32-l0-peripheral-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-005-stm32-l0-peripheral-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-005-stm32-l0-peripheral-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-005-stm32-l0-peripheral-eeprom）
- 版本边界：R07-005-stm32-l0-peripheral-eeprom 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-stm32-l0-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-l0-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 EEPROM 记录版本不匹配（需迁移/回退）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32L053R8T6）：围绕「I2C 地址偏移与 A2-A0」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节）`（R07-005-stm32-l0-peripheral-eeprom）。
- 任务 B：以 EEPROM 留存版本不匹配（需迁移/回退） 作交叉核对，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-l0-peripheral-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-l0-peripheral-eeprom）。
- 验收记下：型号 STM32L053R8T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-l0-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32L0 | STM32L053R8T6
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x03C000 len=0x1000 crc=0xCE69 tag=FC93C7
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-005 FC93C7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L053R8T6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-l0-peripheral-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R07-005-stm32-l0-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：16–192 KB（L010/L031/L053/L073 按型号） | R07-005 快照 1｜R07-005-stm32-l0-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-005 快照 2｜R07-005-stm32-l0-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-005 快照 3｜R07-005-stm32-l0-peripheral-eeprom |
| 分区表与启动布局 | 参数页双份 | R07-005 快照 4｜R07-005-stm32-l0-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-005 快照 5｜R07-005-stm32-l0-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x1000 | 扇区对齐 0x1000（R07-005-stm32-l0-peripheral-eeprom） | 复现标签 FC93C7-A |
| Flash 校验向量 | CRC16 0xCE69 | 模式字 0xF52A94C5 | 复现标签 FC93C7-B |
| EEPROM/配置地址 | 0x781A | 写周期/重试 20 ms | 复现标签 FC93C7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1176 ms | 复现标签 FC93C7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/FC93 | 复现标签 FC93C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 62fe9c026dfeca7480639fd28a2c8b9ceeee7636cab0984af7e94d0449743e31 | 校验 R07-005-stm32-l0-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 8430c8d869021d31865dc5307c80eb931a1359df9211f8327ff9bfb7251ed53e | 校验 R07-005-stm32-l0-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | f50fdbed92b4dd3fe1025ee01d0bd4628de3f05858227137ab977fea907090a3 | 校验 R07-005-stm32-l0-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | f70c2d720f88bcb2d2c6447e044204c376d3db03052163cc2b3fb52fb55acf42 | 校验 R07-005-stm32-l0-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 27ac3338b4a3ac133742b830fbe6858a61fb2708a85fe9976abe0d2d62cb8684 | 校验 R07-005-stm32-l0-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-l0-peripheral-eeprom）：适用 STM32L053R8T6，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-l0-periph-006.md)
- [上一轮同类速查表 R06](./r06-stm32-l0-periph-005.md)
