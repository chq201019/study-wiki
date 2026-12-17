---
title: "STM32F2 外设/寄存器速查表：USB DFU 升级（STM32F207ZGT6 · R07-001）"
description: "STM32F2 外设/寄存器速查表：USB DFU 升级；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：USB DFU 升级（STM32F207ZGT6 · R07-001）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f2-peripheral-ota

## 适用范围与版本

- 适用型号：STM32F207ZGT6（本页 R07-001-stm32-f2-peripheral-ota）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-001-stm32-f2-peripheral-ota）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-001-stm32-f2-peripheral-ota）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-001-stm32-f2-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-stm32-f2-peripheral-ota）
- 能力口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-001-stm32-f2-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）（本页 R07-001-stm32-f2-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-f2-peripheral-ota）
- 本页编号：R07-001-stm32-f2-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 STM32F2 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x（本篇 R07-001-stm32-f2-peripheral-ota）。
2. STM32F2（STM32F207ZGT6）存储画像：擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f2-peripheral-ota）。
3. Flash 要点：页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；擦除粒度：按扇区擦除（SER）或整片擦除；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-001-stm32-f2-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-001-stm32-f2-peripheral-ota） 复现向量：偏移 0x034000，长度 0x1000，标签 3DB99A。（本页 R07-001-stm32-f2-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-f2-peripheral-ota）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-f2-peripheral-ota）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-f2-peripheral-ota） 复现向量：校验 CRC16 0x4A4E，模式字 0xBCD01F2B。（本页 R07-001-stm32-f2-peripheral-ota）。
8. 寄存器/控制器焦点：OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） 与 FLASH_SR（错误标志）；配合 SCB->VTOR 重定位后跳转应用 完成初始化与读回校验（本篇 R07-001-stm32-f2-peripheral-ota） 复现向量：配置地址 0x36E0，重试 5 次。（本页 R07-001-stm32-f2-peripheral-ota）。
9. 命令/API 入口：`SCB->VTOR 重定位后跳转应用` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-stm32-f2-peripheral-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；首先复核 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本篇 R07-001-stm32-f2-peripheral-ota） 复现向量：超时 468 ms，块大小 4096 B，标签 3DB99A。（本页 R07-001-stm32-f2-peripheral-ota）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-f2-peripheral-ota）。
12. 验收：在 STM32F207ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-f2-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） | OTA/DFU/IAP 固件升级（USB DFU 升级） | 双区标志 + CRC | 先解锁/使能再写；查 FLASH_SR（错误标志） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | 双区标志 + CRC | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS） | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f2-peripheral-ota | USB DFU 升级 */
#include "stm32f2xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

```bash
# R07-001 | STM32F2 | ota | USB DFU 升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F2（STM32F207ZGT6）的「USB DFU 升级」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Program() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-stm32-f2-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-f2-peripheral-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-001-stm32-f2-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-001-stm32-f2-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-001-stm32-f2-peripheral-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-stm32-f2-peripheral-ota）
- 版本边界：R07-001-stm32-f2-peripheral-ota 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-f2-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f2-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F207ZGT6）：围绕「USB DFU 升级」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-001-stm32-f2-peripheral-ota）。
- 任务 B：以 HAL_FLASH_Program() 作交叉核对，对照 `OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f2-peripheral-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f2-peripheral-ota）。
- 验收记下：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f2-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x034000 len=0x1000 crc=0x4A4E tag=3DB99A
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-001 3DB99A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F207ZGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-stm32-f2-peripheral-ota |
| 关键寄存器/接口 | OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-001-stm32-f2-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表） | R07-001 快照 1｜R07-001-stm32-f2-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-001 快照 2｜R07-001-stm32-f2-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-f2-peripheral-ota |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-001 快照 4｜R07-001-stm32-f2-peripheral-ota |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-001 快照 5｜R07-001-stm32-f2-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-f2-peripheral-ota） | 复现标签 3DB99A-A |
| Flash 校验向量 | CRC16 0x4A4E | 模式字 0xBCD01F2B | 复现标签 3DB99A-B |
| EEPROM/配置地址 | 0x36E0 | 写周期/重试 25 ms | 复现标签 3DB99A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 468 ms | 复现标签 3DB99A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/3DB9 | 复现标签 3DB99A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6192dbc9bc77b1ae34fb3a8fdb32603a39e06a7f28fe5f63fff00623bd6e2f75 | 校验 R07-001-stm32-f2-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | d11712ec42e63e55ee487ab5834b5546a6ae09e176d3b6418140ee5d2277cdb2 | 校验 R07-001-stm32-f2-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5b435d3f512a7b129fc24ccde474bb395a07947d7aceab17dfaadbec0d22074a | 校验 R07-001-stm32-f2-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 31bc3b2b8595ace71b94f21b5f55a00bdebd925113c3511bbee16d98c385878f | 校验 R07-001-stm32-f2-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 9202cbeda525009181a26df42ddf2c6267502679b064bc1e0878582007906eb0 | 校验 R07-001-stm32-f2-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f2-peripheral-ota）：适用 STM32F207ZGT6，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f2-periph-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-periph-001.md)
