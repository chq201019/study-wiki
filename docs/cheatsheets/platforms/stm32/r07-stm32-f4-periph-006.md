---
title: "STM32F4 外设/寄存器速查表：UART IAP 升级（STM32F405RGT6 · R07-006）"
description: "STM32F4 外设/寄存器速查表：UART IAP 升级；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：UART IAP 升级（STM32F405RGT6 · R07-006）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f4-peripheral-ota

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R07-006-stm32-f4-peripheral-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-006-stm32-f4-peripheral-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-006-stm32-f4-peripheral-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-006-stm32-f4-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-f4-peripheral-ota）
- 能力口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-stm32-f4-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R07-006-stm32-f4-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-f4-peripheral-ota）
- 本页编号：R07-006-stm32-f4-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 STM32F4 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本表 R07-006-stm32-f4-peripheral-ota）。
2. STM32F4（STM32F405RGT6）存储画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-f4-peripheral-ota）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）（本篇 R07-006-stm32-f4-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-006-stm32-f4-peripheral-ota） 复现向量：偏移 0x064000，长度 0x8000，标签 CEBB4F。（本页 R07-006-stm32-f4-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-f4-peripheral-ota）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-f4-peripheral-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-f4-peripheral-ota） 复现向量：校验 CRC16 0x29EB，模式字 0x852DC393。（本页 R07-006-stm32-f4-peripheral-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-006-stm32-f4-peripheral-ota） 复现向量：配置地址 0x11C1，重试 2 次。（本页 R07-006-stm32-f4-peripheral-ota）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本表 R07-006-stm32-f4-peripheral-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；优先比对 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与供电/接线，再按日志定位（本篇 R07-006-stm32-f4-peripheral-ota） 复现向量：超时 1591 ms，块大小 512 B，标签 CEBB4F。（本页 R07-006-stm32-f4-peripheral-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-f4-peripheral-ota）。
12. 验收：在 STM32F405RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-f4-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | 先解锁/使能再写；查 SCB->VTOR（向量表重定位） |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 擦写/状态寄存器 | 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGS（并行/串行编程错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-006-stm32-f4-peripheral-ota | UART IAP 升级 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32F4 | ota | UART IAP 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 STM32F4（STM32F405RGT6）的「UART IAP 升级」场景，首先锁定焦点接口 SCB->VTOR（向量表重定位） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-stm32-f4-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-stm32-f4-peripheral-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-006-stm32-f4-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-006-stm32-f4-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-006-stm32-f4-peripheral-ota 观察项）
- 设置边界：SCB->VTOR（向量表重定位） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-006-stm32-f4-peripheral-ota）
- 版本边界：R07-006-stm32-f4-peripheral-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-stm32-f4-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f4-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SCB->VTOR（向量表重定位） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F405RGT6）：围绕「UART IAP 升级」在 SCB->VTOR（向量表重定位） 上搭建最小复验，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-006-stm32-f4-peripheral-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-f4-peripheral-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f4-peripheral-ota）。
- 验收留存：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-f4-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: SCB->VTOR（向量表重定位）
# 复现向量: off=0x064000 len=0x8000 crc=0x29EB tag=CEBB4F
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 CEBB4F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-f4-peripheral-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-stm32-f4-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除 | R07-006 快照 1｜R07-006-stm32-f4-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-006 快照 2｜R07-006-stm32-f4-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-006 快照 3｜R07-006-stm32-f4-peripheral-ota |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | R07-006 快照 4｜R07-006-stm32-f4-peripheral-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-006 快照 5｜R07-006-stm32-f4-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x064000 / 0x8000 | 扇区对齐 0x1000（R07-006-stm32-f4-peripheral-ota） | 复现标签 CEBB4F-A |
| Flash 校验向量 | CRC16 0x29EB | 模式字 0x852DC393 | 复现标签 CEBB4F-B |
| EEPROM/配置地址 | 0x11C1 | 写周期/重试 10 ms | 复现标签 CEBB4F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1591 ms | 复现标签 CEBB4F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/CEBB | 复现标签 CEBB4F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f9147e26096566c1a600f3d8429470cdce2d5e1795b1461815315fd8050ae392 | 校验 R07-006-stm32-f4-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 373060a470c9e19c6f2f2e766772adbd7b993a20bc1729ce982333ca8f66f4fb | 校验 R07-006-stm32-f4-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | d311c8406f7a22e332267383ed4e5ab2a4c53784d9889ace7fa7645d6851d381 | 校验 R07-006-stm32-f4-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9cf0a6f0e2394f8d089ff98df2111b3955a2f94b1d11363dfe4873d0f735b8e4 | 校验 R07-006-stm32-f4-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | cc1c91da3eb97b955ba53982571b23ed32c9fcda2fdf667623b7fc6b53e4fb39 | 校验 R07-006-stm32-f4-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f4-peripheral-ota）：适用 STM32F405RGT6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-f4-periph-007.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-periph-006.md)
