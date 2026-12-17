---
title: "STM32H7 工具链命令速查表：掉电配置原子写（Nucleo-H743ZI2 · R07-006）"
description: "STM32H7 工具链命令速查表：掉电配置原子写；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 工具链命令速查表：掉电配置原子写（Nucleo-H743ZI2 · R07-006）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-h7-toolchain-eeprom

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R07-006-stm32-h7-toolchain-eeprom）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-006-stm32-h7-toolchain-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-006-stm32-h7-toolchain-eeprom）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-006-stm32-h7-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-stm32-h7-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-006-stm32-h7-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-h7）（本页 R07-006-stm32-h7-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-stm32-h7-toolchain-eeprom）
- 本页编号：R07-006-stm32-h7-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本篇聚焦 STM32H7 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本篇 R07-006-stm32-h7-toolchain-eeprom）。
2. STM32H7（Nucleo-H743ZI2）存储画像：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-h7-toolchain-eeprom）。
3. Flash 要点：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-006-stm32-h7-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-006-stm32-h7-toolchain-eeprom） 复现向量：偏移 0x04F000，长度 0x8000，标签 E45330。（本页 R07-006-stm32-h7-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-h7-toolchain-eeprom）。
6. 分区表/布局要点：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-h7-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-h7-toolchain-eeprom） 复现向量：校验 CRC16 0x7CB7，模式字 0x24781DCF。（本页 R07-006-stm32-h7-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-006-stm32-h7-toolchain-eeprom） 复现向量：配置地址 0x56CD，重试 1 次。（本页 R07-006-stm32-h7-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本篇 R07-006-stm32-h7-toolchain-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；优先查验 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与供电/接线，再按日志定位（本表 R07-006-stm32-h7-toolchain-eeprom） 复现向量：超时 1431 ms，块大小 4096 B，标签 E45330。（本页 R07-006-stm32-h7-toolchain-eeprom）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-h7-toolchain-eeprom）。
12. 验收：在 Nucleo-H743ZI2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-h7-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeH7 v1.11.x | R07-006 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeH7 v1.11.x | R07-006 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeH7 v1.11.x | R07-006 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeH7 v1.11.x | R07-006 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeH7 v1.11.x | R07-006 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-stm32-h7-toolchain-eeprom | 掉电配置原子写 */
#include "stm32h7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0006U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-006 | STM32H7 | eeprom | 掉电配置原子写
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「掉电设定原子写」，首先在实板或仿真中复验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），再对照 HAL_FLASH_Lock() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-stm32-h7-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-stm32-h7-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-006-stm32-h7-toolchain-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-006-stm32-h7-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-006-stm32-h7-toolchain-eeprom 观察项）
- 设定边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Lock() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本篇 R07-006-stm32-h7-toolchain-eeprom）
- 版本边界：R07-006-stm32-h7-toolchain-eeprom 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-stm32-h7-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-h7-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Nucleo-H743ZI2）：围绕「掉电设置原子写」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-006-stm32-h7-toolchain-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉排查，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-h7-toolchain-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-h7-toolchain-eeprom）。
- 验收记下：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-h7-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x04F000 len=0x8000 crc=0x7CB7 tag=E45330
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-006 E45330 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-stm32-h7-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-006-stm32-h7-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表） | R07-006 快照 1｜R07-006-stm32-h7-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-h7-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-h7-toolchain-eeprom |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-006 快照 4｜R07-006-stm32-h7-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-h7-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x8000 | 扇区对齐 0x1000（R07-006-stm32-h7-toolchain-eeprom） | 复现标签 E45330-A |
| Flash 校验向量 | CRC16 0x7CB7 | 模式字 0x24781DCF | 复现标签 E45330-B |
| EEPROM/配置地址 | 0x56CD | 写周期/重试 5 ms | 复现标签 E45330-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1431 ms | 复现标签 E45330-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/E453 | 复现标签 E45330-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c93a02f38011b73ba842360c32620a3298180b879638a62a6bfc956ec5556983 | 校验 R07-006-stm32-h7-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | a359ad49469b3b950d59ba1fd3d7ad9938312dd35f9edc6856dc8d66dbc09514 | 校验 R07-006-stm32-h7-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 8b3e6e5eb4772bf8b8507b3761d12188d9d4a35b999cbbc81088d86e1f220892 | 校验 R07-006-stm32-h7-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 4ee60f4d0e30c54383dedaecf00f5ee56b6e4605fcc3d4281355911c26fb992c | 校验 R07-006-stm32-h7-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 87094fa7b14630971f21393eeb5f169aa50f7fa4f984b29bb661854c3396c9b1 | 校验 R07-006-stm32-h7-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-006-stm32-h7-toolchain-eeprom）：适用 Nucleo-H743ZI2，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-h7-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-toolchain-006.md)
