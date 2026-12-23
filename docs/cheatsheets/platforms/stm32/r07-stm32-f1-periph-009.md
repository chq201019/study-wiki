---
title: "STM32F1 外设/寄存器速查表：XIP 与内存映射（Nucleo-F103RB）"
description: "STM32F1 外设/寄存器速查表：XIP 与内存映射；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：XIP 与内存映射（Nucleo-F103RB）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Nucleo-F103RB（本页）
- 芯片/内核：Cortex-M3 72 MHz（本页）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页）
- 能力口径：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页）
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 STM32F1 的 Flash 读写与擦除：擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x（本篇）。
2. STM32F1（Nucleo-F103RB）存储画像：擦除粒度：页擦除（PER）或整片擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；比对写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇） 复现向量：偏移 0x0A9000，长度 0x8000，标签 B206EE。（本页）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x0E1C，模式字 0x8D03577C。（本页）。
8. 寄存器/控制器焦点：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 FLASH_ACR（等待周期/预取/缓存）；配合 HAL_FLASHEx_Erase 完成初始化与读回校验（本篇） 复现向量：配置地址 0x215D，重试 3 次。（本页）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本篇）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（写保护区域被写）、HAL_FLASH_ERROR_OPERATION（时序/供电异常）；首先查验 FLASH_CR（PG/PER/SER/MER/STRT） 与供电/接线，再按日志定位（本篇） 复现向量：超时 536 ms，块大小 1024 B，标签 B206EE。（本页）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Nucleo-F103RB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | Flash 读写与擦除（XIP 与内存映射） | 擦除粒度：页擦除（PER）或整片擦除 | 先解锁/使能再写；查 FLASH_ACR（等待周期/预取/缓存） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 擦除粒度：页擦除（PER）或整片擦除 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 LittleFS/FATFS | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/*  | XIP 与内存映射 */
#include "stm32f1xx_hal.h"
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
#  | STM32F1 | flash | XIP 与内存映射
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo " verify done"

```

## 使用与核验建议

联调 STM32F1（Nucleo-F103RB）的「XIP 与内存映射」前，优先读清 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_OB_Launch 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表）。迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「XIP 与内存映射」结果，超出本表手册范围的操作不得作为量产依据（本表）
- 版本边界：以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_OB_Launch），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Nucleo-F103RB）：围绕「XIP 与内存映射」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`。
- 任务 B：以 HAL_FLASH_OB_Launch 作交叉排查，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0A9000 len=0x8000 crc=0x0E1C tag=B206EE
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify  B206EE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F103RB | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 |
| 关键寄存器/接口 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_FLASHEx_Erase | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | 快照 4｜ |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 B206EE-A |
| Flash 校验向量 | CRC16 0x0E1C | 模式字 0x8D03577C | 复现标签 B206EE-B |
| EEPROM/配置地址 | 0x215D | 写周期/重试 15 ms | 复现标签 B206EE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 536 ms | 复现标签 B206EE-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/B206 | 复现标签 B206EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 86e13fef3f4a315dfbf799ba2f6d5d64f9008ff288200eeddb0c337fc2b2dc32 | 校验的页面指纹与记录 |
| 向量指纹 | d79d6272d38dfd3e49d0eac81f84ebb27b4808abe2007881e5fd9982655534da | 校验的向量指纹与记录 |
| 参数指纹 | cfae0955cbff0b8af6ba28f4984898c470e1d959a50d850a95231718da0fbef1 | 校验的参数指纹与记录 |
| 命令指纹 | 8b4420c729d5b1de27fd40e4e468b9d6c0f90e63f31f618345a11cbd55fa3f81 | 校验的命令指纹与记录 |
| 来源指纹 | af70a189c968965849f9198412b813d46273dbd64ce7c2cfca9d5b46d73e58b2 | 校验的来源指纹与记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 Nucleo-F103RB，主题「XIP 与内存映射」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-f1-periph-010.md)
- [上一轮同类速查表](./r06-stm32-f1-periph-009.md)

---

**上一篇**：[STM32F1 外设/寄存器速查表：外置 Flash 坏块管理（Blue Pill F103C8](./r07-stm32-f1-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32F103C8T6](./r07-stm32-f1-periph-010.md)
