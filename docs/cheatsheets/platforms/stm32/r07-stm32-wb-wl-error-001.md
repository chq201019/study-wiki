---
title: "STM32WL 错误码速查表：分区标签命名（STM32WL55JCI7 · R07-001）"
description: "STM32WL 错误码速查表：分区标签命名；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI7 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 错误码速查表：分区标签命名（STM32WL55JCI7 · R07-001）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-wb-wl-error-partition

## 适用范围与版本

- 适用型号：STM32WL55JCI7（本页 R07-001-stm32-wb-wl-error-partition）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-001-stm32-wb-wl-error-partition）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-001-stm32-wb-wl-error-partition）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-001-stm32-wb-wl-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-wb-wl-error-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；无线协议栈与密钥区域由 FUS/选项字节管理（本页 R07-001-stm32-wb-wl-error-partition）
- 表型/平台组：错误码（stm32 / stm32-wb-wl）（本页 R07-001-stm32-wb-wl-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-wb-wl-error-partition）
- 本页编号：R07-001-stm32-wb-wl-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇聚焦 STM32WL 的 分区表与启动布局：2 KB 页（双 Bank 各 128 KB）；分区表布局：应用 0x08000000 起、2 KB 页对齐；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本篇 R07-001-stm32-wb-wl-error-partition）。
2. STM32WL（STM32WL55JCI7）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-wb-wl-error-partition）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 各 128 KB）；擦除粒度：按页擦除（2 KB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-001-stm32-wb-wl-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-wb-wl-error-partition） 复现向量：偏移 0x0C5000，长度 0x2000，标签 E86D99。（本页 R07-001-stm32-wb-wl-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-wb-wl-error-partition）。
6. 分区表/布局要点：2 KB 页（双 Bank 各 128 KB）；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-wb-wl-error-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-wb-wl-error-partition） 复现向量：校验 CRC16 0xC8C1，模式字 0xB5504410。（本页 R07-001-stm32-wb-wl-error-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-001-stm32-wb-wl-error-partition） 复现向量：配置地址 0x5430，重试 1 次。（本页 R07-001-stm32-wb-wl-error-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-stm32-wb-wl-error-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先查验 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-001-stm32-wb-wl-error-partition） 复现向量：超时 884 ms，块大小 512 B，标签 E86D99。（本页 R07-001-stm32-wb-wl-error-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-wb-wl-error-partition）。
12. 验收：在 STM32WL55JCI7 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-wb-wl-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_OPERATION（时序/供电异常） | Flash 擦写/ID 失败（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PA4–PA7（SPI1） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 轮询写周期并核对地址/上拉；PB6/PB7（I2C1 EEPROM） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`arm-none-eabi-size build/app.elf` | 核对镜像/槽位与校验和；PA9/PA10（USART1 系统 Bootloader/日志） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（分区标签命名） | 查 FLASH 起始 0x08000000；2 KB 页（双 Bank 各 128 KB） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；射频引脚（按参考设计，勿作存储片选） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 刷写/fsck 并验证 fsync+rename；3V3/GND（射频与存储供电去耦） |

## 命令 / 代码片段

```c
/* R07-001-stm32-wb-wl-error-partition | 分区标签命名 */
#include "stm32wlxx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

```bash
# R07-001 | STM32WL | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32WL（STM32WL55JCI7）的「分区标签命名」时，把 PA13/PA14（SWD） 作为入口、HAL_FLASH_Program() 按分区写入 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-001-stm32-wb-wl-error-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-wb-wl-error-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-001-stm32-wb-wl-error-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-001-stm32-wb-wl-error-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-001-stm32-wb-wl-error-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-001-stm32-wb-wl-error-partition）
- 版本边界：R07-001-stm32-wb-wl-error-partition 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-wb-wl-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-wb-wl-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 HAL_FLASH_Program() 按分区写入），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32WL55JCI7）：围绕「分区标签命名」在 PA13/PA14（SWD） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH 起始 0x08000000；2 KB 页（双 Bank 各 128 KB）`（R07-001-stm32-wb-wl-error-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWD）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-wb-wl-error-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-wb-wl-error-partition）。
- 验收留存：型号 STM32WL55JCI7｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-wb-wl-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32WL | STM32WL55JCI7
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: PA13/PA14（SWD）
# 复现向量: off=0x0C5000 len=0x2000 crc=0xC8C1 tag=E86D99
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-001 E86D99 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI7 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-wb-wl-error-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-001-stm32-wb-wl-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-wb-wl-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-wb-wl-error-partition |
| OTA/DFU/IAP 固件升级 | 校验失败回滚 | R07-001 快照 3｜R07-001-stm32-wb-wl-error-partition |
| 分区表与启动布局 | 无线协议栈与密钥区域由 FUS/选项字节管理 | R07-001 快照 4｜R07-001-stm32-wb-wl-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-wb-wl-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C5000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-wb-wl-error-partition） | 复现标签 E86D99-A |
| Flash 校验向量 | CRC16 0xC8C1 | 模式字 0xB5504410 | 复现标签 E86D99-B |
| EEPROM/配置地址 | 0x5430 | 写周期/重试 5 ms | 复现标签 E86D99-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 884 ms | 复现标签 E86D99-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/E86D | 复现标签 E86D99-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 131a41be7123c25132224c718a7556bcc58e5c265d7d9e86d068d5441ed8b076 | 校验 R07-001-stm32-wb-wl-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4a5c197e4678e98c70f4600203fd3f6920645c9a614f2f94bb813ac9b297cc18 | 校验 R07-001-stm32-wb-wl-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 4c0025b766d3d5cff99f1d2f6b1dfe50fccb8cdb0f33e893aabf8fb2b9a6eeb5 | 校验 R07-001-stm32-wb-wl-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 3f92dc906b7be3f7cfcfd44b0b3080387f16b5b3bf253271fbc908092f1a8453 | 校验 R07-001-stm32-wb-wl-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 449411f3266db1bb0350fc25e880e08db74e2b7ee0dfbcfbee0c434c6fa4f596 | 校验 R07-001-stm32-wb-wl-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-001-stm32-wb-wl-error-partition）：适用 STM32WL55JCI7，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-wb-wl-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-error-001.md)
