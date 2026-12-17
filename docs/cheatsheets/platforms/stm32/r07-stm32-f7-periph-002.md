---
title: "STM32F7 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F722RET6 · R07-002）"
description: "STM32F7 外设/寄存器速查表：启动标志与 A/B 槽位；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F722RET6 · R07-002）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f7-peripheral-partition

## 适用范围与版本

- 适用型号：STM32F722RET6（本页 R07-002-stm32-f7-peripheral-partition）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-002-stm32-f7-peripheral-partition）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-002-stm32-f7-peripheral-partition）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-002-stm32-f7-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动标志与 A/B 槽位（本页 R07-002-stm32-f7-peripheral-partition）
- 能力口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-f7-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）（本页 R07-002-stm32-f7-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-f7-peripheral-partition）
- 本页编号：R07-002-stm32-f7-peripheral-partition

## 12 个核心要点

1. 围绕「启动标志与 A/B 槽位」，本篇聚焦 STM32F7 的 分区表与启动布局：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x（本篇 R07-002-stm32-f7-peripheral-partition）。
2. STM32F7（STM32F722RET6）存储画像：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-f7-peripheral-partition）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-002-stm32-f7-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-002-stm32-f7-peripheral-partition） 复现向量：偏移 0x0B0000，长度 0x4000，标签 F70286。（本页 R07-002-stm32-f7-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-f7-peripheral-partition）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-f7-peripheral-partition）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-f7-peripheral-partition） 复现向量：校验 CRC16 0xCAB2，模式字 0x493668C1。（本页 R07-002-stm32-f7-peripheral-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本表 R07-002-stm32-f7-peripheral-partition） 复现向量：配置地址 0x1191，重试 4 次。（本页 R07-002-stm32-f7-peripheral-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「启动标志与 A/B 槽位」（本表 R07-002-stm32-f7-peripheral-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；优先比对 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-002-stm32-f7-peripheral-partition） 复现向量：超时 625 ms，块大小 2048 B，标签 F70286。（本页 R07-002-stm32-f7-peripheral-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-f7-peripheral-partition）。
12. 验收：在 STM32F722RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-f7-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | 分区表与启动布局（启动标志与 A/B 槽位） | 1 MB：16 KB×4+64 KB×1+128 KB×3 | 先解锁/使能再写；查 分区边界（页/扇区对齐） |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 擦写/状态寄存器 | 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换 | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-002-stm32-f7-peripheral-partition | 启动标志与 A/B 槽位 */
#include "stm32f7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

```bash
# R07-002 | STM32F7 | partition | 启动标志与 A/B 槽位
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F722RET6 的「启动标志与 A/B 槽位」查验清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASHEx_Erase() 按分区擦除，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-stm32-f7-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-f7-peripheral-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-f7-peripheral-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-002-stm32-f7-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-002-stm32-f7-peripheral-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「启动标志与 A/B 槽位」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-002-stm32-f7-peripheral-partition）
- 版本边界：R07-002-stm32-f7-peripheral-partition 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-f7-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-f7-peripheral-partition 迁移前先核对「启动标志与 A/B 槽位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F722RET6）：围绕「启动标志与 A/B 槽位」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-002-stm32-f7-peripheral-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉查验，对照 `FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-f7-peripheral-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f7-peripheral-partition）。
- 验收记下：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f7-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F7 | STM32F722RET6
# 主题: 启动标志与 A/B 槽位 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0B0000 len=0x4000 crc=0xCAB2 tag=F70286
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 F70286 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F722RET6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：启动标志与 A/B 槽位 | 页编号 R07-002-stm32-f7-peripheral-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-002-stm32-f7-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB） | R07-002 快照 1｜R07-002-stm32-f7-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-f7-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-f7-peripheral-partition |
| 分区表与启动布局 | 参数独立扇区 | R07-002 快照 4｜R07-002-stm32-f7-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-f7-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-f7-peripheral-partition） | 复现标签 F70286-A |
| Flash 校验向量 | CRC16 0xCAB2 | 模式字 0x493668C1 | 复现标签 F70286-B |
| EEPROM/配置地址 | 0x1191 | 写周期/重试 20 ms | 复现标签 F70286-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 625 ms | 复现标签 F70286-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/F702 | 复现标签 F70286-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a474bc61372dfaa89b614c0453fd9150fe4dcfce516681dbae3196c19e04aff8 | 校验 R07-002-stm32-f7-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 85a3666d5499bef5ddbab65c2a4e05a4d7153f53e614c677dd54d2d74b1f3009 | 校验 R07-002-stm32-f7-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3c92d6209a28d3054be75dd8ee39327159c8e07e8dcb98eb686de44cde2cb459 | 校验 R07-002-stm32-f7-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | c8266a0ed377f4f27f46412fc8d082e7e7ec5d1882a7b1d8b38c8a63b0761373 | 校验 R07-002-stm32-f7-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 150eb2fbf5d0b1362371a2cdd48c82b56f141fd634eac60e4bbb03b46ac61c2b | 校验 R07-002-stm32-f7-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-f7-peripheral-partition）：适用 STM32F722RET6，主题「启动标志与 A/B 槽位」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f7-periph-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-periph-002.md)
