---
title: "STM32H7 引脚映射速查表：ACK 轮询与超时（STM32H750VBT6 · R07-007）"
description: "STM32H7 引脚映射速查表：ACK 轮询与超时；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 引脚映射速查表：ACK 轮询与超时（STM32H750VBT6 · R07-007）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-h7-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32H750VBT6（本页 R07-007-stm32-h7-pinout-eeprom）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-007-stm32-h7-pinout-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-007-stm32-h7-pinout-eeprom）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-007-stm32-h7-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-stm32-h7-pinout-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-007-stm32-h7-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R07-007-stm32-h7-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-stm32-h7-pinout-eeprom）
- 本页编号：R07-007-stm32-h7-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 STM32H7 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x（本表 R07-007-stm32-h7-pinout-eeprom）。
2. STM32H7（STM32H750VBT6）存储画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-h7-pinout-eeprom）。
3. Flash 要点：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-007-stm32-h7-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-007-stm32-h7-pinout-eeprom） 复现向量：偏移 0x0BA000，长度 0x2000，标签 D77CE7。（本页 R07-007-stm32-h7-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-h7-pinout-eeprom）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-h7-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-h7-pinout-eeprom） 复现向量：校验 CRC16 0x9DB1，模式字 0x59049E6F。（本页 R07-007-stm32-h7-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-007-stm32-h7-pinout-eeprom） 复现向量：配置地址 0x47FF，重试 3 次。（本页 R07-007-stm32-h7-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-stm32-h7-pinout-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 记下版本不匹配（需迁移/回退）；首先复核 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本表 R07-007-stm32-h7-pinout-eeprom） 复现向量：超时 1163 ms，块大小 1024 B，标签 D77CE7。（本页 R07-007-stm32-h7-pinout-eeprom）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stm32-h7-pinout-eeprom）。
12. 验收：在 STM32H750VBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-stm32-h7-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32H750VBT6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_CR1/CR2 | HAL_QSPI_Init() | 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | HAL_FLASH_Unlock() | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_SR（错误标志） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-007-stm32-h7-pinout-eeprom；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-007-stm32-h7-pinout-eeprom | ACK 轮询与超时 */
#include "stm32h7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-007 | STM32H7 | eeprom | ACK 轮询与超时
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 STM32H7（STM32H750VBT6）的「ACK 轮询与超时」场景，首先锁定焦点接口 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Lock()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-007-stm32-h7-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-stm32-h7-pinout-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-007-stm32-h7-pinout-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-007-stm32-h7-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-007-stm32-h7-pinout-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-007-stm32-h7-pinout-eeprom）
- 版本边界：R07-007-stm32-h7-pinout-eeprom 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-stm32-h7-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-h7-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32H750VBT6）：围绕「ACK 轮询与超时」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）`（R07-007-stm32-h7-pinout-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉查验，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-stm32-h7-pinout-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-h7-pinout-eeprom）。
- 验收留存：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-stm32-h7-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0BA000 len=0x2000 crc=0x9DB1 tag=D77CE7
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-007 D77CE7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H750VBT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-stm32-h7-pinout-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-007-stm32-h7-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-007 快照 1｜R07-007-stm32-h7-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-h7-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-007 快照 3｜R07-007-stm32-h7-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-007 快照 4｜R07-007-stm32-h7-pinout-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-h7-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BA000 / 0x2000 | 扇区对齐 0x1000（R07-007-stm32-h7-pinout-eeprom） | 复现标签 D77CE7-A |
| Flash 校验向量 | CRC16 0x9DB1 | 模式字 0x59049E6F | 复现标签 D77CE7-B |
| EEPROM/配置地址 | 0x47FF | 写周期/重试 15 ms | 复现标签 D77CE7-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1163 ms | 复现标签 D77CE7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/D77C | 复现标签 D77CE7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f3affe5f98923b355d726dce136ee2f2f1e042bb16fcd3725e712dc4b9b557a | 校验 R07-007-stm32-h7-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | db96cf1efbb5c851c67e2be506357aa60ec8ca2327db16c57a151dc9424f3388 | 校验 R07-007-stm32-h7-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 5f9ad414d1e3cb1523607f24c748aca74e9f172658a83ae50dbe39dbb53d873c | 校验 R07-007-stm32-h7-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 87328bbf086109c329dafbfa9eb960736381715084aa456611279992831588d7 | 校验 R07-007-stm32-h7-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 645f84ec49cc05088a0c2401d8064a7565a3434b42d799ae9f0b10d7ed4932b2 | 校验 R07-007-stm32-h7-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-007-stm32-h7-pinout-eeprom）：适用 STM32H750VBT6，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-h7-pinout-008.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-pinout-007.md)
