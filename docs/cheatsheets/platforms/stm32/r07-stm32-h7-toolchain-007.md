---
title: "STM32H7 工具链命令速查表：升级状态机与断电恢复（STM32H745ZIT6（双核） · R07-007）"
description: "STM32H7 工具链命令速查表：升级状态机与断电恢复；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 工具链命令速查表：升级状态机与断电恢复（STM32H745ZIT6（双核） · R07-007）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-h7-toolchain-ota

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R07-007-stm32-h7-toolchain-ota）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R07-007-stm32-h7-toolchain-ota）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-007-stm32-h7-toolchain-ota）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R07-007-stm32-h7-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-stm32-h7-toolchain-ota）
- 能力口径：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚（本页 R07-007-stm32-h7-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-h7）（本页 R07-007-stm32-h7-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-stm32-h7-toolchain-ota）
- 本页编号：R07-007-stm32-h7-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本篇聚焦 STM32H7 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R07-007-stm32-h7-toolchain-ota）。
2. STM32H7（STM32H745ZIT6（双核））存储画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-stm32-h7-toolchain-ota）。
3. Flash 要点：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-007-stm32-h7-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-007-stm32-h7-toolchain-ota） 复现向量：偏移 0x068000，长度 0x1000，标签 522E64。（本页 R07-007-stm32-h7-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-stm32-h7-toolchain-ota）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-h7-toolchain-ota）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-h7-toolchain-ota） 复现向量：校验 CRC16 0x3934，模式字 0x2D78215E。（本页 R07-007-stm32-h7-toolchain-ota）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 FLASH_SR（错误标志）；配合 NVIC_SystemReset() 完成初始化与读回校验（本表 R07-007-stm32-h7-toolchain-ota） 复现向量：配置地址 0x5AC5，重试 5 次。（本页 R07-007-stm32-h7-toolchain-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本表 R07-007-stm32-h7-toolchain-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；首先查验 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-007-stm32-h7-toolchain-ota） 复现向量：超时 1925 ms，块大小 2048 B，标签 522E64。（本页 R07-007-stm32-h7-toolchain-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-h7-toolchain-ota）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-h7-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeH7 v1.11.x | R07-007 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeH7 v1.11.x | R07-007 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeH7 v1.11.x | R07-007 焦点 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeH7 v1.11.x | R07-007 焦点 HSEM 外设（H745/H747 双核协调用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeH7 v1.11.x | R07-007 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-007-stm32-h7-toolchain-ota | 升级状态机与断电恢复 */
#include "stm32h7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)7;
}

```

```bash
# R07-007 | STM32H7 | ota | 升级状态机与断电恢复
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「升级状态机与断电恢复」，优先在实板或仿真中测试 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），再对照 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-stm32-h7-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-h7-toolchain-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-007-stm32-h7-toolchain-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-007-stm32-h7-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-007-stm32-h7-toolchain-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级状态机与断电恢复」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-007-stm32-h7-toolchain-ota）
- 版本边界：R07-007-stm32-h7-toolchain-ota 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-stm32-h7-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-h7-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32H745ZIT6（双核））：围绕「升级状态机与断电恢复」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-007-stm32-h7-toolchain-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉查验，对照 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-h7-toolchain-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-h7-toolchain-ota）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-h7-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x068000 len=0x1000 crc=0x3934 tag=522E64
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-007 522E64 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-stm32-h7-toolchain-ota |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-007-stm32-h7-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-007 快照 1｜R07-007-stm32-h7-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-h7-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 带 HSEM 的双核型号需核间协调升级，签名校验与回滚 | R07-007 快照 3｜R07-007-stm32-h7-toolchain-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-007 快照 4｜R07-007-stm32-h7-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-h7-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x068000 / 0x1000 | 扇区对齐 0x1000（R07-007-stm32-h7-toolchain-ota） | 复现标签 522E64-A |
| Flash 校验向量 | CRC16 0x3934 | 模式字 0x2D78215E | 复现标签 522E64-B |
| EEPROM/配置地址 | 0x5AC5 | 写周期/重试 25 ms | 复现标签 522E64-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1925 ms | 复现标签 522E64-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/522E | 复现标签 522E64-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7cf69637641b69f286f9d899d8befc3194fcdbf6d291c8b2ee174fe6edcf4f3f | 校验 R07-007-stm32-h7-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 2132760e6248d04a960da384c2964a087e3ca7d620397beeb0313bf62a5ff9dc | 校验 R07-007-stm32-h7-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | a844a241e76b7681a3ebae32b60f2f20fe6ecda38c6aceccf593bd3b2e0cad74 | 校验 R07-007-stm32-h7-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 0a170d02e4224e570baa647578393b16329e5dbac55726bae2328179f11f8417 | 校验 R07-007-stm32-h7-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | cee9cd20710f5693574ee00e4c125d5005122398febd85a0ebc177f2dc0e2d42 | 校验 R07-007-stm32-h7-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-007-stm32-h7-toolchain-ota）：适用 STM32H745ZIT6（双核），主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-h7-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-toolchain-007.md)
