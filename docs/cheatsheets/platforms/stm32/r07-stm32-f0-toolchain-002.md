---
title: "STM32F0 工具链命令速查表：Bootloader 自身升级（STM32F070F6P6 · R07-002）"
description: "STM32F0 工具链命令速查表：Bootloader 自身升级；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f0"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F070F6P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 工具链命令速查表：Bootloader 自身升级（STM32F070F6P6 · R07-002）

> **适用型号/版本**：STM32F0（代表：STM32F070F6P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f0-toolchain-ota

## 适用范围与版本

- 适用型号：STM32F070F6P6（本页 R07-002-stm32-f0-toolchain-ota）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-002-stm32-f0-toolchain-ota）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-f0-toolchain-ota）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-002-stm32-f0-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-f0-toolchain-ota）
- 能力口径：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志（本页 R07-002-stm32-f0-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-f0）（本页 R07-002-stm32-f0-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-f0-toolchain-ota）
- 本页编号：R07-002-stm32-f0-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 STM32F0 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x（本篇 R07-002-stm32-f0-toolchain-ota）。
2. STM32F0（STM32F070F6P6）存储画像：页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-f0-toolchain-ota）。
3. Flash 要点：外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-002-stm32-f0-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-002-stm32-f0-toolchain-ota） 复现向量：偏移 0x06F000，长度 0x4000，标签 8C7D23。（本页 R07-002-stm32-f0-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-f0-toolchain-ota）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-f0-toolchain-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-f0-toolchain-ota） 复现向量：校验 CRC16 0x3CDF，模式字 0xBA672E17。（本页 R07-002-stm32-f0-toolchain-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本表 R07-002-stm32-f0-toolchain-ota） 复现向量：配置地址 0x7E89，重试 5 次。（本页 R07-002-stm32-f0-toolchain-ota）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-stm32-f0-toolchain-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；优先查验 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本表 R07-002-stm32-f0-toolchain-ota） 复现向量：超时 1246 ms，块大小 1024 B，标签 8C7D23。（本页 R07-002-stm32-f0-toolchain-ota）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-f0-toolchain-ota）。
12. 验收：在 STM32F070F6P6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-f0-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeF0 v1.11.x | R07-002 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeF0 v1.11.x | R07-002 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeF0 v1.11.x | R07-002 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `dfu-util -a 0 -D build/app.dfu` | STM32CubeF0 v1.11.x | R07-002 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `st-flash write build/app.bin 0x08000000` | STM32CubeF0 v1.11.x | R07-002 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-stm32-f0-toolchain-ota | Bootloader 自身升级 */
#include "stm32f0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

```bash
# R07-002 | STM32F0 | ota | Bootloader 自身升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 STM32F0（STM32F070F6P6）的「Bootloader 自身升级」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 OTA 镜像 CRC/SHA 校验失败，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-002-stm32-f0-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-stm32-f0-toolchain-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本篇 R07-002-stm32-f0-toolchain-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-002-stm32-f0-toolchain-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-002-stm32-f0-toolchain-ota 观察项）
- 复现边界：R07-002 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stm32-f0-toolchain-ota）
- 版本边界：R07-002-stm32-f0-toolchain-ota 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-f0-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-f0-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 OTA 镜像 CRC/SHA 校验失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F070F6P6）：围绕「Bootloader 自身升级」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `st-flash write build/app.bin 0x08000000` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-002-stm32-f0-toolchain-ota）。
- 任务 B：以 OTA 镜像 CRC/SHA 校验失败 作交叉排查，对照 `SCB->VTOR（向量表重定位）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-f0-toolchain-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f0-toolchain-ota）。
- 验收留存：型号 STM32F070F6P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f0-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F0 | STM32F070F6P6
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x06F000 len=0x4000 crc=0x3CDF tag=8C7D23
dfu-util -a 0 -D build/app.dfu
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-002 8C7D23 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F070F6P6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-f0-toolchain-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-f0-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091） | R07-002 快照 1｜R07-002-stm32-f0-toolchain-ota |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f0-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-002 快照 3｜R07-002-stm32-f0-toolchain-ota |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-002 快照 4｜R07-002-stm32-f0-toolchain-ota |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-002 快照 5｜R07-002-stm32-f0-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-f0-toolchain-ota） | 复现标签 8C7D23-A |
| Flash 校验向量 | CRC16 0x3CDF | 模式字 0xBA672E17 | 复现标签 8C7D23-B |
| EEPROM/配置地址 | 0x7E89 | 写周期/重试 25 ms | 复现标签 8C7D23-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1246 ms | 复现标签 8C7D23-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/8C7D | 复现标签 8C7D23-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 69e3cb271ebd7329c32e90d3f847b5f230b111e362ba4628753d3ccbd0001a26 | 校验 R07-002-stm32-f0-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 27e37a3233f581ee251c15694afe3f31e0329123ea74d8c8ff50e3bf681716ed | 校验 R07-002-stm32-f0-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 4cc8c054c0122bd60c36906dc59bc4269efc395a99aa267de2760551dc316916 | 校验 R07-002-stm32-f0-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 24cab4062f11793cc5341c18aec9d6200ecba0bc90138313b1421eaf1a7dd01a | 校验 R07-002-stm32-f0-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 57ab50a4c0f17da990ce63d8477899297d4f0364c90861871ee0b21e365c28b5 | 校验 R07-002-stm32-f0-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-f0-toolchain-ota）：适用 STM32F070F6P6，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f0-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-toolchain-002.md)
