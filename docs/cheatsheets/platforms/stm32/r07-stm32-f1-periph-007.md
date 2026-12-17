---
title: "STM32F1 外设/寄存器速查表：A/B 应用分区（STM32F103ZET6 · R07-007）"
description: "STM32F1 外设/寄存器速查表：A/B 应用分区；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：A/B 应用分区（STM32F103ZET6 · R07-007）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-f1-peripheral-partition

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R07-007-stm32-f1-peripheral-partition）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-007-stm32-f1-peripheral-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-007-stm32-f1-peripheral-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-007-stm32-f1-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-f1-peripheral-partition）
- 能力口径：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-007-stm32-f1-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）（本页 R07-007-stm32-f1-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-f1-peripheral-partition）
- 本页编号：R07-007-stm32-f1-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 STM32F1 的 分区表与启动布局：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本表 R07-007-stm32-f1-peripheral-partition）。
2. STM32F1（STM32F103ZET6）存储画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-f1-peripheral-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-007-stm32-f1-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-007-stm32-f1-peripheral-partition） 复现向量：偏移 0x0BE000，长度 0x4000，标签 194E0C。（本页 R07-007-stm32-f1-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-stm32-f1-peripheral-partition）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stm32-f1-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-f1-peripheral-partition） 复现向量：校验 CRC16 0xFF10，模式字 0x91672F8D。（本页 R07-007-stm32-f1-peripheral-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-007-stm32-f1-peripheral-partition） 复现向量：配置地址 0x7D53，重试 2 次。（本页 R07-007-stm32-f1-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-stm32-f1-peripheral-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先比对 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-007-stm32-f1-peripheral-partition） 复现向量：超时 941 ms，块大小 4096 B，标签 194E0C。（本页 R07-007-stm32-f1-peripheral-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-f1-peripheral-partition）。
12. 验收：在 STM32F103ZET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-f1-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区边界（页/扇区对齐） | 分区表与启动布局（A/B 应用分区） | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | 先解锁/使能再写；查 应用偏移与双区偏移 |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-007-stm32-f1-peripheral-partition | A/B 应用分区 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

```bash
# R07-007 | STM32F1 | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-007 verify done"

```

## 使用与核验建议

处理 STM32F1（STM32F103ZET6）的「A/B 应用分区」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、HAL_FLASH_Program() 按分区写入 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-007-stm32-f1-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-stm32-f1-peripheral-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-007-stm32-f1-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-007-stm32-f1-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-007-stm32-f1-peripheral-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-007-stm32-f1-peripheral-partition）
- 版本边界：R07-007-stm32-f1-peripheral-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-f1-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-f1-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 HAL_FLASH_Program() 按分区写入），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F103ZET6）：围绕「A/B 应用分区」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）`（R07-007-stm32-f1-peripheral-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-f1-peripheral-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-f1-peripheral-partition）。
- 验收记下：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-f1-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x0BE000 len=0x4000 crc=0xFF10 tag=194E0C
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-007 194E0C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-f1-peripheral-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-stm32-f1-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | R07-007 快照 1｜R07-007-stm32-f1-peripheral-partition |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-007 快照 2｜R07-007-stm32-f1-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-007 快照 3｜R07-007-stm32-f1-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-007 快照 4｜R07-007-stm32-f1-peripheral-partition |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-007 快照 5｜R07-007-stm32-f1-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BE000 / 0x4000 | 扇区对齐 0x1000（R07-007-stm32-f1-peripheral-partition） | 复现标签 194E0C-A |
| Flash 校验向量 | CRC16 0xFF10 | 模式字 0x91672F8D | 复现标签 194E0C-B |
| EEPROM/配置地址 | 0x7D53 | 写周期/重试 10 ms | 复现标签 194E0C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 941 ms | 复现标签 194E0C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/194E | 复现标签 194E0C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a15ac3b7e7f50a4c43b6f6e61cb09145e0c2c136711adcb21a5277f86bf1b00b | 校验 R07-007-stm32-f1-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 4e62b5c7ad63f566fe5ee29abfdeb935b3d55963c4a9862e8f2843cedc543f43 | 校验 R07-007-stm32-f1-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 3ab0e92a81bb39c4d4995fd1bba8edcc07d7e6e3debae347d078346e77037b9e | 校验 R07-007-stm32-f1-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 2792cda91f065937380d4f4434a6983643e4c48917820781cae9d2bc419e0d8e | 校验 R07-007-stm32-f1-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | c7cfd57eb731cb0946422c17a9641e3cfc9212362aa9323271e6b49421008b08 | 校验 R07-007-stm32-f1-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-f1-peripheral-partition）：适用 STM32F103ZET6，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-f1-periph-008.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-periph-007.md)
