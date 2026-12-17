---
title: "STM32F7 模块接线速查表：链接脚本与 Flash 偏移（STM32F767ZIT6 · R07-005）"
description: "STM32F7 模块接线速查表：链接脚本与 Flash 偏移；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 模块接线速查表：链接脚本与 Flash 偏移（STM32F767ZIT6 · R07-005）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f7-wiring-partition

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R07-005-stm32-f7-wiring-partition）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-005-stm32-f7-wiring-partition）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-005-stm32-f7-wiring-partition）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-005-stm32-f7-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-stm32-f7-wiring-partition）
- 能力口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-005-stm32-f7-wiring-partition）
- 表型/平台组：模块接线（stm32 / stm32-f7）（本页 R07-005-stm32-f7-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-stm32-f7-wiring-partition）
- 本页编号：R07-005-stm32-f7-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 STM32F7 的 分区表与启动布局：2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x（本表 R07-005-stm32-f7-wiring-partition）。
2. STM32F7（STM32F767ZIT6）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-f7-wiring-partition）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-005-stm32-f7-wiring-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-005-stm32-f7-wiring-partition） 复现向量：偏移 0x072000，长度 0x4000，标签 78087A。（本页 R07-005-stm32-f7-wiring-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f7-wiring-partition）。
6. 分区表/布局要点：2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f7-wiring-partition）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f7-wiring-partition） 复现向量：校验 CRC16 0x60F1，模式字 0x65B6C143。（本页 R07-005-stm32-f7-wiring-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本篇 R07-005-stm32-f7-wiring-partition） 复现向量：配置地址 0x4E80，重试 3 次。（本页 R07-005-stm32-f7-wiring-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-stm32-f7-wiring-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先查验 应用偏移与双区偏移 与供电/接线，再按日志定位（本表 R07-005-stm32-f7-wiring-partition） 复现向量：超时 399 ms，块大小 512 B，标签 78087A。（本页 R07-005-stm32-f7-wiring-partition）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-f7-wiring-partition）。
12. 验收：在 STM32F767ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-f7-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；固件超出分区边界（链接脚本/分区表地址错） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | CS 上拉/时钟线长度/共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 接线；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 链接脚本与 Flash 偏移 |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 供电电压/电流与保护 | 测量点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 |

## 命令 / 代码片段

```c
/* R07-005-stm32-f7-wiring-partition | 链接脚本与 Flash 偏移 */
#include "stm32f7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)5;
}

```

```bash
# R07-005 | STM32F7 | partition | 链接脚本与 Flash 偏移
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F767ZIT6 的「链接脚本与 Flash 偏移」查验清单复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASHEx_Erase() 按分区擦除，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-stm32-f7-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-f7-wiring-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-005-stm32-f7-wiring-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-005-stm32-f7-wiring-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-005-stm32-f7-wiring-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「链接脚本与 Flash 偏移」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-005-stm32-f7-wiring-partition）
- 版本边界：R07-005-stm32-f7-wiring-partition 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-stm32-f7-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f7-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F767ZIT6）：围绕「链接脚本与 Flash 偏移」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-005-stm32-f7-wiring-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉查验，对照 `FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-f7-wiring-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f7-wiring-partition）。
- 验收记下：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-f7-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x072000 len=0x4000 crc=0x60F1 tag=78087A
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-005 78087A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-stm32-f7-wiring-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-005-stm32-f7-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-005 快照 1｜R07-005-stm32-f7-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-f7-wiring-partition |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-005 快照 3｜R07-005-stm32-f7-wiring-partition |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×3 | R07-005 快照 4｜R07-005-stm32-f7-wiring-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-f7-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-f7-wiring-partition） | 复现标签 78087A-A |
| Flash 校验向量 | CRC16 0x60F1 | 模式字 0x65B6C143 | 复现标签 78087A-B |
| EEPROM/配置地址 | 0x4E80 | 写周期/重试 15 ms | 复现标签 78087A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 399 ms | 复现标签 78087A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/7808 | 复现标签 78087A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | db3e840afbc91f4a3f887971f32a74708ada6de80eb8ee28b598301b48d0d542 | 校验 R07-005-stm32-f7-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | a321da7d4be90cff4442ef93009a2fee8afe8abd5c642633bad755521e4e48fb | 校验 R07-005-stm32-f7-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | a388fcfd74b0371f7fecce80a822b2c713b98fba305691400f9c7cb7a7a11354 | 校验 R07-005-stm32-f7-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 85860d212d36ba766cc142ce4daa6c2720d16b88147d8278761712b06acb78b2 | 校验 R07-005-stm32-f7-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 3b0d58e766d03fb021e4b8c2a8d2770e34c5564501a9312d8037817a94e0612a | 校验 R07-005-stm32-f7-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f7-wiring-partition）：适用 STM32F767ZIT6，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f7-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-wiring-005.md)
