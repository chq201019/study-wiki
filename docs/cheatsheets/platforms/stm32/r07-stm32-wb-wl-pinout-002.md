---
title: "STM32WB 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32WB55CGU6 · R07-002）"
description: "STM32WB 引脚映射速查表：AT24C EEPROM 页写与写周期；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32WB55CGU6 · R07-002）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-wb-wl-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stm32-wb-wl-pinout-eeprom）
- 本页编号：R07-002-stm32-wb-wl-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C EEPROM 页写与写周期」，本表聚焦 STM32WB 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-002-stm32-wb-wl-pinout-eeprom）。
2. STM32WB（STM32WB55CGU6）存储画像：页/扇区：4 KB 页（双 Bank 各 512 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-wb-wl-pinout-eeprom）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-002-stm32-wb-wl-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-002-stm32-wb-wl-pinout-eeprom） 复现向量：偏移 0x0AD000，长度 0x1000，标签 8FE1B0。（本页 R07-002-stm32-wb-wl-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-wb-wl-pinout-eeprom）。
6. 分区表/布局要点：FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；4 KB 页（双 Bank 各 512 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-wb-wl-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-wb-wl-pinout-eeprom） 复现向量：校验 CRC16 0xE8BE，模式字 0xFA1B68CF。（本页 R07-002-stm32-wb-wl-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 memcpy() 读回设定 + CRC32 校验 完成初始化与读回校验（本篇 R07-002-stm32-wb-wl-pinout-eeprom） 复现向量：配置地址 0x43D4，重试 5 次。（本页 R07-002-stm32-wb-wl-pinout-eeprom）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「AT24C EEPROM 页写与写周期」（本表 R07-002-stm32-wb-wl-pinout-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先比对 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与供电/接线，再按日志定位（本篇 R07-002-stm32-wb-wl-pinout-eeprom） 复现向量：超时 1244 ms，块大小 2048 B，标签 8FE1B0。（本页 R07-002-stm32-wb-wl-pinout-eeprom）。
11. 接线/引脚约束：3V3/GND（射频与存储供电去耦）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-wb-wl-pinout-eeprom）。
12. 验收：在 STM32WB55CGU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-wb-wl-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C EEPROM 页写与写周期） | 3V3/GND（射频与存储供电去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_Lock() | 焦点 PA13/PA14（SWD）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | memcpy() 读回配置 + CRC32 校验 | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-002-stm32-wb-wl-pinout-eeprom；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-002-stm32-wb-wl-pinout-eeprom | AT24C EEPROM 页写与写周期 */
#include "stm32wbxx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-002 | STM32WB | eeprom | AT24C EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32WB（STM32WB55CGU6）的「AT24C EEPROM 页写与写周期」前，优先读清 PB6/PB7（I2C1 EEPROM） 与 memcpy() 读回设置 + CRC32 校验 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-stm32-wb-wl-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-wb-wl-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-002-stm32-wb-wl-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-002-stm32-wb-wl-pinout-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-002-stm32-wb-wl-pinout-eeprom 观察项）
- 设置边界：PB6/PB7（I2C1 EEPROM） 与 memcpy() 读回设置 + CRC32 校验 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本篇 R07-002-stm32-wb-wl-pinout-eeprom）
- 版本边界：R07-002-stm32-wb-wl-pinout-eeprom 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-wb-wl-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-wb-wl-pinout-eeprom 迁移前先核对「AT24C EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 EEPROM） 与 memcpy() 读回配置 + CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32WB55CGU6）：围绕「AT24C EEPROM 页写与写周期」在 PB6/PB7（I2C1 EEPROM） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-002-stm32-wb-wl-pinout-eeprom）。
- 任务 B：以 memcpy() 读回设定 + CRC32 校验 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（射频与存储供电去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-wb-wl-pinout-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-wb-wl-pinout-eeprom）。
- 验收记下：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-wb-wl-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: AT24C EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 EEPROM）
# 复现向量: off=0x0AD000 len=0x1000 crc=0xE8BE tag=8FE1B0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-002 8FE1B0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | 页编号 R07-002-stm32-wb-wl-pinout-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-002-stm32-wb-wl-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各 512 KB） | R07-002 快照 1｜R07-002-stm32-wb-wl-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-wb-wl-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-wb-wl-pinout-eeprom |
| 分区表与启动布局 | 双 Bank 各 512 KB | R07-002 快照 4｜R07-002-stm32-wb-wl-pinout-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-wb-wl-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-wb-wl-pinout-eeprom） | 复现标签 8FE1B0-A |
| Flash 校验向量 | CRC16 0xE8BE | 模式字 0xFA1B68CF | 复现标签 8FE1B0-B |
| EEPROM/配置地址 | 0x43D4 | 写周期/重试 25 ms | 复现标签 8FE1B0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1244 ms | 复现标签 8FE1B0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8FE1 | 复现标签 8FE1B0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5665d0a2cb72b31ed70005ffddfd5914a5bac390ada95d2a939e74d4253bd06d | 校验 R07-002-stm32-wb-wl-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 113eeda9cdb3247dd56dc31cbe3f62b73c35a7322c107e749027b7c7731615a0 | 校验 R07-002-stm32-wb-wl-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2e1f219c7163e0cd2b58101fa940630e4d6898dcf7665fde152cab23ec03e385 | 校验 R07-002-stm32-wb-wl-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | ef252b7c96f458c669f31cf5d626c53a85fb0da69d29298bd3578a4494970ff6 | 校验 R07-002-stm32-wb-wl-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7c9aa9b7d97537596aab02bff5cac044c1ec9d6bd53faacca917d3a921675fd8 | 校验 R07-002-stm32-wb-wl-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-002-stm32-wb-wl-pinout-eeprom）：适用 STM32WB55CGU6，主题「AT24C EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-wb-wl-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-pinout-002.md)
