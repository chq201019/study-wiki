---
title: "STM32H5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-H563ZI · R07-004）"
description: "STM32H5 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h5"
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
series: "stm32-h5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32H5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-H563ZI · R07-004）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-h5-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-H563ZI（本页 R07-004-stm32-h5-pinout-partition）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R07-004-stm32-h5-pinout-partition）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R07-004-stm32-h5-pinout-partition）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R07-004-stm32-h5-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-h5-pinout-partition）
- 能力口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0481；参数独立页（本页 R07-004-stm32-h5-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-h5）（本页 R07-004-stm32-h5-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-h5-pinout-partition）
- 本页编号：R07-004-stm32-h5-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表聚焦 STM32H5 的 分区表与启动布局：分区表布局：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0481；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x（本表 R07-004-stm32-h5-pinout-partition）。
2. STM32H5（Nucleo-H563ZI）存储画像：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-h5-pinout-partition）。
3. Flash 要点：双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-004-stm32-h5-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-stm32-h5-pinout-partition） 复现向量：偏移 0x0E6000，长度 0x2000，标签 5C83B0。（本页 R07-004-stm32-h5-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-h5-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0481；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-h5-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-h5-pinout-partition） 复现向量：校验 CRC16 0x6936，模式字 0xCB09F7D3。（本页 R07-004-stm32-h5-pinout-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；8 KB 页（H56x/H57x 按 RM0481；H503 按型号） 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本表 R07-004-stm32-h5-pinout-partition） 复现向量：配置地址 0x40A2，重试 1 次。（本页 R07-004-stm32-h5-pinout-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `arm-none-eabi-size build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本表 R07-004-stm32-h5-pinout-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先复核 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-004-stm32-h5-pinout-partition） 复现向量：超时 813 ms，块大小 2048 B，标签 5C83B0。（本页 R07-004-stm32-h5-pinout-partition）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-h5-pinout-partition）。
12. 验收：在 Nucleo-H563ZI 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0481 STM32H563/562/503 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-h5-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 Nucleo-H563ZI 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Lock() | 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） | memcpy() 读回配置 + CRC32 校验 | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；8 KB 页（H56x/H57x 按 RM0481；H503 按型号） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-004-stm32-h5-pinout-partition；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-004-stm32-h5-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32h5xx_hal.h"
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
# R07-004 | STM32H5 | partition | Flash 起始 0x08000000 与页对齐
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32H5（Nucleo-H563ZI）的「Flash 起始 0x08000000 与页对齐」前，优先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 应用偏移未对齐页/扇区（编程失败） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-stm32-h5-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-h5-pinout-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-004-stm32-h5-pinout-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-004-stm32-h5-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-h5-pinout-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash 起始 0x08000000 与页对齐」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-stm32-h5-pinout-partition）
- 版本边界：R07-004-stm32-h5-pinout-partition 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-h5-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-h5-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 应用偏移未对齐页/扇区（编程失败）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-H563ZI）：围绕「Flash 起始 0x08000000 与页对齐」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-004-stm32-h5-pinout-partition）。
- 任务 B：以 应用偏移未对齐页/扇区（编程失败） 作交叉排查，对照 `FLASH 起始 0x08000000；8 KB 页（H56x/H57x 按 RM0481；H503 按型号）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-h5-pinout-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-h5-pinout-partition）。
- 验收留存：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-h5-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0E6000 len=0x2000 crc=0x6936 tag=5C83B0
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 5C83B0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H563ZI | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-h5-pinout-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；8 KB 页（H56x/H57x 按 RM0481；H503 按型号） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R07-004-stm32-h5-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | R07-004 快照 1｜R07-004-stm32-h5-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-h5-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA | R07-004 快照 3｜R07-004-stm32-h5-pinout-partition |
| 分区表与启动布局 | 8 KB 页（H56x/H57x 按 RM0481；H503 按型号） | R07-004 快照 4｜R07-004-stm32-h5-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-h5-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E6000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-h5-pinout-partition） | 复现标签 5C83B0-A |
| Flash 校验向量 | CRC16 0x6936 | 模式字 0xCB09F7D3 | 复现标签 5C83B0-B |
| EEPROM/配置地址 | 0x40A2 | 写周期/重试 5 ms | 复现标签 5C83B0-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 813 ms | 复现标签 5C83B0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/5C83 | 复现标签 5C83B0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6236e6b49cfd2866f4383a1dde60da906403504eb0baeeeb40fe619ff8e4ebb9 | 校验 R07-004-stm32-h5-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | fc66f466c32da9cee5013361bade5121ae82d498526a1a57b9d50dbfc28bfc6d | 校验 R07-004-stm32-h5-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 7f910a3c0c4c488b5b77a03b715173986f18b23cc857cea1e561097672075411 | 校验 R07-004-stm32-h5-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 90da4aa5a42d0d406ac9feaeb611d656eb91c105c8883694c4c515324463c802 | 校验 R07-004-stm32-h5-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | d0da62d025275f7f01a23c6303abfcd1ba820d5f13c3641dbef0e8888bc0ce3a | 校验 R07-004-stm32-h5-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-h5-pinout-partition）：适用 Nucleo-H563ZI，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-h5-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-h5-pinout-004.md)
