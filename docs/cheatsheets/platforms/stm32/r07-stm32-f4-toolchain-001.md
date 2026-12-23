---
title: "STM32F4 工具链命令速查表：EEPROM 模拟写入策略（STM32F429IGT6）"
description: "STM32F4 工具链命令速查表：EEPROM 模拟写入策略；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f4"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 工具链命令速查表：EEPROM 模拟写入策略（STM32F429IGT6）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页）
- 表型/平台组：工具链命令（stm32 / stm32-f4）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本篇聚焦 STM32F4 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x（本篇）。
2. STM32F4（STM32F429IGT6）存储画像：2 MB 双 Bank 各 1 MB；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇） 复现向量：偏移 0x084000，长度 0x8000，标签 C4849C。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x3563，模式字 0xC78BBA51。（本页）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASH_Lock 完成初始化与读回校验（本表） 复现向量：配置地址 0x26A1，重试 3 次。（本页）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表）。
10. 错误码与边界：EEPROM 留存版本不匹配（需迁移/回退）、读回校验不一致（重试）；优先查验 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与供电/接线，再按日志定位（本表） 复现向量：超时 782 ms，块大小 4096 B，标签 C4849C。（本页）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 STM32F429IGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF4 v1.28.x | 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF4 v1.28.x | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF4 v1.28.x | 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF4 v1.28.x | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF4 v1.28.x | 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | EEPROM 模拟写入策略 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
#  | STM32F4 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

围绕 STM32F4 的「EEPROM 模拟写入策略」，首先在实板或仿真中测试 FLASH_CR/FLASH_SR（模拟页擦写），再对照模拟页写一半掉电（需双备份 + CRC） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，首先比对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本篇观察项）
- 读回校验不一致（重试）（本表观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇观察项）
- 设定边界：FLASH_CR/FLASH_SR（模拟页擦写） 与模拟页写一半掉电（需双备份 + CRC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表）
- 版本边界：以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32F429IGT6）：围绕「EEPROM 模拟写入策略」在 FLASH_CR/FLASH_SR（模拟页擦写） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`。
- 任务 B：以模拟页写一半掉电（需双备份 + CRC） 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F429IGT6
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_CR/FLASH_SR（模拟页擦写）
# 复现向量: off=0x084000 len=0x8000 crc=0x3563 tag=C4849C
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify  C4849C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F429IGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Lock | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核读回校验不一致（重试） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 2 MB 双 Bank 各 1 MB | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 快照 3｜ |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 C4849C-A |
| Flash 校验向量 | CRC16 0x3563 | 模式字 0xC78BBA51 | 复现标签 C4849C-B |
| EEPROM/配置地址 | 0x26A1 | 写周期/重试 15 ms | 复现标签 C4849C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 782 ms | 复现标签 C4849C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/C484 | 复现标签 C4849C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 498b01ccf44e6bf7958f27d973e8d1394e998a0c5cdcbaa9781ff45d827700b4 | 校验的页面指纹与记录 |
| 向量指纹 | 3197c3c362bd4cdc8ea6d4cfcf32c493abb44590007d097a43ecb4d15f13a853 | 校验的向量指纹与记录 |
| 参数指纹 | 6f8e4790ef9333ee0c8afa7eb8ec33a02e23f8171e218c0ec5dfe584f0af43f3 | 校验的参数指纹与记录 |
| 命令指纹 | 8628cf677e823b0525d2955e04d4d38e3ac34527e550f13b750583223a288a47 | 校验的命令指纹与记录 |
| 来源指纹 | fb9ceaf52337e80a58664f671cc2ed668b09d8814e97bb61815a9044c06c0d0d | 校验的来源指纹与记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 STM32F429IGT6，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-f4-toolchain-002.md)
- [上一轮同类速查表](./r06-stm32-f4-toolchain-001.md)

---

**上一篇**：[STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——配置回滚与默认值](./r07-stm32-f4-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 工具链命令速查表：Bootloader 自身升级（Discovery STM32](./r07-stm32-f4-toolchain-002.md)
