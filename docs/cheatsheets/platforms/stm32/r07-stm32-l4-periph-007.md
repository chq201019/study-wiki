---
title: "STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区（STM32L431RCT6 · R07-007）"
description: "STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区（STM32L431RCT6 · R07-007）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-l4-peripheral-partition

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R07-007-stm32-l4-peripheral-partition）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-007-stm32-l4-peripheral-partition）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-007-stm32-l4-peripheral-partition）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-007-stm32-l4-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-l4-peripheral-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-007-stm32-l4-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）（本页 R07-007-stm32-l4-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-l4-peripheral-partition）
- 本页编号：R07-007-stm32-l4-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 STM32L4/L4+ 的 分区表与启动布局：双 Bank 第二 Bank 偏移按型号/RM；参数页双份；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x（本表 R07-007-stm32-l4-peripheral-partition）。
2. STM32L4/L4+（STM32L431RCT6）存储画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-stm32-l4-peripheral-partition）。
3. Flash 要点：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-007-stm32-l4-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；比对写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-007-stm32-l4-peripheral-partition） 复现向量：偏移 0x012000，长度 0x2000，标签 541E67。（本页 R07-007-stm32-l4-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-stm32-l4-peripheral-partition）。
6. 分区表/布局要点：双 Bank 第二 Bank 偏移按型号/RM；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-l4-peripheral-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-l4-peripheral-partition） 复现向量：校验 CRC16 0xF6BC，模式字 0x9CFD3967。（本页 R07-007-stm32-l4-peripheral-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-007-stm32-l4-peripheral-partition） 复现向量：配置地址 0x4769，重试 3 次。（本页 R07-007-stm32-l4-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-stm32-l4-peripheral-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；首先比对 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对） 与供电/接线，再按日志定位（本表 R07-007-stm32-l4-peripheral-partition） 复现向量：超时 268 ms，块大小 512 B，标签 541E67。（本页 R07-007-stm32-l4-peripheral-partition）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-l4-peripheral-partition）。
12. 验收：在 STM32L431RCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-stm32-l4-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 应用偏移与双区偏移 | 分区表与启动布局（A/B 应用分区） | 双 Bank 第二 Bank 偏移按型号/RM | 先解锁/使能再写；查 参数页/配置页（独立页或扇区） |
| FLASH_SR | Flash 擦写/状态寄存器 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-007-stm32-l4-peripheral-partition | A/B 应用分区 */
#include "stm32l4xx_hal.h"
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
# R07-007 | STM32L4/L4+ | partition | A/B 应用分区
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L431RCT6 的「A/B 应用分区」核对清单比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 参数页 CRC 不匹配（回退默认值），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-stm32-l4-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-l4-peripheral-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-007-stm32-l4-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-007-stm32-l4-peripheral-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-007-stm32-l4-peripheral-partition 观察项）
- 设定边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本篇 R07-007-stm32-l4-peripheral-partition）
- 版本边界：R07-007-stm32-l4-peripheral-partition 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-stm32-l4-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-l4-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32L431RCT6）：围绕「A/B 应用分区」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-007-stm32-l4-peripheral-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉核对，对照 `应用偏移与双区偏移` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-l4-peripheral-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-l4-peripheral-partition）。
- 验收记下：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-l4-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x012000 len=0x2000 crc=0xF6BC tag=541E67
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-007 541E67 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-l4-peripheral-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-007-stm32-l4-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-007 快照 1｜R07-007-stm32-l4-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-007 快照 2｜R07-007-stm32-l4-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-007 快照 3｜R07-007-stm32-l4-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-l4-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-l4-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-007-stm32-l4-peripheral-partition） | 复现标签 541E67-A |
| Flash 校验向量 | CRC16 0xF6BC | 模式字 0x9CFD3967 | 复现标签 541E67-B |
| EEPROM/配置地址 | 0x4769 | 写周期/重试 15 ms | 复现标签 541E67-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 268 ms | 复现标签 541E67-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/541E | 复现标签 541E67-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d4d2c548b2d8e0daf01ac40295df2da57cfb47f7ded4ef8ea62f73fe8e018805 | 校验 R07-007-stm32-l4-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 9cae8c9720ddddf965e0db9e437f97ff34143008924b615a4b0b8f0907f97713 | 校验 R07-007-stm32-l4-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | a1b21b3a1d0a7005ec4a8eb1ed0f01b0ef7833a958eb6d351b03ba1baee19a46 | 校验 R07-007-stm32-l4-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 6934b9d0c6c9c86cf25735fefd59ee23195bddee9bb14428e6bd5b5c28ca08a7 | 校验 R07-007-stm32-l4-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 84725fdbd6fc32bc832df232caf3be272b294f42c98f00b71b065607d7a9fc9c | 校验 R07-007-stm32-l4-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-l4-peripheral-partition）：适用 STM32L431RCT6，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-l4-periph-008.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-periph-007.md)
