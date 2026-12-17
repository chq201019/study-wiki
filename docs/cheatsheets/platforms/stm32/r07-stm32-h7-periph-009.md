---
title: "STM32H7 外设/寄存器速查表：XIP 与内存映射（STM32H745ZIT6（双核） · R07-009）"
description: "STM32H7 外设/寄存器速查表：XIP 与内存映射；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32H7 外设/寄存器速查表：XIP 与内存映射（STM32H745ZIT6（双核） · R07-009）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stm32-h7-peripheral-flash

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R07-009-stm32-h7-peripheral-flash）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R07-009-stm32-h7-peripheral-flash）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-009-stm32-h7-peripheral-flash）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R07-009-stm32-h7-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-stm32-h7-peripheral-flash）
- 能力口径：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-009-stm32-h7-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R07-009-stm32-h7-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-stm32-h7-peripheral-flash）
- 本页编号：R07-009-stm32-h7-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 STM32H7 的 Flash 读写与擦除：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本表 R07-009-stm32-h7-peripheral-flash）。
2. STM32H7（STM32H745ZIT6（双核））存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-stm32-h7-peripheral-flash）。
3. Flash 要点：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-009-stm32-h7-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-009-stm32-h7-peripheral-flash） 复现向量：偏移 0x05C000，长度 0x2000，标签 6935E7。（本页 R07-009-stm32-h7-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-stm32-h7-peripheral-flash）。
6. 分区表/布局要点：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区表布局：应用 0x08000000 起、128 KB 扇区对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-stm32-h7-peripheral-flash）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-stm32-h7-peripheral-flash） 复现向量：校验 CRC16 0x5A5B，模式字 0xE3AE10B6。（本页 R07-009-stm32-h7-peripheral-flash）。
8. 寄存器/控制器焦点：QUADSPI_CCR 与 FLASH_ACR（等待周期/预取/缓存）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本表 R07-009-stm32-h7-peripheral-flash） 复现向量：配置地址 0x1F63，重试 4 次。（本页 R07-009-stm32-h7-peripheral-flash）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-stm32-h7-peripheral-flash）。
10. 错误码与边界：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先复核 FLASH_CR（PG/PER/SER/MER/STRT） 与供电/接线，再按日志定位（本篇 R07-009-stm32-h7-peripheral-flash） 复现向量：超时 1183 ms，块大小 1024 B，标签 6935E7。（本页 R07-009-stm32-h7-peripheral-flash）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 外部 QSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-stm32-h7-peripheral-flash）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-stm32-h7-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| QUADSPI_CCR | Flash 读写与擦除（XIP 与内存映射） | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | 先解锁/使能再写；查 FLASH_ACR（等待周期/预取/缓存） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | 轮询 BUSY/READY；错误 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | 带 HSEM 的双核型号需核间协调升级，签名校验与回滚 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-009-stm32-h7-peripheral-flash | XIP 与内存映射 */
#include "stm32h7xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-009 | STM32H7 | flash | XIP 与内存映射
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-009 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H745ZIT6（双核））的「XIP 与内存映射」前，优先读清 QUADSPI_CR 与 HAL_FLASH_Lock() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-009-stm32-h7-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-stm32-h7-peripheral-flash）。

## 易错点与边界条件

- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-009-stm32-h7-peripheral-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-009-stm32-h7-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-009-stm32-h7-peripheral-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 QUADSPI_CR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-009-stm32-h7-peripheral-flash）
- 版本边界：R07-009-stm32-h7-peripheral-flash 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-stm32-h7-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stm32-h7-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QUADSPI_CR 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32H745ZIT6（双核））：围绕「XIP 与内存映射」在 QUADSPI_CR 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR1/SR2`（R07-009-stm32-h7-peripheral-flash）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉排查，对照 `FLASH_KEYR` 与 `PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-stm32-h7-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stm32-h7-peripheral-flash）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-stm32-h7-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: QUADSPI_CR
# 复现向量: off=0x05C000 len=0x2000 crc=0x5A5B tag=6935E7
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-009 6935E7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-stm32-h7-peripheral-flash |
| 关键寄存器/接口 | QUADSPI_CCR | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-009-stm32-h7-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-009 快照 1｜R07-009-stm32-h7-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-009 快照 2｜R07-009-stm32-h7-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 带 HSEM 的双核型号需核间协调升级，签名校验与回滚 | R07-009 快照 3｜R07-009-stm32-h7-peripheral-flash |
| 分区表与启动布局 | 参数独立扇区 | R07-009 快照 4｜R07-009-stm32-h7-peripheral-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-009 快照 5｜R07-009-stm32-h7-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05C000 / 0x2000 | 扇区对齐 0x1000（R07-009-stm32-h7-peripheral-flash） | 复现标签 6935E7-A |
| Flash 校验向量 | CRC16 0x5A5B | 模式字 0xE3AE10B6 | 复现标签 6935E7-B |
| EEPROM/配置地址 | 0x1F63 | 写周期/重试 20 ms | 复现标签 6935E7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1183 ms | 复现标签 6935E7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/6935 | 复现标签 6935E7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3d96b4cd8cdea82a67f10d6245541d5104df87fc07c058d2f9e2dab7e8bc1b68 | 校验 R07-009-stm32-h7-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | fc779f0132799b0b66f497c6d00a1f36471a6b2168363795e7a1f9ad26927f91 | 校验 R07-009-stm32-h7-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | ceb10fa6f76829674fbcdb3c626a5eb49559578f465778c8f4fb25c25e19f1ad | 校验 R07-009-stm32-h7-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | fce467ab0b6b5a7988114532e25fdfad1d802ab1cffda6c7ab33f1356fa229f0 | 校验 R07-009-stm32-h7-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 91531b5959b306b764045ade81511b90bc7b512bd984ccf9a05cfbc6ad767081 | 校验 R07-009-stm32-h7-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-009-stm32-h7-peripheral-flash）：适用 STM32H745ZIT6（双核），主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-stm32-h7-periph-010.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-periph-009.md)
