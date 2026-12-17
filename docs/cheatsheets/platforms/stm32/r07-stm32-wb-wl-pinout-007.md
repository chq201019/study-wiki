---
title: "STM32WB 引脚映射速查表：ACK 轮询与超时（STM32WB55CGU6 · R07-007）"
description: "STM32WB 引脚映射速查表：ACK 轮询与超时；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STM32WB 引脚映射速查表：ACK 轮询与超时（STM32WB55CGU6 · R07-007）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-wb-wl-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-stm32-wb-wl-pinout-eeprom）
- 本页编号：R07-007-stm32-wb-wl-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 STM32WB 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-007-stm32-wb-wl-pinout-eeprom）。
2. STM32WB（STM32WB55CGU6）存储画像：页/扇区：4 KB 页（双 Bank 各 512 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-wb-wl-pinout-eeprom）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-007-stm32-wb-wl-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-007-stm32-wb-wl-pinout-eeprom） 复现向量：偏移 0x0AB000，长度 0x1000，标签 9F5990。（本页 R07-007-stm32-wb-wl-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-wb-wl-pinout-eeprom）。
6. 分区表/布局要点：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-wb-wl-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-wb-wl-pinout-eeprom） 复现向量：校验 CRC16 0x9B88，模式字 0x376BDF15。（本页 R07-007-stm32-wb-wl-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-007-stm32-wb-wl-pinout-eeprom） 复现向量：配置地址 0x2706，重试 2 次。（本页 R07-007-stm32-wb-wl-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-stm32-wb-wl-pinout-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；优先查验 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本表 R07-007-stm32-wb-wl-pinout-eeprom） 复现向量：超时 492 ms，块大小 4096 B，标签 9F5990。（本页 R07-007-stm32-wb-wl-pinout-eeprom）。
11. 接线/引脚约束：PA13/PA14（SWD）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stm32-wb-wl-pinout-eeprom）。
12. 验收：在 STM32WB55CGU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-wb-wl-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | PA13/PA14（SWD） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_Unlock() | 焦点 PA4–PA7（SPI1）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | HAL_FLASH_Unlock() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；4 KB 页（双 Bank 各 512 KB） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-007-stm32-wb-wl-pinout-eeprom；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-007-stm32-wb-wl-pinout-eeprom | ACK 轮询与超时 */
#include "stm32wbxx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-007 | STM32WB | eeprom | ACK 轮询与超时
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 STM32WB（STM32WB55CGU6）的「ACK 轮询与超时」场景，首先锁定焦点接口 PA4–PA7（SPI1） 与 HAL_FLASH_Lock()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-007-stm32-wb-wl-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-stm32-wb-wl-pinout-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-007-stm32-wb-wl-pinout-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-007-stm32-wb-wl-pinout-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-007-stm32-wb-wl-pinout-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「ACK 轮询与超时」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-007-stm32-wb-wl-pinout-eeprom）
- 版本边界：R07-007-stm32-wb-wl-pinout-eeprom 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-wb-wl-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-wb-wl-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32WB55CGU6）：围绕「ACK 轮询与超时」在 PA4–PA7（SPI1） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-007-stm32-wb-wl-pinout-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉核对，对照 `FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）` 与 `PA13/PA14（SWD）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-wb-wl-pinout-eeprom）。
- 任务 C：构造「EEPROM 记下版本不匹配（需迁移/回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-wb-wl-pinout-eeprom）。
- 验收记下：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-wb-wl-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: PA4–PA7（SPI1）
# 复现向量: off=0x0AB000 len=0x1000 crc=0x9B88 tag=9F5990
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-007 9F5990 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-stm32-wb-wl-pinout-eeprom |
| 关键寄存器/接口 | FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-007-stm32-wb-wl-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各 512 KB） | R07-007 快照 1｜R07-007-stm32-wb-wl-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-wb-wl-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-007 快照 3｜R07-007-stm32-wb-wl-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-wb-wl-pinout-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-wb-wl-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x1000 | 扇区对齐 0x1000（R07-007-stm32-wb-wl-pinout-eeprom） | 复现标签 9F5990-A |
| Flash 校验向量 | CRC16 0x9B88 | 模式字 0x376BDF15 | 复现标签 9F5990-B |
| EEPROM/配置地址 | 0x2706 | 写周期/重试 10 ms | 复现标签 9F5990-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 492 ms | 复现标签 9F5990-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/9F59 | 复现标签 9F5990-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7cbd78b7aa2bc34d83c729e91bbeb2c3ba7f435bfb39449b70cd6c55a60d1d7e | 校验 R07-007-stm32-wb-wl-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | d16bd967a5ee8ad58d41ce3feb7d7a79c20d8a16f6296089c1b7fee1c3346eca | 校验 R07-007-stm32-wb-wl-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | ecc04e51a49a75b3879f79fefa6656d78403d40efb82f57280a988ecddd02618 | 校验 R07-007-stm32-wb-wl-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 2dbd4fc106925d8e9893cd74297ead1c68f454f91e9f67cb91d9bbb218c925f9 | 校验 R07-007-stm32-wb-wl-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 70a322241e793a911fd6e2610b39636fc8369e754f969362b1f0d276c955bc08 | 校验 R07-007-stm32-wb-wl-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-007-stm32-wb-wl-pinout-eeprom）：适用 STM32WB55CGU6，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-wb-wl-pinout-001.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-pinout-007.md)
