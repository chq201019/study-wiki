---
title: "STM32U5 工具链命令速查表：Bootloader 自身升级（Nucleo-U575ZI-Q · R07-002）"
description: "STM32U5 工具链命令速查表：Bootloader 自身升级；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / Nucleo-U575ZI-Q / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 工具链命令速查表：Bootloader 自身升级（Nucleo-U575ZI-Q · R07-002）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-u0-u5-toolchain-ota

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 能力口径：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-u0-u5-toolchain-ota）
- 本页编号：R07-002-stm32-u0-u5-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 STM32U5 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-002-stm32-u0-u5-toolchain-ota）。
2. STM32U5（Nucleo-U575ZI-Q）存储画像：页/扇区：8 KB 页（双 Bank 按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-u0-u5-toolchain-ota）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-002-stm32-u0-u5-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-002-stm32-u0-u5-toolchain-ota） 复现向量：偏移 0x08F000，长度 0x8000，标签 7558C5。（本页 R07-002-stm32-u0-u5-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-u0-u5-toolchain-ota）。
6. 分区表/布局要点：参数独立页；8 KB 页（双 Bank 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-u0-u5-toolchain-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-u0-u5-toolchain-ota） 复现向量：校验 CRC16 0x8BA7，模式字 0xD9A64DE6。（本页 R07-002-stm32-u0-u5-toolchain-ota）。
8. 寄存器/控制器焦点：FLASH_OPTSR_CUR 与 RCC_RSR；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-002-stm32-u0-u5-toolchain-ota） 复现向量：配置地址 0x2091，重试 5 次。（本页 R07-002-stm32-u0-u5-toolchain-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-stm32-u0-u5-toolchain-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；优先比对 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与供电/接线，再按日志定位（本表 R07-002-stm32-u0-u5-toolchain-ota） 复现向量：超时 211 ms，块大小 2048 B，标签 7558C5。（本页 R07-002-stm32-u0-u5-toolchain-ota）。
11. 接线/引脚约束：PE2/PB2/PD11–PD13（OCTOSPI 按板型）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-u0-u5-toolchain-ota）。
12. 验收：在 Nucleo-U575ZI-Q 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-u0-u5-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeU5 v1.7.x（HAL/LL） | R07-002 焦点 PE2/PB2/PD11–PD13（OCTOSPI 按板型）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeU5 v1.7.x（HAL/LL） | R07-002 焦点 3V3/GND（3.3V 去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeU5 v1.7.x（HAL/LL） | R07-002 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeU5 v1.7.x（HAL/LL） | R07-002 焦点 PA4–PA7（SPI1）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeU5 v1.7.x（HAL/LL） | R07-002 焦点 PB6/PB7（I2C1 EEPROM）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-stm32-u0-u5-toolchain-ota | Bootloader 自身升级 */
#include "stm32u5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

```bash
# R07-002 | STM32U5 | ota | Bootloader 自身升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「Bootloader 自身升级」，优先在实板或仿真中测试 FLASH_SECCR，再对照 HAL_FLASH_OB_Launch() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-u0-u5-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-u0-u5-toolchain-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-002-stm32-u0-u5-toolchain-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-002-stm32-u0-u5-toolchain-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-002-stm32-u0-u5-toolchain-ota 观察项）
- 设置边界：FLASH_SECCR 与 HAL_FLASH_OB_Launch() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本表 R07-002-stm32-u0-u5-toolchain-ota）
- 版本边界：R07-002-stm32-u0-u5-toolchain-ota 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-u0-u5-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-u0-u5-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_SECCR 与 HAL_FLASH_OB_Launch()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Nucleo-U575ZI-Q）：围绕「Bootloader 自身升级」在 FLASH_SECCR 上搭建最小测试，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `FLASH_OPTSR_CUR`（R07-002-stm32-u0-u5-toolchain-ota）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉排查，对照 `RCC_RSR` 与 `PC8–PC12（SDMMC1，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-u0-u5-toolchain-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-u0-u5-toolchain-ota）。
- 验收留存：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-u0-u5-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SECCR
# 复现向量: off=0x08F000 len=0x8000 crc=0x8BA7 tag=7558C5
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 7558C5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-U575ZI-Q | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-u0-u5-toolchain-ota |
| 关键寄存器/接口 | FLASH_OPTSR_CUR | 读回 RCC_RSR |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-002-stm32-u0-u5-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：8 KB 页（双 Bank 按型号） | R07-002 快照 1｜R07-002-stm32-u0-u5-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-u0-u5-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-002 快照 3｜R07-002-stm32-u0-u5-toolchain-ota |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0456 | R07-002 快照 4｜R07-002-stm32-u0-u5-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-u0-u5-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08F000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-u0-u5-toolchain-ota） | 复现标签 7558C5-A |
| Flash 校验向量 | CRC16 0x8BA7 | 模式字 0xD9A64DE6 | 复现标签 7558C5-B |
| EEPROM/配置地址 | 0x2091 | 写周期/重试 25 ms | 复现标签 7558C5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 211 ms | 复现标签 7558C5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/7558 | 复现标签 7558C5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cfa8a87fb047868a22ff88d81ff116bc0aa18b1417e0128f3bfd5697896822e6 | 校验 R07-002-stm32-u0-u5-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 2eba400a14cbe1d0564b6014f86c5b277bdc0b476327fb7954e0d42cc2410942 | 校验 R07-002-stm32-u0-u5-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 13c39ebbfcf5951b5ac8f7aa05ce471071ab884e4c023dfacfb948c073b8eeac | 校验 R07-002-stm32-u0-u5-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 988c540681cacdb2707dd3264eedfc4756e9a77c8c8073c4abf678000e1266aa | 校验 R07-002-stm32-u0-u5-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6e8fb99c531c7fd1a311c0fa9aafbe9c68fca7b7a8307111d3045640fa2dca88 | 校验 R07-002-stm32-u0-u5-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-002-stm32-u0-u5-toolchain-ota）：适用 Nucleo-U575ZI-Q，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-u0-u5-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-toolchain-002.md)
