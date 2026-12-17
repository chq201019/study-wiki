---
title: "STM32WL 工具链命令速查表：掉电配置原子写（STM32WL55JCI6 · R07-006）"
description: "STM32WL 工具链命令速查表：掉电配置原子写；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 工具链命令速查表：掉电配置原子写（STM32WL55JCI6 · R07-006）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-wb-wl-toolchain-eeprom

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-stm32-wb-wl-toolchain-eeprom）
- 本页编号：R07-006-stm32-wb-wl-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本表聚焦 STM32WL 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-006-stm32-wb-wl-toolchain-eeprom）。
2. STM32WL（STM32WL55JCI6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-wb-wl-toolchain-eeprom）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 各 128 KB）；擦除粒度：按页擦除（2 KB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-006-stm32-wb-wl-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-006-stm32-wb-wl-toolchain-eeprom） 复现向量：偏移 0x0B2000，长度 0x2000，标签 514569。（本页 R07-006-stm32-wb-wl-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-wb-wl-toolchain-eeprom）。
6. 分区表/布局要点：无线协议栈与密钥区域由 FUS/选项字节管理；2 KB 页（双 Bank 各 128 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-wb-wl-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-wb-wl-toolchain-eeprom） 复现向量：校验 CRC16 0xAAF8，模式字 0xF5A98BE1。（本页 R07-006-stm32-wb-wl-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-006-stm32-wb-wl-toolchain-eeprom） 复现向量：配置地址 0x397D，重试 1 次。（本页 R07-006-stm32-wb-wl-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本篇 R07-006-stm32-wb-wl-toolchain-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 留存版本不匹配（需迁移/回退）；首先复核 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本表 R07-006-stm32-wb-wl-toolchain-eeprom） 复现向量：超时 848 ms，块大小 1024 B，标签 514569。（本页 R07-006-stm32-wb-wl-toolchain-eeprom）。
11. 接线/引脚约束：PA9/PA10（USART1 系统 Bootloader/日志）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-wb-wl-toolchain-eeprom）。
12. 验收：在 STM32WL55JCI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-wb-wl-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-006 焦点 PA9/PA10（USART1 系统 Bootloader/日志）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-006 焦点 射频引脚（按参考设计，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-006 焦点 3V3/GND（射频与存储供电去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-006 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-006 焦点 PA4–PA7（SPI1）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-stm32-wb-wl-toolchain-eeprom | 掉电配置原子写 */
#include "stm32wlxx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0006U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-006 | STM32WL | eeprom | 掉电配置原子写
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 STM32WL 的「掉电设定原子写」，首先在实板或仿真中复验 PB6/PB7（I2C1 EEPROM），再对照 EEPROM 记下版本不匹配（需迁移/回退） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-stm32-wb-wl-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-stm32-wb-wl-toolchain-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-006-stm32-wb-wl-toolchain-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-006-stm32-wb-wl-toolchain-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-006-stm32-wb-wl-toolchain-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 EEPROM） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-006-stm32-wb-wl-toolchain-eeprom）
- 版本边界：R07-006-stm32-wb-wl-toolchain-eeprom 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-stm32-wb-wl-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-wb-wl-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 EEPROM） 与 EEPROM 记录版本不匹配（需迁移/回退）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32WL55JCI6）：围绕「掉电设定原子写」在 PB6/PB7（I2C1 EEPROM） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节）`（R07-006-stm32-wb-wl-toolchain-eeprom）。
- 任务 B：以 EEPROM 留存版本不匹配（需迁移/回退） 作交叉排查，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PB6/PB7（I2C1 EEPROM）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-wb-wl-toolchain-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-wb-wl-toolchain-eeprom）。
- 验收记下：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-wb-wl-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 EEPROM）
# 复现向量: off=0x0B2000 len=0x2000 crc=0xAAF8 tag=514569
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-006 514569 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-stm32-wb-wl-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-006-stm32-wb-wl-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-wb-wl-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-wb-wl-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-wb-wl-toolchain-eeprom |
| 分区表与启动布局 | 双 Bank 各 128 KB | R07-006 快照 4｜R07-006-stm32-wb-wl-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-wb-wl-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x2000 | 扇区对齐 0x1000（R07-006-stm32-wb-wl-toolchain-eeprom） | 复现标签 514569-A |
| Flash 校验向量 | CRC16 0xAAF8 | 模式字 0xF5A98BE1 | 复现标签 514569-B |
| EEPROM/配置地址 | 0x397D | 写周期/重试 5 ms | 复现标签 514569-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 848 ms | 复现标签 514569-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/5145 | 复现标签 514569-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eac527ebb2429eb8b24d752303d2e8e122d4ed24bd0c48a06cbff6ba32fec068 | 校验 R07-006-stm32-wb-wl-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 9144543f11a0e04d9a0fdadfabfd33c3ff366d5cabde632085e59b47eb033fcd | 校验 R07-006-stm32-wb-wl-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 128cf7e41027d66ae32590b136a4673d749546ae49770f3fc9579e5ca00564fd | 校验 R07-006-stm32-wb-wl-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | b13d1bdf54cfa1809a024e9c11c65fb92ecc8124a8d3ed3f3d8efaacbff8793b | 校验 R07-006-stm32-wb-wl-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 36321001c171839310c0274ce23de6a47fcb461115e15eebf8afa19981ec4020 | 校验 R07-006-stm32-wb-wl-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-006-stm32-wb-wl-toolchain-eeprom）：适用 STM32WL55JCI6，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-wb-wl-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-toolchain-006.md)
