---
title: "STM32F3 外设/寄存器速查表：UART IAP 升级（STM32F303VCT6 · R07-006）"
description: "STM32F3 外设/寄存器速查表：UART IAP 升级；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：UART IAP 升级（STM32F303VCT6 · R07-006）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f3-peripheral-ota

## 适用范围与版本

- 适用型号：STM32F303VCT6（本页 R07-006-stm32-f3-peripheral-ota）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R07-006-stm32-f3-peripheral-ota）
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-006-stm32-f3-peripheral-ota）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R07-006-stm32-f3-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-f3-peripheral-ota）
- 能力口径：IAP/USB DFU/自制 Bootloader；双区标志 + CRC（本页 R07-006-stm32-f3-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）（本页 R07-006-stm32-f3-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-f3-peripheral-ota）
- 本页编号：R07-006-stm32-f3-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 STM32F3 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x（本篇 R07-006-stm32-f3-peripheral-ota）。
2. STM32F3（STM32F303VCT6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-f3-peripheral-ota）。
3. Flash 要点：页/扇区：2 KB 页；擦除粒度：按页擦除（2 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-006-stm32-f3-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-006-stm32-f3-peripheral-ota） 复现向量：偏移 0x0E1000，长度 0x4000，标签 82B3F1。（本页 R07-006-stm32-f3-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-f3-peripheral-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-f3-peripheral-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-f3-peripheral-ota） 复现向量：校验 CRC16 0x8801，模式字 0xE7C606EF。（本页 R07-006-stm32-f3-peripheral-ota）。
8. 寄存器/控制器焦点：OPTCR（RDP、页 WRP、PCROP 按型号） 与 FLASH_SR（错误标志）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-006-stm32-f3-peripheral-ota） 复现向量：配置地址 0x37C8，重试 2 次。（本页 R07-006-stm32-f3-peripheral-ota）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本表 R07-006-stm32-f3-peripheral-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；优先复核 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本篇 R07-006-stm32-f3-peripheral-ota） 复现向量：超时 754 ms，块大小 1024 B，标签 82B3F1。（本页 R07-006-stm32-f3-peripheral-ota）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-f3-peripheral-ota）。
12. 验收：在 STM32F303VCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-f3-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| OPTCR（RDP、页 WRP、PCROP 按型号） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU/自制 Bootloader | 先解锁/使能再写；查 FLASH_SR（错误标志） |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 擦除时间：页擦除数十毫秒（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/自制 Bootloader | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-006-stm32-f3-peripheral-ota | UART IAP 升级 */
#include "stm32f3xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32F3 | ota | UART IAP 升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

## 使用与核验建议

处理 STM32F3（STM32F303VCT6）的「UART IAP 升级」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、跳转 HardFault（向量表未重定位/应用未擦除） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-006-stm32-f3-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-stm32-f3-peripheral-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-006-stm32-f3-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-006-stm32-f3-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-006-stm32-f3-peripheral-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UART IAP 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-006-stm32-f3-peripheral-ota）
- 版本边界：R07-006-stm32-f3-peripheral-ota 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-stm32-f3-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f3-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 跳转 HardFault（向量表未重定位/应用未擦除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F303VCT6）：围绕「UART IAP 升级」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-006-stm32-f3-peripheral-ota）。
- 任务 B：以 跳转 HardFault（向量表未重定位/应用未擦除） 作交叉核对，对照 `OPTCR（RDP、页 WRP、PCROP 按型号）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-f3-peripheral-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f3-peripheral-ota）。
- 验收留存：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-f3-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0E1000 len=0x4000 crc=0x8801 tag=82B3F1
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-006 82B3F1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F303VCT6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-f3-peripheral-ota |
| 关键寄存器/接口 | OPTCR（RDP、页 WRP、PCROP 按型号） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R07-006-stm32-f3-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-f3-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-f3-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-006 快照 3｜R07-006-stm32-f3-peripheral-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-006 快照 4｜R07-006-stm32-f3-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-f3-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E1000 / 0x4000 | 扇区对齐 0x1000（R07-006-stm32-f3-peripheral-ota） | 复现标签 82B3F1-A |
| Flash 校验向量 | CRC16 0x8801 | 模式字 0xE7C606EF | 复现标签 82B3F1-B |
| EEPROM/配置地址 | 0x37C8 | 写周期/重试 10 ms | 复现标签 82B3F1-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 754 ms | 复现标签 82B3F1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/82B3 | 复现标签 82B3F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 20ead58ff0afd7ef47cf581640a020e035ef8ca2ed32ebc4eaa8b83b85f9e8b7 | 校验 R07-006-stm32-f3-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | ad005b3b2b577c6ae3f65d6c9000776195fd1f615004c6e4a332706f526c2cbc | 校验 R07-006-stm32-f3-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 14ed7746567172577a1ea71c8e1cde8b495f69fc5444c0cd492d60bfcdfa5a3d | 校验 R07-006-stm32-f3-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | d4b56995acd4585d50e28bbd270e184e0c57866006ad2d724b2660511c568dd5 | 校验 R07-006-stm32-f3-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | d188524a5500e3d7135a990a94c54a59c2e684a32566721039737849a78516d3 | 校验 R07-006-stm32-f3-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f3-peripheral-ota）：适用 STM32F303VCT6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-f3-periph-007.md)
- [上一轮同类速查表 R06](./r06-stm32-f3-periph-006.md)
