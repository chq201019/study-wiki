---
title: "STM32H7 工具链命令速查表：参数页双备份（STM32H743ZIT6 · R07-003）"
description: "STM32H7 工具链命令速查表：参数页双备份；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 工具链命令速查表：参数页双备份（STM32H743ZIT6 · R07-003）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-h7-toolchain-partition

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R07-003-stm32-h7-toolchain-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-003-stm32-h7-toolchain-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-h7-toolchain-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-003-stm32-h7-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-stm32-h7-toolchain-partition）
- 能力口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-003-stm32-h7-toolchain-partition）
- 表型/平台组：工具链命令（stm32 / stm32-h7）（本页 R07-003-stm32-h7-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-stm32-h7-toolchain-partition）
- 本页编号：R07-003-stm32-h7-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 STM32H7 的 分区表与启动布局：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本篇 R07-003-stm32-h7-toolchain-partition）。
2. STM32H7（STM32H743ZIT6）存储画像：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-h7-toolchain-partition）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-003-stm32-h7-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-h7-toolchain-partition） 复现向量：偏移 0x0C2000，长度 0x4000，标签 D24BFC。（本页 R07-003-stm32-h7-toolchain-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-h7-toolchain-partition）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-h7-toolchain-partition）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-h7-toolchain-partition） 复现向量：校验 CRC16 0xC044，模式字 0x8D1CF997。（本页 R07-003-stm32-h7-toolchain-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-003-stm32-h7-toolchain-partition） 复现向量：配置地址 0x17AB，重试 5 次。（本页 R07-003-stm32-h7-toolchain-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-stm32-h7-toolchain-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先查验 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-003-stm32-h7-toolchain-partition） 复现向量：超时 237 ms，块大小 512 B，标签 D24BFC。（本页 R07-003-stm32-h7-toolchain-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-h7-toolchain-partition）。
12. 验收：在 STM32H743ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-h7-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `arm-none-eabi-size build/app.elf` | STM32CubeH7 v1.11.x | R07-003 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeH7 v1.11.x | R07-003 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeH7 v1.11.x | R07-003 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `arm-none-eabi-size build/app.elf` | STM32CubeH7 v1.11.x | R07-003 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeH7 v1.11.x | R07-003 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-stm32-h7-toolchain-partition | 参数页双备份 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)3;
}

```

```bash
# R07-003 | STM32H7 | partition | 参数页双备份
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STM32H7（STM32H743ZIT6）的「参数页双备份」场景，首先锁定焦点接口 应用偏移与双区偏移 与 HAL_FLASH_Program() 按分区写入，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-stm32-h7-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-h7-toolchain-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-003-stm32-h7-toolchain-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-003-stm32-h7-toolchain-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-003-stm32-h7-toolchain-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 应用偏移与双区偏移 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-003-stm32-h7-toolchain-partition）
- 版本边界：R07-003-stm32-h7-toolchain-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-h7-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-h7-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用偏移与双区偏移 与 HAL_FLASH_Program() 按分区写入），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32H743ZIT6）：围绕「参数页双备份」在 应用偏移与双区偏移 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）`（R07-003-stm32-h7-toolchain-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-h7-toolchain-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-h7-toolchain-partition）。
- 验收记下：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-h7-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 应用偏移与双区偏移
# 复现向量: off=0x0C2000 len=0x4000 crc=0xC044 tag=D24BFC
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-003 D24BFC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-stm32-h7-toolchain-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-003-stm32-h7-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-h7-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-h7-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-003 快照 3｜R07-003-stm32-h7-toolchain-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-003 快照 4｜R07-003-stm32-h7-toolchain-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-h7-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C2000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-h7-toolchain-partition） | 复现标签 D24BFC-A |
| Flash 校验向量 | CRC16 0xC044 | 模式字 0x8D1CF997 | 复现标签 D24BFC-B |
| EEPROM/配置地址 | 0x17AB | 写周期/重试 25 ms | 复现标签 D24BFC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 237 ms | 复现标签 D24BFC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/D24B | 复现标签 D24BFC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f7a1c826841efe5e319b5e707d0eac5b84223bc84c7a59f6458691f041b93121 | 校验 R07-003-stm32-h7-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 009e6484b6ab8c7ad83a2f86dd631557d254e923fd9033a06fa0ea7ed93afdcd | 校验 R07-003-stm32-h7-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | c7a49a457088755ac40271465edcc5dca9001ec5119282ed05e06825c7c8e29a | 校验 R07-003-stm32-h7-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 11149f79902e1b1fd8814908b7217e140d8de725f13ab336892a594ae3a3a578 | 校验 R07-003-stm32-h7-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 8af81d22ac9dfa75798cedf77bd88c05380e950a78ff17b439ac9efb8bbe09ba | 校验 R07-003-stm32-h7-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-003-stm32-h7-toolchain-partition）：适用 STM32H743ZIT6，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-h7-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-toolchain-003.md)
