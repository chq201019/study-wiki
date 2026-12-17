---
title: "STM32WL API 对照速查表：FATFS 分区对齐（STM32WL55JCI6 · R07-004）"
description: "STM32WL API 对照速查表：FATFS 分区对齐；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# STM32WL API 对照速查表：FATFS 分区对齐（STM32WL55JCI6 · R07-004）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-wb-wl-api-partition

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R07-004-stm32-wb-wl-api-partition）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-004-stm32-wb-wl-api-partition）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-004-stm32-wb-wl-api-partition）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-004-stm32-wb-wl-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-stm32-wb-wl-api-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；无线协议栈与密钥区域由 FUS/选项字节管理（本页 R07-004-stm32-wb-wl-api-partition）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R07-004-stm32-wb-wl-api-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-wb-wl-api-partition）
- 本页编号：R07-004-stm32-wb-wl-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 STM32WL 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-004-stm32-wb-wl-api-partition）。
2. STM32WL（STM32WL55JCI6）存储画像：擦除粒度：按页擦除（2 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-wb-wl-api-partition）。
3. Flash 要点：内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB）；页/扇区：2 KB 页（双 Bank 各 128 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-wb-wl-api-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-004-stm32-wb-wl-api-partition） 复现向量：偏移 0x025000，长度 0x1000，标签 11F112。（本页 R07-004-stm32-wb-wl-api-partition）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-wb-wl-api-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-wb-wl-api-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-wb-wl-api-partition） 复现向量：校验 CRC16 0x839E，模式字 0xB6F35F96。（本页 R07-004-stm32-wb-wl-api-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本篇 R07-004-stm32-wb-wl-api-partition） 复现向量：配置地址 0x61FE，重试 5 次。（本页 R07-004-stm32-wb-wl-api-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `arm-none-eabi-size build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-stm32-wb-wl-api-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先比对 参数页/设置页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-004-stm32-wb-wl-api-partition） 复现向量：超时 545 ms，块大小 1024 B，标签 11F112。（本页 R07-004-stm32-wb-wl-api-partition）。
11. 接线/引脚约束：PA9/PA10（USART1 系统 Bootloader/日志）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-wb-wl-api-partition）。
12. 验收：在 STM32WL55JCI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-wb-wl-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `HAL_FLASHEx_Erase() 按分区擦除` | `应用偏移与双区偏移`（错误：应用偏移未对齐页/扇区（编程失败）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意解锁顺序、返回值与重试；焦点 PA9/PA10（USART1 系统 Bootloader/日志） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `HAL_FLASH_Program() 按分区写入` | `参数页/配置页（独立页或扇区）`（错误：Bootloader 与参数页重叠（擦除冲掉参数）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意解锁顺序、返回值与重试；焦点 射频引脚（按参考设计，勿作存储片选） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `按分区表计算 CRC32/SHA-256` | `FLASH 起始 0x08000000；2 KB 页（双 Bank 各 128 KB）`（错误：参数页 CRC 不匹配（回退默认值）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意解锁顺序、返回值与重试；焦点 3V3/GND（射频与存储供电去耦） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` | `分区边界（页/扇区对齐）`（错误：固件超出分区边界（链接脚本/分区表地址错）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意解锁顺序、返回值与重试；焦点 PA13/PA14（SWD） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `HAL_FLASHEx_Erase() 按分区擦除` | `应用偏移与双区偏移`（错误：应用偏移未对齐页/扇区（编程失败）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意解锁顺序、返回值与重试；焦点 PA4–PA7（SPI1） |

## 命令 / 代码片段

```c
/* R07-004-stm32-wb-wl-api-partition | FATFS 分区对齐 */
#include "stm32wlxx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

```bash
# R07-004 | STM32WL | partition | FATFS 分区对齐
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32WL（STM32WL55JCI6）的「FATFS 分区对齐」前，首先读清 应用偏移与双区偏移 与 Bootloader 与参数页重叠（擦除冲掉参数） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-stm32-wb-wl-api-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-wb-wl-api-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-004-stm32-wb-wl-api-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-wb-wl-api-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-wb-wl-api-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 应用偏移与双区偏移 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-004-stm32-wb-wl-api-partition）
- 版本边界：R07-004-stm32-wb-wl-api-partition 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-wb-wl-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-wb-wl-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用偏移与双区偏移 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32WL55JCI6）：围绕「FATFS 分区对齐」在 应用偏移与双区偏移 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x08000000；2 KB 页（双 Bank 各 128 KB）`（R07-004-stm32-wb-wl-api-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PB6/PB7（I2C1 EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-wb-wl-api-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-wb-wl-api-partition）。
- 验收留存：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-wb-wl-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: 应用偏移与双区偏移
# 复现向量: off=0x025000 len=0x1000 crc=0x839E tag=11F112
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 11F112 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-stm32-wb-wl-api-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-004-stm32-wb-wl-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-wb-wl-api-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-wb-wl-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-wb-wl-api-partition |
| 分区表与启动布局 | 2 KB 页（双 Bank 各 128 KB） | R07-004 快照 4｜R07-004-stm32-wb-wl-api-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-wb-wl-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-004-stm32-wb-wl-api-partition） | 复现标签 11F112-A |
| Flash 校验向量 | CRC16 0x839E | 模式字 0xB6F35F96 | 复现标签 11F112-B |
| EEPROM/配置地址 | 0x61FE | 写周期/重试 25 ms | 复现标签 11F112-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 545 ms | 复现标签 11F112-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/11F1 | 复现标签 11F112-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e201e53c423d528079d1650132ac405e219f860480be8d35b472fc92347ceb6e | 校验 R07-004-stm32-wb-wl-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 26a3ae2f45a2c6fdcc39db6804266b285beebc8e798d01837e6b04e3d51198ca | 校验 R07-004-stm32-wb-wl-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | c9d6d18e88b43c6afb9b05470ee57d67f0bd90f39ed2737d5c8899d26c214ce1 | 校验 R07-004-stm32-wb-wl-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | fdd2c53b062ae9d94bf678d589921b4d8309c0f1aafeea6a08cc9a0b40b122fa | 校验 R07-004-stm32-wb-wl-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | e57f241e73fab625a70602cb5216a7a613254600555e81b4199a57eabc33f1a7 | 校验 R07-004-stm32-wb-wl-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-004-stm32-wb-wl-api-partition）：适用 STM32WL55JCI6，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-wb-wl-api-001.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-api-004.md)
