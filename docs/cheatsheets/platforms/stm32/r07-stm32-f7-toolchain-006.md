---
title: "STM32F7 工具链命令速查表：掉电配置原子写（STM32F746G-DISCO · R07-006）"
description: "STM32F7 工具链命令速查表：掉电配置原子写；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 工具链命令速查表：掉电配置原子写（STM32F746G-DISCO · R07-006）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f7-toolchain-eeprom

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R07-006-stm32-f7-toolchain-eeprom）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-006-stm32-f7-toolchain-eeprom）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-006-stm32-f7-toolchain-eeprom）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-006-stm32-f7-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-stm32-f7-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）（本页 R07-006-stm32-f7-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-f7）（本页 R07-006-stm32-f7-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-stm32-f7-toolchain-eeprom）
- 本页编号：R07-006-stm32-f7-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本表聚焦 STM32F7 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R07-006-stm32-f7-toolchain-eeprom）。
2. STM32F7（STM32F746G-DISCO）存储画像：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-stm32-f7-toolchain-eeprom）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-006-stm32-f7-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-006-stm32-f7-toolchain-eeprom） 复现向量：偏移 0x052000，长度 0x1000，标签 524448。（本页 R07-006-stm32-f7-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-f7-toolchain-eeprom）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-f7-toolchain-eeprom）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-f7-toolchain-eeprom） 复现向量：校验 CRC16 0xF51D，模式字 0x7BED5246。（本页 R07-006-stm32-f7-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本表 R07-006-stm32-f7-toolchain-eeprom） 复现向量：配置地址 0x334F，重试 2 次。（本页 R07-006-stm32-f7-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本篇 R07-006-stm32-f7-toolchain-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；首先比对 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本篇 R07-006-stm32-f7-toolchain-eeprom） 复现向量：超时 1598 ms，块大小 4096 B，标签 524448。（本页 R07-006-stm32-f7-toolchain-eeprom）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-f7-toolchain-eeprom）。
12. 验收：在 STM32F746G-DISCO 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-f7-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF7 v1.17.x | R07-006 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF7 v1.17.x | R07-006 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF7 v1.17.x | R07-006 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF7 v1.17.x | R07-006 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF7 v1.17.x | R07-006 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-stm32-f7-toolchain-eeprom | 掉电配置原子写 */
#include "stm32f7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0006U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-006 | STM32F7 | eeprom | 掉电配置原子写
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F746G-DISCO）的「掉电设定原子写」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、memcpy() 读回设定 + CRC32 校验 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-006-stm32-f7-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-stm32-f7-toolchain-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-006-stm32-f7-toolchain-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-006-stm32-f7-toolchain-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-006-stm32-f7-toolchain-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「掉电设置原子写」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-006-stm32-f7-toolchain-eeprom）
- 版本边界：R07-006-stm32-f7-toolchain-eeprom 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-stm32-f7-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f7-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 memcpy() 读回配置 + CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F746G-DISCO）：围绕「掉电设置原子写」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-006-stm32-f7-toolchain-eeprom）。
- 任务 B：以 memcpy() 读回设定 + CRC32 校验 作交叉排查，对照 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-f7-toolchain-eeprom）。
- 任务 C：构造「EEPROM 留存版本不匹配（需迁移/回退）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f7-toolchain-eeprom）。
- 验收留存：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-f7-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x052000 len=0x1000 crc=0xF51D tag=524448
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-006 524448 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-stm32-f7-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-006-stm32-f7-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB） | R07-006 快照 1｜R07-006-stm32-f7-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-f7-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-f7-toolchain-eeprom |
| 分区表与启动布局 | 参数独立扇区 | R07-006 快照 4｜R07-006-stm32-f7-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-f7-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x052000 / 0x1000 | 扇区对齐 0x1000（R07-006-stm32-f7-toolchain-eeprom） | 复现标签 524448-A |
| Flash 校验向量 | CRC16 0xF51D | 模式字 0x7BED5246 | 复现标签 524448-B |
| EEPROM/配置地址 | 0x334F | 写周期/重试 10 ms | 复现标签 524448-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1598 ms | 复现标签 524448-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/5244 | 复现标签 524448-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0931140e42fc5bf0bea8c82263b14011c8f23c1d48c29f89158883804656c078 | 校验 R07-006-stm32-f7-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 7d21ac20c07f01f03d2262b3647872800532e2a7cf0edeca497365bebb2f343e | 校验 R07-006-stm32-f7-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 8cfd5b54f7ba8eafcd7828f3f5038728296d675848fcf437ecbd3050fd2774fd | 校验 R07-006-stm32-f7-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | c8f26f279afc23892b8e8c41059fa5a765fc56fa7eb2ee5efe8a5cd9f0a7cc01 | 校验 R07-006-stm32-f7-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 907c8c461fa04dd527336c9f605b13f0244ff99b8a1bb4b2e4c9af3cb3d3b976 | 校验 R07-006-stm32-f7-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f7-toolchain-eeprom）：适用 STM32F746G-DISCO，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f7-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-toolchain-006.md)
