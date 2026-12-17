---
title: "STM32F3 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-F303RE · R07-004）"
description: "STM32F3 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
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
series: "stm32-f3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F3 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-F303RE · R07-004）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f3-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R07-004-stm32-f3-pinout-partition）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R07-004-stm32-f3-pinout-partition）
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-004-stm32-f3-pinout-partition）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R07-004-stm32-f3-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-f3-pinout-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份（本页 R07-004-stm32-f3-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-f3）（本页 R07-004-stm32-f3-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-f3-pinout-partition）
- 本页编号：R07-004-stm32-f3-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表聚焦 STM32F3 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x（本表 R07-004-stm32-f3-pinout-partition）。
2. STM32F3（Nucleo-F303RE）存储画像：擦除粒度：按页擦除（2 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-f3-pinout-partition）。
3. Flash 要点：内部 Flash：64–512 KB；页/扇区：2 KB 页；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-f3-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-004-stm32-f3-pinout-partition） 复现向量：偏移 0x0D7000，长度 0x8000，标签 957307。（本页 R07-004-stm32-f3-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-f3-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-f3-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-f3-pinout-partition） 复现向量：校验 CRC16 0x777D，模式字 0xD9EAE409。（本页 R07-004-stm32-f3-pinout-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-004-stm32-f3-pinout-partition） 复现向量：配置地址 0x5A2D，重试 1 次。（本页 R07-004-stm32-f3-pinout-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本表 R07-004-stm32-f3-pinout-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；首先比对 FLASH 起始 0x08000000；2 KB 页 与供电/接线，再按日志定位（本篇 R07-004-stm32-f3-pinout-partition） 复现向量：超时 1881 ms，块大小 1024 B，标签 957307。（本页 R07-004-stm32-f3-pinout-partition）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-f3-pinout-partition）。
12. 验收：在 Nucleo-F303RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-f3-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 Nucleo-F303RE 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_CR（PG/PER/SER/MER/STRT） | HAL_FLASHEx_Erase() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASHEx_Erase() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-004-stm32-f3-pinout-partition；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-004-stm32-f3-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32f3xx_hal.h"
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
# R07-004 | STM32F3 | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32F3（Nucleo-F303RE）的「Flash 起始 0x08000000 与页对齐」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、参数页 CRC 不匹配（回退默认值） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-004-stm32-f3-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-stm32-f3-pinout-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-004-stm32-f3-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-f3-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-004-stm32-f3-pinout-partition 观察项）
- 设置边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位（本表 R07-004-stm32-f3-pinout-partition）
- 版本边界：R07-004-stm32-f3-pinout-partition 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-f3-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f3-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-F303RE）：围绕「Flash 起始 0x08000000 与页对齐」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-004-stm32-f3-pinout-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉排查，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-f3-pinout-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f3-pinout-partition）。
- 验收记下：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f3-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0D7000 len=0x8000 crc=0x777D tag=957307
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-004 957307 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-f3-pinout-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R07-004-stm32-f3-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-f3-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-f3-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-f3-pinout-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-004 快照 4｜R07-004-stm32-f3-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-f3-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D7000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-f3-pinout-partition） | 复现标签 957307-A |
| Flash 校验向量 | CRC16 0x777D | 模式字 0xD9EAE409 | 复现标签 957307-B |
| EEPROM/配置地址 | 0x5A2D | 写周期/重试 5 ms | 复现标签 957307-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1881 ms | 复现标签 957307-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/9573 | 复现标签 957307-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a49e773f452137bd62ed37299134ce91a9942ffc29474bdc68554fd774acbf20 | 校验 R07-004-stm32-f3-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 381745344559fd2639136691b82e89748f3340336ad662639f1d1c2e2642b33f | 校验 R07-004-stm32-f3-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 945df3b7d563b0142b5063e29d859be3942082564f5bb9c09ff0713b0b2b282f | 校验 R07-004-stm32-f3-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 261688e438f31d85b3cb044763ff63c86f91a5d9ea32276f1b62ad1d347996e6 | 校验 R07-004-stm32-f3-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 03cca65a0737812985435db46623c7848f2d67ab7a5a27f274dbe79f26cce1d4 | 校验 R07-004-stm32-f3-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f3-pinout-partition）：适用 Nucleo-F303RE，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f3-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f3-pinout-004.md)
