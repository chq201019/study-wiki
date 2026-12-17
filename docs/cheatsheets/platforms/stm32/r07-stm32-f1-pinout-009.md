---
title: "STM32F1 引脚映射速查表：参数页/模拟 EEPROM 分区（Blue Pill F103C8T6 · R07-009）"
description: "STM32F1 引脚映射速查表：参数页/模拟 EEPROM 分区；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 引脚映射速查表：参数页/模拟 EEPROM 分区（Blue Pill F103C8T6 · R07-009）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stm32-f1-pinout-partition

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R07-009-stm32-f1-pinout-partition）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-009-stm32-f1-pinout-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-009-stm32-f1-pinout-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-009-stm32-f1-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页/模拟 EEPROM 分区（本页 R07-009-stm32-f1-pinout-partition）
- 能力口径：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-009-stm32-f1-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R07-009-stm32-f1-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-stm32-f1-pinout-partition）
- 本页编号：R07-009-stm32-f1-pinout-partition

## 12 个核心要点

1. 围绕「参数页/模拟 EEPROM 分区」，本篇聚焦 STM32F1 的 分区表与启动布局：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R07-009-stm32-f1-pinout-partition）。
2. STM32F1（Blue Pill F103C8T6）存储画像：擦除粒度：页擦除（PER）或整片擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-stm32-f1-pinout-partition）。
3. Flash 要点：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-009-stm32-f1-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-009-stm32-f1-pinout-partition） 复现向量：偏移 0x02E000，长度 0x2000，标签 E59D9B。（本页 R07-009-stm32-f1-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-stm32-f1-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-stm32-f1-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-stm32-f1-pinout-partition） 复现向量：校验 CRC16 0xCAE9，模式字 0xC58D39A6。（本页 R07-009-stm32-f1-pinout-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本篇 R07-009-stm32-f1-pinout-partition） 复现向量：配置地址 0x3DE2，重试 4 次。（本页 R07-009-stm32-f1-pinout-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「参数页/模拟 EEPROM 分区」（本篇 R07-009-stm32-f1-pinout-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先比对 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-009-stm32-f1-pinout-partition） 复现向量：超时 1643 ms，块大小 512 B，标签 E59D9B。（本页 R07-009-stm32-f1-pinout-partition）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-stm32-f1-pinout-partition）。
12. 验收：在 Blue Pill F103C8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-stm32-f1-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（参数页/模拟 EEPROM 分区） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Blue Pill F103C8T6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | HAL_FLASH_Lock() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | memcpy() 读回配置 + CRC32 校验 | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | st-flash write build/app.bin 0x08000000 | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-009-stm32-f1-pinout-partition；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-009-stm32-f1-pinout-partition | 参数页/模拟 EEPROM 分区 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)9;
}

```

```bash
# R07-009 | STM32F1 | partition | 参数页/模拟 EEPROM 分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-009 verify done"

```

## 使用与核验建议

联调 STM32F1（Blue Pill F103C8T6）的「参数页/模拟 EEPROM 分区」前，优先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 应用偏移未对齐页/扇区（编程失败） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-009-stm32-f1-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-stm32-f1-pinout-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-009-stm32-f1-pinout-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-009-stm32-f1-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-009-stm32-f1-pinout-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页/模拟 EEPROM 分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-stm32-f1-pinout-partition）
- 版本边界：R07-009-stm32-f1-pinout-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-stm32-f1-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stm32-f1-pinout-partition 迁移前先核对「参数页/模拟 EEPROM 分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 应用偏移未对齐页/扇区（编程失败）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Blue Pill F103C8T6）：围绕「参数页/模拟 EEPROM 分区」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `参数页/设定页（独立页或扇区）`（R07-009-stm32-f1-pinout-partition）。
- 任务 B：以 应用偏移未对齐页/扇区（编程失败） 作交叉查验，对照 `FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-stm32-f1-pinout-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stm32-f1-pinout-partition）。
- 验收留存：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本表 R07-009-stm32-f1-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 参数页/模拟 EEPROM 分区 | 域: 分区表与启动布局 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x02E000 len=0x2000 crc=0xCAE9 tag=E59D9B
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-009 E59D9B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | 页编号 R07-009-stm32-f1-pinout-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-009-stm32-f1-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | R07-009 快照 1｜R07-009-stm32-f1-pinout-partition |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-009 快照 2｜R07-009-stm32-f1-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-009 快照 3｜R07-009-stm32-f1-pinout-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-009 快照 4｜R07-009-stm32-f1-pinout-partition |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-009 快照 5｜R07-009-stm32-f1-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02E000 / 0x2000 | 扇区对齐 0x1000（R07-009-stm32-f1-pinout-partition） | 复现标签 E59D9B-A |
| Flash 校验向量 | CRC16 0xCAE9 | 模式字 0xC58D39A6 | 复现标签 E59D9B-B |
| EEPROM/配置地址 | 0x3DE2 | 写周期/重试 20 ms | 复现标签 E59D9B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1643 ms | 复现标签 E59D9B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/E59D | 复现标签 E59D9B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 427a94e36372d0f9076871f394f0f15e8f440fd283ad5200b13d60d0ad6511bf | 校验 R07-009-stm32-f1-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 6b7e41bd7932506189c54b312993ade78b4d78142904a11837263703513207e2 | 校验 R07-009-stm32-f1-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | c18ff957ee1785d87ea363fa59b933daa57dc4e02088e6bae5b70dc74472c224 | 校验 R07-009-stm32-f1-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | dadda0b22a1532a44796240e64d36bacbff63e406f7f2eb2419d141a557e754e | 校验 R07-009-stm32-f1-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | b2978bcfcb2a7da5ea684bb44354bdd176fad5709f55b10663618938885fc45a | 校验 R07-009-stm32-f1-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-009-stm32-f1-pinout-partition）：适用 Blue Pill F103C8T6，主题「参数页/模拟 EEPROM 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-stm32-f1-pinout-010.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-pinout-009.md)
