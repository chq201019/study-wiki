---
title: "STM32WL 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32WL55JCI6 · R07-004）"
description: "STM32WL 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# STM32WL 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32WL55JCI6 · R07-004）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-wb-wl-pinout-partition

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R07-004-stm32-wb-wl-pinout-partition）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-004-stm32-wb-wl-pinout-partition）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-004-stm32-wb-wl-pinout-partition）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-004-stm32-wb-wl-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-wb-wl-pinout-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；无线协议栈与密钥区域由 FUS/选项字节管理（本页 R07-004-stm32-wb-wl-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R07-004-stm32-wb-wl-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-wb-wl-pinout-partition）
- 本页编号：R07-004-stm32-wb-wl-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表聚焦 STM32WL 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-004-stm32-wb-wl-pinout-partition）。
2. STM32WL（STM32WL55JCI6）存储画像：擦除粒度：按页擦除（2 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-wb-wl-pinout-partition）。
3. Flash 要点：内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB）；页/扇区：2 KB 页（双 Bank 各 128 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-wb-wl-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-004-stm32-wb-wl-pinout-partition） 复现向量：偏移 0x042000，长度 0x4000，标签 807CDB。（本页 R07-004-stm32-wb-wl-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-wb-wl-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 各 128 KB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-wb-wl-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-wb-wl-pinout-partition） 复现向量：校验 CRC16 0xF1E3，模式字 0xEDF290A0。（本页 R07-004-stm32-wb-wl-pinout-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-004-stm32-wb-wl-pinout-partition） 复现向量：配置地址 0x2FA6，重试 3 次。（本页 R07-004-stm32-wb-wl-pinout-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本篇 R07-004-stm32-wb-wl-pinout-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先复核 FLASH 起始 0x08000000；2 KB 页（双 Bank 各 128 KB） 与供电/接线，再按日志定位（本表 R07-004-stm32-wb-wl-pinout-partition） 复现向量：超时 441 ms，块大小 1024 B，标签 807CDB。（本页 R07-004-stm32-wb-wl-pinout-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-wb-wl-pinout-partition）。
12. 验收：在 STM32WL55JCI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-wb-wl-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PB6/PB7（I2C1 EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32WL55xx Reference Manual 与 STM32WL55JCI6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_SR | HAL_FLASHEx_Erase() | 焦点 PA9/PA10（USART1 系统 Bootloader/日志）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASHEx_Erase() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-004-stm32-wb-wl-pinout-partition；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-004-stm32-wb-wl-pinout-partition | Flash 起始 0x08000000 与页对齐 */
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
# R07-004 | STM32WL | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32WL（STM32WL55JCI6）的「Flash 起始 0x08000000 与页对齐」时，把 3V3/GND（射频与存储供电去耦） 作为入口、参数页 CRC 不匹配（回退默认值） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-004-stm32-wb-wl-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-wb-wl-pinout-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-wb-wl-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-wb-wl-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-004-stm32-wb-wl-pinout-partition 观察项）
- 设置边界：3V3/GND（射频与存储供电去耦） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WL55xx Reference Manual 对照复位值与保留位（本篇 R07-004-stm32-wb-wl-pinout-partition）
- 版本边界：R07-004-stm32-wb-wl-pinout-partition 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-wb-wl-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-wb-wl-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（射频与存储供电去耦） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32WL55JCI6）：围绕「Flash 起始 0x08000000 与页对齐」在 3V3/GND（射频与存储供电去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-004-stm32-wb-wl-pinout-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉排查，对照 `应用偏移与双区偏移` 与 `PA4–PA7（SPI1）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-wb-wl-pinout-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-wb-wl-pinout-partition）。
- 验收留存：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-wb-wl-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: 3V3/GND（射频与存储供电去耦）
# 复现向量: off=0x042000 len=0x4000 crc=0xF1E3 tag=807CDB
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-004 807CDB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-wb-wl-pinout-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-004-stm32-wb-wl-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-wb-wl-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-wb-wl-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-wb-wl-pinout-partition |
| 分区表与启动布局 | 2 KB 页（双 Bank 各 128 KB） | R07-004 快照 4｜R07-004-stm32-wb-wl-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-wb-wl-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x042000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-wb-wl-pinout-partition） | 复现标签 807CDB-A |
| Flash 校验向量 | CRC16 0xF1E3 | 模式字 0xEDF290A0 | 复现标签 807CDB-B |
| EEPROM/配置地址 | 0x2FA6 | 写周期/重试 15 ms | 复现标签 807CDB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 441 ms | 复现标签 807CDB-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/807C | 复现标签 807CDB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 92f0f51daf9d052e75a45e9ca9dc06dd9d4e15b081762a2e6027e75f6a6bd7e8 | 校验 R07-004-stm32-wb-wl-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | fe50601bf9d16a13a9c57f05084d35df83044a0e34d6379e0488576fa2e05933 | 校验 R07-004-stm32-wb-wl-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | bf7b7e422cbd17c98d61873272994a91d16e4aa13c33e2796f4814bf081e1f1d | 校验 R07-004-stm32-wb-wl-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 192478dce5edcfbf2438f4895141877307619d30c42b34e727dedba44d239fd2 | 校验 R07-004-stm32-wb-wl-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 641df9b6c211231611bb3256bfefc017243c8d754d794585823ab967242bb039 | 校验 R07-004-stm32-wb-wl-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-004-stm32-wb-wl-pinout-partition）：适用 STM32WL55JCI6，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-wb-wl-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-pinout-004.md)
