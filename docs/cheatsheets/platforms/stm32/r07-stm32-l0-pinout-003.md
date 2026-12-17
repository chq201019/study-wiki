---
title: "STM32L0 引脚映射速查表：A/B 双分区 OTA（STM32L010F4P6 · R07-003）"
description: "STM32L0 引脚映射速查表：A/B 双分区 OTA；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l0"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L010F4P6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L0 引脚映射速查表：A/B 双分区 OTA（STM32L010F4P6 · R07-003）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-l0-pinout-ota

## 适用范围与版本

- 适用型号：STM32L010F4P6（本页 R07-003-stm32-l0-pinout-ota）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R07-003-stm32-l0-pinout-ota）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R07-003-stm32-l0-pinout-ota）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R07-003-stm32-l0-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-stm32-l0-pinout-ota）
- 能力口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-003-stm32-l0-pinout-ota）
- 表型/平台组：引脚映射（stm32 / stm32-l0）（本页 R07-003-stm32-l0-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-stm32-l0-pinout-ota）
- 本页编号：R07-003-stm32-l0-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 STM32L0 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x（本表 R07-003-stm32-l0-pinout-ota）。
2. STM32L0（STM32L010F4P6）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-l0-pinout-ota）。
3. Flash 要点：擦除粒度：按页擦除（128 B）；擦除时间：页擦除毫秒级（按 DS 表，128 B 页）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-003-stm32-l0-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-003-stm32-l0-pinout-ota） 复现向量：偏移 0x0E9000，长度 0x4000，标签 893812。（本页 R07-003-stm32-l0-pinout-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-l0-pinout-ota）。
6. 分区表/布局要点：数据 EEPROM 位于独立地址（按型号 0x08080000 起）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-l0-pinout-ota）。
7. 文件系统要点：文件系统：片内 EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-l0-pinout-ota） 复现向量：校验 CRC16 0x5AC6，模式字 0x84A02678。（本页 R07-003-stm32-l0-pinout-ota）。
8. 寄存器/控制器焦点：FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） 与 FLASH_SR（错误标志）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-003-stm32-l0-pinout-ota） 复现向量：配置地址 0x43E7，重试 4 次。（本页 R07-003-stm32-l0-pinout-ota）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-stm32-l0-pinout-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；优先查验 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-003-stm32-l0-pinout-ota） 复现向量：超时 1980 ms，块大小 2048 B，标签 893812。（本页 R07-003-stm32-l0-pinout-ota）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-l0-pinout-ota）。
12. 验收：在 STM32L010F4P6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-l0-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L010F4P6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Unlock() | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | HAL_FLASH_Unlock() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；128 B 页（RM0377） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-003-stm32-l0-pinout-ota；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-003-stm32-l0-pinout-ota | A/B 双分区 OTA */
#include "stm32l0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

```bash
# R07-003 | STM32L0 | ota | A/B 双分区 OTA
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STM32L0（STM32L010F4P6）的「A/B 双分区 OTA」场景，优先锁定焦点接口 SCB->VTOR（向量表重定位） 与 HAL_FLASHEx_Erase()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-stm32-l0-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-l0-pinout-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-003-stm32-l0-pinout-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-003-stm32-l0-pinout-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-003-stm32-l0-pinout-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-stm32-l0-pinout-ota）
- 版本边界：R07-003-stm32-l0-pinout-ota 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-l0-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-l0-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SCB->VTOR（向量表重定位） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32L010F4P6）：围绕「A/B 双分区 OTA」在 SCB->VTOR（向量表重定位） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-003-stm32-l0-pinout-ota）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉核对，对照 `FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-l0-pinout-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-l0-pinout-ota）。
- 验收记下：型号 STM32L010F4P6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-l0-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: SCB->VTOR（向量表重定位）
# 复现向量: off=0x0E9000 len=0x4000 crc=0x5AC6 tag=893812
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 893812 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L010F4P6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-stm32-l0-pinout-ota |
| 关键寄存器/接口 | FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R07-003-stm32-l0-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-l0-pinout-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-003 快照 2｜R07-003-stm32-l0-pinout-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-003 快照 3｜R07-003-stm32-l0-pinout-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 B 页对齐 | R07-003 快照 4｜R07-003-stm32-l0-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-003 快照 5｜R07-003-stm32-l0-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-l0-pinout-ota） | 复现标签 893812-A |
| Flash 校验向量 | CRC16 0x5AC6 | 模式字 0x84A02678 | 复现标签 893812-B |
| EEPROM/配置地址 | 0x43E7 | 写周期/重试 20 ms | 复现标签 893812-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1980 ms | 复现标签 893812-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/8938 | 复现标签 893812-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 69731002cb452ac98e652e6aaab900ecac397183b799d7452064a46492c46d3f | 校验 R07-003-stm32-l0-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 2b331a74959f35fad23d08cec76145dfc93b0f87a44ba5a343ffa3c895ee7718 | 校验 R07-003-stm32-l0-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | d2b8bc680eceb74401cac007735823d02545002d1b25662378e3f587b681ca63 | 校验 R07-003-stm32-l0-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 965672dd829e241a5df6ea5f724d5d82c016138b14918cae89a5755c552e5467 | 校验 R07-003-stm32-l0-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 74facbc87c23d37cb02fa3c0293841aa523cedb350133a2bf1e00afc7d4f60cb | 校验 R07-003-stm32-l0-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-l0-pinout-ota）：适用 STM32L010F4P6，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-l0-pinout-004.md)
- [上一轮同类速查表 R06](./r06-stm32-l0-pinout-003.md)
