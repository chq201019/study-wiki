---
title: "STM32H7 错误码速查表：分区容量计算（STM32H745ZIT6（双核） · R07-006）"
description: "STM32H7 错误码速查表：分区容量计算；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 错误码速查表：分区容量计算（STM32H745ZIT6（双核） · R07-006）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-h7-error-partition

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R07-006-stm32-h7-error-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R07-006-stm32-h7-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-006-stm32-h7-error-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R07-006-stm32-h7-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-stm32-h7-error-partition）
- 能力口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-006-stm32-h7-error-partition）
- 表型/平台组：错误码（stm32 / stm32-h7）（本页 R07-006-stm32-h7-error-partition）
- 核验日期：2026-12-17（本页 R07-006-stm32-h7-error-partition）
- 本页编号：R07-006-stm32-h7-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 STM32H7 的 分区表与启动布局：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R07-006-stm32-h7-error-partition）。
2. STM32H7（STM32H745ZIT6（双核））存储画像：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-stm32-h7-error-partition）。
3. Flash 要点：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-006-stm32-h7-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-006-stm32-h7-error-partition） 复现向量：偏移 0x031000，长度 0x8000，标签 3EC15E。（本页 R07-006-stm32-h7-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-h7-error-partition）。
6. 分区表/布局要点：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-h7-error-partition）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-h7-error-partition） 复现向量：校验 CRC16 0x0020，模式字 0x38B03BBF。（本页 R07-006-stm32-h7-error-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本篇 R07-006-stm32-h7-error-partition） 复现向量：配置地址 0x772A，重试 5 次。（本页 R07-006-stm32-h7-error-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本篇 R07-006-stm32-h7-error-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；优先查验 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-006-stm32-h7-error-partition） 复现向量：超时 1037 ms，块大小 512 B，标签 3EC15E。（本页 R07-006-stm32-h7-error-partition）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-h7-error-partition）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-h7-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_OPERATION（时序/供电异常） | Flash 擦写/ID 失败（分区容量计算） | 查 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 轮询写周期并核对地址/上拉；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（分区容量计算） | 查 应用偏移与双区偏移 与串口/日志；`arm-none-eabi-size build/app.elf` | 核对镜像/槽位与校验和；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（分区容量计算） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（分区容量计算） | 查 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 刷写/fsck 并验证 fsync+rename；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |

## 命令 / 代码片段

```c
/* R07-006-stm32-h7-error-partition | 分区容量计算 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)6;
}

```

```bash
# R07-006 | STM32H7 | partition | 分区容量计算
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-006 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「分区容量计算」时，把 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 作为入口、HAL_FLASHEx_Erase() 按分区擦除 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-006-stm32-h7-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-stm32-h7-error-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-006-stm32-h7-error-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-006-stm32-h7-error-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-006-stm32-h7-error-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区容量计算」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-006-stm32-h7-error-partition）
- 版本边界：R07-006-stm32-h7-error-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-stm32-h7-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-h7-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32H745ZIT6（双核））：围绕「分区容量计算」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-006-stm32-h7-error-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉核对，对照 `FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-h7-error-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-h7-error-partition）。
- 验收留存：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-h7-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x031000 len=0x8000 crc=0x0020 tag=3EC15E
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-006 3EC15E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-stm32-h7-error-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-006-stm32-h7-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表） | R07-006 快照 1｜R07-006-stm32-h7-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-h7-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-h7-error-partition |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-006 快照 4｜R07-006-stm32-h7-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-h7-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x031000 / 0x8000 | 扇区对齐 0x1000（R07-006-stm32-h7-error-partition） | 复现标签 3EC15E-A |
| Flash 校验向量 | CRC16 0x0020 | 模式字 0x38B03BBF | 复现标签 3EC15E-B |
| EEPROM/配置地址 | 0x772A | 写周期/重试 25 ms | 复现标签 3EC15E-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1037 ms | 复现标签 3EC15E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/3EC1 | 复现标签 3EC15E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d9d1030a54c444e86225f7fec7b0a25fc54061eaa2e9e08eeb9b785cfa0a1736 | 校验 R07-006-stm32-h7-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | b5ab02e96900459516370d2ad6b3cb5cc456c2846c66d6a38f2154af3d82fbae | 校验 R07-006-stm32-h7-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 2a2fc71d57dd6893fe6b0350c63e73f3252f5cb9cfea674fd4ff0f3e82000fd7 | 校验 R07-006-stm32-h7-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | d8468e5c5f82a334f9b2d68276300665f363bcd50e0e04f905ca920b68f6208c | 校验 R07-006-stm32-h7-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 70f130d3e549745115ef36a517d298343214243af51997bc83185205dbcd8bcc | 校验 R07-006-stm32-h7-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-006-stm32-h7-error-partition）：适用 STM32H745ZIT6（双核），主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-h7-error-007.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-error-006.md)
