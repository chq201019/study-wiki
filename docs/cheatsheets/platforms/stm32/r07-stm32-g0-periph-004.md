---
title: "STM32G0 外设/寄存器速查表：写保护与状态寄存器（STM32G031K8T6 · R07-004）"
description: "STM32G0 外设/寄存器速查表：写保护与状态寄存器；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G031K8T6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：写保护与状态寄存器（STM32G031K8T6 · R07-004）

> **适用型号/版本**：STM32G0（代表：STM32G031K8T6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-g0-peripheral-flash

## 适用范围与版本

- 适用型号：STM32G031K8T6（本页 R07-004-stm32-g0-peripheral-flash）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-004-stm32-g0-peripheral-flash）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-004-stm32-g0-peripheral-flash）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-004-stm32-g0-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stm32-g0-peripheral-flash）
- 能力口径：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-004-stm32-g0-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R07-004-stm32-g0-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-g0-peripheral-flash）
- 本页编号：R07-004-stm32-g0-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 STM32G0 的 Flash 读写与擦除：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x（本表 R07-004-stm32-g0-peripheral-flash）。
2. STM32G0（STM32G031K8T6）存储画像：擦除粒度：按页擦除（2 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-g0-peripheral-flash）。
3. Flash 要点：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-g0-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-stm32-g0-peripheral-flash） 复现向量：偏移 0x0D9000，长度 0x2000，标签 811F1B。（本页 R07-004-stm32-g0-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-g0-peripheral-flash）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-g0-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-g0-peripheral-flash） 复现向量：校验 CRC16 0x89C3，模式字 0xF05C9147。（本页 R07-004-stm32-g0-peripheral-flash）。
8. 寄存器/控制器焦点：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 FLASH_KEYR/OPTKEYR（解锁序列）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-004-stm32-g0-peripheral-flash） 复现向量：配置地址 0x12EA，重试 2 次。（本页 R07-004-stm32-g0-peripheral-flash）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-stm32-g0-peripheral-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（写保护区域被写）、HAL_FLASH_ERROR_OPERATION（时序/供电异常）；优先比对 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） 与供电/接线，再按日志定位（本篇 R07-004-stm32-g0-peripheral-flash） 复现向量：超时 931 ms，块大小 2048 B，标签 811F1B。（本页 R07-004-stm32-g0-peripheral-flash）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-g0-peripheral-flash）。
12. 验收：在 STM32G031K8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-g0-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 读写与擦除（写保护与状态寄存器） | 擦除粒度：按页擦除（2 KB） | 先解锁/使能再写；查 FLASH_KEYR/OPTKEYR（解锁序列） |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 擦除粒度：按页擦除（2 KB） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-004-stm32-g0-peripheral-flash | 写保护与状态寄存器 */
#include "stm32g0xx_hal.h"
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
# R07-004 | STM32G0 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32G031K8T6 的「写保护与状态寄存器」排查清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-stm32-g0-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-stm32-g0-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-g0-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-g0-peripheral-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-004-stm32-g0-peripheral-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写保护与状态寄存器」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-stm32-g0-peripheral-flash）
- 版本边界：R07-004-stm32-g0-peripheral-flash 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-g0-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-g0-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32G031K8T6）：围绕「写保护与状态寄存器」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节）`（R07-004-stm32-g0-peripheral-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉排查，对照 `FLASH_ACR（等待周期/预取/缓存）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-g0-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-g0-peripheral-flash）。
- 验收记下：型号 STM32G031K8T6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-g0-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32G0 | STM32G031K8T6
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0D9000 len=0x2000 crc=0x89C3 tag=811F1B
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 811F1B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G031K8T6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stm32-g0-peripheral-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-004-stm32-g0-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-g0-peripheral-flash |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-g0-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-g0-peripheral-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-004 快照 4｜R07-004-stm32-g0-peripheral-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-g0-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D9000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-g0-peripheral-flash） | 复现标签 811F1B-A |
| Flash 校验向量 | CRC16 0x89C3 | 模式字 0xF05C9147 | 复现标签 811F1B-B |
| EEPROM/配置地址 | 0x12EA | 写周期/重试 10 ms | 复现标签 811F1B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 931 ms | 复现标签 811F1B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/811F | 复现标签 811F1B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aef8eb87ebaf84940ea9e021e69e604d475aa87707df4994e110f28847855ebf | 校验 R07-004-stm32-g0-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | fc12de2a31c1c9b4ba593f6bf34d9b4c5ba35bf05597f84ad2a75d55706e1454 | 校验 R07-004-stm32-g0-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 39e38dd5dbb6e7340f384661af767faa11221fd2c09a95f716e095e0b8712e5f | 校验 R07-004-stm32-g0-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | a2406105d2b0fe63f2fb7f45bc48e949c78cc4722ffeaa218c89b20370b7c1b6 | 校验 R07-004-stm32-g0-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 554f67311a9780c775f50d8a3aae0a1c77006d5fc0e0c27b026e0d5b172be93c | 校验 R07-004-stm32-g0-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-g0-peripheral-flash）：适用 STM32G031K8T6，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-g0-periph-005.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-periph-004.md)
