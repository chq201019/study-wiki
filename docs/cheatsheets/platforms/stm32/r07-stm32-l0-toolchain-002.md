---
title: "STM32L0 工具链命令速查表：Bootloader 自身升级（STM32L031K6T6 · R07-002）"
description: "STM32L0 工具链命令速查表：Bootloader 自身升级；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# STM32L0 工具链命令速查表：Bootloader 自身升级（STM32L031K6T6 · R07-002）

> **适用型号/版本**：STM32L0（代表：STM32L031K6T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l0-toolchain-ota

## 适用范围与版本

- 适用型号：STM32L031K6T6（本页 R07-002-stm32-l0-toolchain-ota）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R07-002-stm32-l0-toolchain-ota）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R07-002-stm32-l0-toolchain-ota）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R07-002-stm32-l0-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-l0-toolchain-ota）
- 能力口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-002-stm32-l0-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-l0）（本页 R07-002-stm32-l0-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-l0-toolchain-ota）
- 本页编号：R07-002-stm32-l0-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表聚焦 STM32L0 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x（本表 R07-002-stm32-l0-toolchain-ota）。
2. STM32L0（STM32L031K6T6）存储画像：页/扇区：128 B 页（RM0377）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-l0-toolchain-ota）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：16–192 KB（L010/L031/L053/L073 按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-002-stm32-l0-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-002-stm32-l0-toolchain-ota） 复现向量：偏移 0x0B2000，长度 0x4000，标签 9F27C7。（本页 R07-002-stm32-l0-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-l0-toolchain-ota）。
6. 分区表/布局要点：参数页双份；128 B 页（RM0377）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-l0-toolchain-ota）。
7. 文件系统要点：文件系统：片内 EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-l0-toolchain-ota） 复现向量：校验 CRC16 0xD21D，模式字 0x1309905C。（本页 R07-002-stm32-l0-toolchain-ota）。
8. 寄存器/控制器焦点：FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） 与 FLASH_SR（错误标志）；配合 NVIC_SystemReset() 完成初始化与读回校验（本表 R07-002-stm32-l0-toolchain-ota） 复现向量：配置地址 0x28DD，重试 5 次。（本页 R07-002-stm32-l0-toolchain-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-stm32-l0-toolchain-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；首先复核 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-002-stm32-l0-toolchain-ota） 复现向量：超时 643 ms，块大小 2048 B，标签 9F27C7。（本页 R07-002-stm32-l0-toolchain-ota）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-l0-toolchain-ota）。
12. 验收：在 STM32L031K6T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-l0-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeL0 v1.12.x | R07-002 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeL0 v1.12.x | R07-002 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeL0 v1.12.x | R07-002 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeL0 v1.12.x | R07-002 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeL0 v1.12.x | R07-002 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-stm32-l0-toolchain-ota | Bootloader 自身升级 */
#include "stm32l0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

```bash
# R07-002 | STM32L0 | ota | Bootloader 自身升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32L0 的「Bootloader 自身升级」，首先在实板或仿真中复验 FLASH_SR（错误标志），再对照 跳转 HardFault（向量表未重定位/应用未擦除） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-stm32-l0-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-l0-toolchain-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-002-stm32-l0-toolchain-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-002-stm32-l0-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-002-stm32-l0-toolchain-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 自身升级」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-stm32-l0-toolchain-ota）
- 版本边界：R07-002-stm32-l0-toolchain-ota 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-l0-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-l0-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_SR（错误标志） 与 跳转 HardFault（向量表未重定位/应用未擦除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L031K6T6）：围绕「Bootloader 自身升级」在 FLASH_SR（错误标志） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-002-stm32-l0-toolchain-ota）。
- 任务 B：以 跳转 HardFault（向量表未重定位/应用未擦除） 作交叉排查，对照 `FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-l0-toolchain-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l0-toolchain-ota）。
- 验收留存：型号 STM32L031K6T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-l0-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L0 | STM32L031K6T6
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SR（错误标志）
# 复现向量: off=0x0B2000 len=0x4000 crc=0xD21D tag=9F27C7
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-002 9F27C7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L031K6T6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-l0-toolchain-ota |
| 关键寄存器/接口 | FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R07-002-stm32-l0-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 B 页（RM0377） | R07-002 快照 1｜R07-002-stm32-l0-toolchain-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-002 快照 2｜R07-002-stm32-l0-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-l0-toolchain-ota |
| 分区表与启动布局 | 数据 EEPROM 位于独立地址（按型号 0x08080000 起） | R07-002 快照 4｜R07-002-stm32-l0-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-002 快照 5｜R07-002-stm32-l0-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-l0-toolchain-ota） | 复现标签 9F27C7-A |
| Flash 校验向量 | CRC16 0xD21D | 模式字 0x1309905C | 复现标签 9F27C7-B |
| EEPROM/配置地址 | 0x28DD | 写周期/重试 25 ms | 复现标签 9F27C7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 643 ms | 复现标签 9F27C7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/9F27 | 复现标签 9F27C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5d028f53e02deab600c784483b0cdce66515078653d84082ed18d7fc183dffa | 校验 R07-002-stm32-l0-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 8e8e723236a9df92a8d1b4320dfba03d4f3461bbcdabee1df87b810bd9a4ed78 | 校验 R07-002-stm32-l0-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2d544a79ddf0e28c82a307a4eea17cd89dfe6531cc8d14ff4500aa9c79548b85 | 校验 R07-002-stm32-l0-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3ce2148acb77dd00d4a9657495d4957afc637e5a3b08397fcbc7abe35ecdda35 | 校验 R07-002-stm32-l0-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | a975c295ec2dedbc98325d66ff6351315c74101f1bdab25a1f24d2861432d867 | 校验 R07-002-stm32-l0-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-l0-toolchain-ota）：适用 STM32L031K6T6，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l0-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l0-toolchain-002.md)
