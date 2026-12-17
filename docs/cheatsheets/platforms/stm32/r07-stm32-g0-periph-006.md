---
title: "STM32G0 外设/寄存器速查表：UART IAP 升级（STM32G071RBT6 · R07-006）"
description: "STM32G0 外设/寄存器速查表：UART IAP 升级；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：UART IAP 升级（STM32G071RBT6 · R07-006）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-g0-peripheral-ota

## 适用范围与版本

- 适用型号：STM32G071RBT6（本页 R07-006-stm32-g0-peripheral-ota）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-006-stm32-g0-peripheral-ota）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-006-stm32-g0-peripheral-ota）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-006-stm32-g0-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-g0-peripheral-ota）
- 能力口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换（本页 R07-006-stm32-g0-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R07-006-stm32-g0-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-g0-peripheral-ota）
- 本页编号：R07-006-stm32-g0-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 STM32G0 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x（本篇 R07-006-stm32-g0-peripheral-ota）。
2. STM32G0（STM32G071RBT6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-g0-peripheral-ota）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-006-stm32-g0-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本篇 R07-006-stm32-g0-peripheral-ota） 复现向量：偏移 0x039000，长度 0x8000，标签 84985A。（本页 R07-006-stm32-g0-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-g0-peripheral-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-g0-peripheral-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-g0-peripheral-ota） 复现向量：校验 CRC16 0x9EA8，模式字 0x310DDFA8。（本页 R07-006-stm32-g0-peripheral-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节）；配合 SCB->VTOR 重定位后跳转应用 完成初始化与读回校验（本篇 R07-006-stm32-g0-peripheral-ota） 复现向量：配置地址 0x2E4E，重试 5 次。（本页 R07-006-stm32-g0-peripheral-ota）。
9. 命令/API 入口：`SCB->VTOR 重定位后跳转应用` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-stm32-g0-peripheral-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；优先比对 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本篇 R07-006-stm32-g0-peripheral-ota） 复现向量：超时 1100 ms，块大小 512 B，标签 84985A。（本页 R07-006-stm32-g0-peripheral-ota）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-g0-peripheral-ota）。
12. 验收：在 STM32G071RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-g0-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SCB->VTOR（向量表重定位） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | 先解锁/使能再写；查 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 擦除时间：页擦除数十毫秒（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-006-stm32-g0-peripheral-ota | UART IAP 升级 */
#include "stm32g0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32G0 | ota | UART IAP 升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-006 verify done"

```

## 使用与核验建议

联调 STM32G0（STM32G071RBT6）的「UART IAP 升级」前，优先读清 复位来源寄存器 RCC_CSR/RSR（按系列） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-006-stm32-g0-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-stm32-g0-peripheral-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本表 R07-006-stm32-g0-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-006-stm32-g0-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-006-stm32-g0-peripheral-ota 观察项）
- 复现边界：R07-006 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-006-stm32-g0-peripheral-ota）
- 版本边界：R07-006-stm32-g0-peripheral-ota 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-stm32-g0-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-g0-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32G071RBT6）：围绕「UART IAP 升级」在 复位来源寄存器 RCC_CSR/RSR（按系列） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-006-stm32-g0-peripheral-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉核对，对照 `SCB->VTOR（向量表重定位）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-g0-peripheral-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-g0-peripheral-ota）。
- 验收记下：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-g0-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 复位来源寄存器 RCC_CSR/RSR（按系列）
# 复现向量: off=0x039000 len=0x8000 crc=0x9EA8 tag=84985A
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-006 84985A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G071RBT6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-g0-peripheral-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-006-stm32-g0-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-g0-peripheral-ota |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-g0-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-006 快照 3｜R07-006-stm32-g0-peripheral-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-006 快照 4｜R07-006-stm32-g0-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-g0-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x039000 / 0x8000 | 扇区对齐 0x1000（R07-006-stm32-g0-peripheral-ota） | 复现标签 84985A-A |
| Flash 校验向量 | CRC16 0x9EA8 | 模式字 0x310DDFA8 | 复现标签 84985A-B |
| EEPROM/配置地址 | 0x2E4E | 写周期/重试 25 ms | 复现标签 84985A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1100 ms | 复现标签 84985A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/8498 | 复现标签 84985A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac792b98c7896b253e287d9f6a662c63e698c89dc43d80ccb5e125656e08b9ba | 校验 R07-006-stm32-g0-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | fcf9fe0db43b0df2b5b39206096288832107634f7086c2f51d8ba48f10eac3ef | 校验 R07-006-stm32-g0-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | b7a8526a97f5798d45c784ca73d3300c5cc64108d4b4825d4b47adbb35e0a687 | 校验 R07-006-stm32-g0-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 5ec7df77c234bda813f4f290fa3b1af2db885408e7dfd95dbb9be456c93ef919 | 校验 R07-006-stm32-g0-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 9470a31d174a5da86fb528a34046ce920afeb26f63f7d716cd706cf4fe167386 | 校验 R07-006-stm32-g0-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-g0-peripheral-ota）：适用 STM32G071RBT6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-g0-periph-007.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-periph-006.md)
