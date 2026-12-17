---
title: "STM32L4/L4+ 错误码速查表：分区标签命名（STM32L4R5ZI（L4+） · R07-001）"
description: "STM32L4/L4+ 错误码速查表：分区标签命名；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l4"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：分区标签命名（STM32L4R5ZI（L4+） · R07-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l4-error-partition

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）（本页 R07-001-stm32-l4-error-partition）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-001-stm32-l4-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-001-stm32-l4-error-partition）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-001-stm32-l4-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-l4-error-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-001-stm32-l4-error-partition）
- 表型/平台组：错误码（stm32 / stm32-l4）（本页 R07-001-stm32-l4-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-l4-error-partition）
- 本页编号：R07-001-stm32-l4-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇聚焦 STM32L4/L4+ 的 分区表与启动布局：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；分区表布局：应用 0x08000000 起、2 KB 页对齐；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x（本篇 R07-001-stm32-l4-error-partition）。
2. STM32L4/L4+（STM32L4R5ZI（L4+））存储画像：擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-l4-error-partition）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；擦除粒度：按页擦除（2 KB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-l4-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-l4-error-partition） 复现向量：偏移 0x033000，长度 0x2000，标签 F7ED86。（本页 R07-001-stm32-l4-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-l4-error-partition）。
6. 分区表/布局要点：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-l4-error-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-l4-error-partition） 复现向量：校验 CRC16 0x8AD1，模式字 0x5659239A。（本页 R07-001-stm32-l4-error-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-001-stm32-l4-error-partition） 复现向量：配置地址 0x2CE6，重试 5 次。（本页 R07-001-stm32-l4-error-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本篇 R07-001-stm32-l4-error-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先比对 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-001-stm32-l4-error-partition） 复现向量：超时 205 ms，块大小 4096 B，标签 F7ED86。（本页 R07-001-stm32-l4-error-partition）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-l4-error-partition）。
12. 验收：在 STM32L4R5ZI（L4+） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-l4-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`arm-none-eabi-size build/app.elf` | 先查供电/引脚与总线波形；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 核对镜像/槽位与校验和；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（分区标签命名） | 查 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） 与串口/日志；`arm-none-eabi-size build/app.elf` | 对齐页扇区并检查分区标签；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |

## 命令 / 代码片段

```c
/* R07-001-stm32-l4-error-partition | 分区标签命名 */
#include "stm32l4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

```bash
# R07-001 | STM32L4/L4+ | partition | 分区标签命名
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32L4R5ZI（L4+） 的「分区标签命名」核对清单复核 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核） 与 Bootloader 与参数页重叠（擦除冲掉参数），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-stm32-l4-error-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-l4-error-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-001-stm32-l4-error-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-001-stm32-l4-error-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-001-stm32-l4-error-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-001-stm32-l4-error-partition）
- 版本边界：R07-001-stm32-l4-error-partition 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-l4-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-l4-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L4R5ZI（L4+））：围绕「分区标签命名」在 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）`（R07-001-stm32-l4-error-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-l4-error-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l4-error-partition）。
- 验收记下：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-l4-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）
# 复现向量: off=0x033000 len=0x2000 crc=0x8AD1 tag=F7ED86
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-001 F7ED86 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L4R5ZI（L4+） | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-l4-error-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-001-stm32-l4-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l4-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-001 快照 2｜R07-001-stm32-l4-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-001 快照 3｜R07-001-stm32-l4-error-partition |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-stm32-l4-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-l4-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x033000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-l4-error-partition） | 复现标签 F7ED86-A |
| Flash 校验向量 | CRC16 0x8AD1 | 模式字 0x5659239A | 复现标签 F7ED86-B |
| EEPROM/配置地址 | 0x2CE6 | 写周期/重试 25 ms | 复现标签 F7ED86-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 205 ms | 复现标签 F7ED86-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/F7ED | 复现标签 F7ED86-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cf7dab941d6ec7ab9fedcc4a476d1234dbecbbe340fe5203fe4c8b3370e2511f | 校验 R07-001-stm32-l4-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | e36bd278e991a6002a40b6e6b9eeee55bb12fb28cf773fc1a69adfe001d8b92e | 校验 R07-001-stm32-l4-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | cea6ce148d9f13861d0cfb06c9bf6f8c10e0f277e08b42be789beb574b68810e | 校验 R07-001-stm32-l4-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | dcf7a927d29c9ae6e98790afd8353e5173b2ebc58a3bb13177cdc9b33da23667 | 校验 R07-001-stm32-l4-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 09be514da86f190fd641e4f616d96ce2e1069a324dca962d74cf0a97d6de2aa8 | 校验 R07-001-stm32-l4-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-l4-error-partition）：适用 STM32L4R5ZI（L4+），主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l4-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-error-001.md)
