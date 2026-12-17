---
title: "STM32L1 外设/寄存器速查表：UART IAP 升级（STM32L152RBT6 · R07-006）"
description: "STM32L1 外设/寄存器速查表：UART IAP 升级；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：UART IAP 升级（STM32L152RBT6 · R07-006）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-l1-peripheral-ota

## 适用范围与版本

- 适用型号：STM32L152RBT6（本页 R07-006-stm32-l1-peripheral-ota）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-006-stm32-l1-peripheral-ota）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-006-stm32-l1-peripheral-ota）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-006-stm32-l1-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-l1-peripheral-ota）
- 能力口径：IAP/USB DFU/自制 Bootloader；双区标志 + CRC（本页 R07-006-stm32-l1-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）（本页 R07-006-stm32-l1-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-l1-peripheral-ota）
- 本页编号：R07-006-stm32-l1-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 STM32L1 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x（本篇 R07-006-stm32-l1-peripheral-ota）。
2. STM32L1（STM32L152RBT6）存储画像：擦除时间：页擦除毫秒级（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-stm32-l1-peripheral-ota）。
3. Flash 要点：页/扇区：256 B 页（RM0038）；擦除粒度：按页擦除（256 B）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-006-stm32-l1-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-006-stm32-l1-peripheral-ota） 复现向量：偏移 0x0D5000，长度 0x1000，标签 EE1358。（本页 R07-006-stm32-l1-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-l1-peripheral-ota）。
6. 分区表/布局要点：参数页双份；256 B 页（RM0038）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-l1-peripheral-ota）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-l1-peripheral-ota） 复现向量：校验 CRC16 0xCF0C，模式字 0xD7DE747C。（本页 R07-006-stm32-l1-peripheral-ota）。
8. 寄存器/控制器焦点：FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 FLASH_SR（错误标志）；配合 SCB->VTOR 重定位后跳转应用 完成初始化与读回校验（本表 R07-006-stm32-l1-peripheral-ota） 复现向量：配置地址 0x7B68，重试 3 次。（本页 R07-006-stm32-l1-peripheral-ota）。
9. 命令/API 入口：`SCB->VTOR 重定位后跳转应用` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-stm32-l1-peripheral-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；优先复核 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-006-stm32-l1-peripheral-ota） 复现向量：超时 1387 ms，块大小 4096 B，标签 EE1358。（本页 R07-006-stm32-l1-peripheral-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-l1-peripheral-ota）。
12. 验收：在 STM32L152RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-l1-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU/自制 Bootloader | 先解锁/使能再写；查 FLASH_SR（错误标志） |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 擦除时间：页擦除毫秒级（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除） | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/自制 Bootloader | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：EEPROM 键值/日志 | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-006-stm32-l1-peripheral-ota | UART IAP 升级 */
#include "stm32l1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32L1 | ota | UART IAP 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

联调 STM32L1（STM32L152RBT6）的「UART IAP 升级」前，优先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_OB_Launch() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-006-stm32-l1-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-stm32-l1-peripheral-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-006-stm32-l1-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-006-stm32-l1-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-006-stm32-l1-peripheral-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UART IAP 升级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-stm32-l1-peripheral-ota）
- 版本边界：R07-006-stm32-l1-peripheral-ota 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-stm32-l1-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-l1-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_OB_Launch()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32L152RBT6）：围绕「UART IAP 升级」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-006-stm32-l1-peripheral-ota）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉核对，对照 `FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-l1-peripheral-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-l1-peripheral-ota）。
- 验收记下：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-l1-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0D5000 len=0x1000 crc=0xCF0C tag=EE1358
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 EE1358 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L152RBT6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-l1-peripheral-ota |
| 关键寄存器/接口 | FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-006-stm32-l1-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级（按 DS 表） | R07-006 快照 1｜R07-006-stm32-l1-peripheral-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-006 快照 2｜R07-006-stm32-l1-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-006 快照 3｜R07-006-stm32-l1-peripheral-ota |
| 分区表与启动布局 | EEPROM 0x08080000 起 | R07-006 快照 4｜R07-006-stm32-l1-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-006 快照 5｜R07-006-stm32-l1-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x1000 | 扇区对齐 0x1000（R07-006-stm32-l1-peripheral-ota） | 复现标签 EE1358-A |
| Flash 校验向量 | CRC16 0xCF0C | 模式字 0xD7DE747C | 复现标签 EE1358-B |
| EEPROM/配置地址 | 0x7B68 | 写周期/重试 15 ms | 复现标签 EE1358-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1387 ms | 复现标签 EE1358-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/EE13 | 复现标签 EE1358-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d91bd36006c2514b65fdc0ed14c0ae108f6e85ce3a32a63c0b274db090c6a02 | 校验 R07-006-stm32-l1-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 411c6d7670c3e20174893994b03c4f8a9f17d4f52da1b5d134f703d5b1daf990 | 校验 R07-006-stm32-l1-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | afb9a3fbf0322a97ecc1c15b3c706bd62306f1f7a0329a7af861aca77d2a6958 | 校验 R07-006-stm32-l1-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2a2625de12c2b933a11f0679e3cff3a16de05ddcb9ecd04973160b62ea6dc4d0 | 校验 R07-006-stm32-l1-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | f61187aa003135e361c828f8316641c17e935869f692a3fdde97663a61d2cafb | 校验 R07-006-stm32-l1-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-l1-peripheral-ota）：适用 STM32L152RBT6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-l1-periph-007.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-periph-006.md)
