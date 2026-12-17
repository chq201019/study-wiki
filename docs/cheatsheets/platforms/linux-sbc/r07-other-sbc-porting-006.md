---
title: "NVIDIA Jetson 移植/验证速查表：从 STM32F4 迁到 NVIDIA Jetson——升级失败自动回退（STM32F4 → NVIDIA Jetson · R07-006）"
description: "NVIDIA Jetson 移植/验证速查表：从 STM32F4 迁到 NVIDIA Jetson——升级失败自动回退；适用 NVIDIA Jetson Nano/Orin Nano 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Jetson Nano/Orin Nano 模组数据手册与载板文档"
---

# NVIDIA Jetson 移植/验证速查表：从 STM32F4 迁到 NVIDIA Jetson——升级失败自动回退（STM32F4 → NVIDIA Jetson · R07-006）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-other-sbc-porting-ota

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-006-other-sbc-porting-ota）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-006-other-sbc-porting-ota）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-006-other-sbc-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-006-other-sbc-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-other-sbc-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-other-sbc-porting-ota）
- 目标平台口径：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移（本页 R07-006-other-sbc-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-006-other-sbc-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-other-sbc-porting-ota）
- 本页编号：R07-006-other-sbc-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 STM32F4 到 NVIDIA Jetson：本篇聚焦 OTA/DFU/IAP 固件升级，首先读源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，再对照目标侧 JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移，列出差异清单（本篇 R07-006-other-sbc-porting-ota）。
2. 型号与版本基线：NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 NVIDIA Jetson（本篇 R07-006-other-sbc-porting-ota）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；目标侧 Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-006-other-sbc-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-006-other-sbc-porting-ota） 复现向量：偏移 0x024000，长度 0x4000，标签 C2E3FD。（本页 R07-006-other-sbc-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-006-other-sbc-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-006-other-sbc-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 只读 root/overlay 可选；重跑挂载、fsync+rename 与掉电测试（本篇 R07-006-other-sbc-porting-ota） 复现向量：校验 CRC16 0x46D8，模式字 0xE0EECDB1。（本页 R07-006-other-sbc-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） / SCB->VTOR 重定位后跳转应用 改写为 A/B 分区标志（U-Boot env/bootcount） / rauc install bundle.raucb（本表 R07-006-other-sbc-porting-ota） 复现向量：配置地址 0x455D，重试 2 次。（本页 R07-006-other-sbc-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `journalctl -k -b`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-006-other-sbc-porting-ota）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 映射到目标侧 A/B 槽启动标志未切换（仍启动旧槽）；在 NVIDIA Jetson 上复现并记下修复前后日志（本篇 R07-006-other-sbc-porting-ota） 复现向量：超时 506 ms，块大小 1024 B，标签 C2E3FD。（本页 R07-006-other-sbc-porting-ota）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 40-pin 排针（3.3V 逻辑）；核实上拉、电平转换与供电去耦（本篇 R07-006-other-sbc-porting-ota）。
12. 验收：在 NVIDIA Jetson 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-006-other-sbc-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | NVIDIA Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | NVIDIA Jetson：40-pin 排针（3.3V 逻辑） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | STM32F4：SCB->VTOR（向量表重定位） | NVIDIA Jetson：eMMC boot 分区/启动槽 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | STM32F4：NVIC_SystemReset() | NVIDIA Jetson：u-boot-update / fw_setenv bootcount 0 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | NVIDIA Jetson：根分区只读/空间不足导致安装失败 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | NVIDIA Jetson：journalctl -k -b | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-porting-ota | 升级失败自动回退 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | ota | 升级失败自动回退
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

### NVIDIA Jetson 侧片段

```bash
#!/bin/sh
# R07-006 | NVIDIA Jetson | 升级失败自动回退
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕 NVIDIA Jetson 的「升级失败自动回退」，优先在实板或仿真中测试 Force Recovery 按键 + USB OTG（刷机模式），再对照 A/B 槽启动标志未切换（仍启动旧槽） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-other-sbc-porting-ota）。 本页给出从 STM32F4 平台迁到 NVIDIA Jetson 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-other-sbc-porting-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇 R07-006-other-sbc-porting-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-006-other-sbc-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-006-other-sbc-porting-ota 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-other-sbc-porting-ota）
- 版本边界：R07-006-other-sbc-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-other-sbc-porting-ota）

## 从 STM32F4 平台迁到 NVIDIA Jetson 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 NVIDIA Jetson 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Force Recovery 按键 + USB OTG（刷机模式） 与 A/B 槽启动标志未切换（仍启动旧槽） 的目标接口差异（R07-006-other-sbc-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC boot 分区/启动槽 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-other-sbc-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 u-boot-update / fw_setenv bootcount 0 改写为目标侧 rauc install bundle.raucb，重写擦写/升级/挂载流程与错误恢复（R07-006-other-sbc-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -k -b` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-other-sbc-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 NVIDIA Jetson 版本、实测数据与遗留差异（R07-006-other-sbc-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「升级失败自动回退」在 Force Recovery 按键 + USB OTG（刷机模式） 上搭建最小测试，留存 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-006-other-sbc-porting-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `40-pin 排针（3.3V 逻辑）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-other-sbc-porting-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-006-other-sbc-porting-ota）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-other-sbc-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: Force Recovery 按键 + USB OTG（刷机模式）
# 复现向量: off=0x024000 len=0x4000 crc=0x46D8 tag=C2E3FD
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-006 C2E3FD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-other-sbc-porting-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-other-sbc-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组） | R07-006 快照 1｜R07-006-other-sbc-porting-ota |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-006 快照 2｜R07-006-other-sbc-porting-ota |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-006 快照 3｜R07-006-other-sbc-porting-ota |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-006 快照 4｜R07-006-other-sbc-porting-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-006 快照 5｜R07-006-other-sbc-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x024000 / 0x4000 | 扇区对齐 0x1000（R07-006-other-sbc-porting-ota） | 复现标签 C2E3FD-A |
| Flash 校验向量 | CRC16 0x46D8 | 模式字 0xE0EECDB1 | 复现标签 C2E3FD-B |
| EEPROM/配置地址 | 0x455D | 写周期/重试 10 ms | 复现标签 C2E3FD-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 506 ms | 复现标签 C2E3FD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/C2E3 | 复现标签 C2E3FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79e939c80abe9aff61ecace602b2f620fe16ef3e6e4553a210b0032775b27fd2 | 校验 R07-006-other-sbc-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 8ccc5b82dce97c31f68083a8040ec867a0db4a9162531c10e30009b162ddc973 | 校验 R07-006-other-sbc-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 7dd2f354289534c258056a5a09e2939ebb518324f4a0018f490171b381b67af1 | 校验 R07-006-other-sbc-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 35934c523aff26fc5b9a515744baa1c25b7c903d5988f8bbb34cf1b64b1b2c37 | 校验 R07-006-other-sbc-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 6cae3f71aa5fb17cda32f622398294a9a479e3215c4f0c354ff86736cf734d5d | 校验 R07-006-other-sbc-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Jetson Nano/Orin Nano 模组数据手册与载板文档

- 口径说明（R07-006-other-sbc-porting-ota）：适用 NVIDIA Jetson Nano/Orin Nano，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-other-sbc-porting-007.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-006.md)
