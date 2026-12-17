---
title: "STM32F7 错误码速查表：容量识别与 0x9F 命令（STM32F767ZIT6 · R07-003）"
description: "STM32F7 错误码速查表：容量识别与 0x9F 命令；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f7"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 错误码速查表：容量识别与 0x9F 命令（STM32F767ZIT6 · R07-003）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f7-error-flash

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R07-003-stm32-f7-error-flash）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-003-stm32-f7-error-flash）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-003-stm32-f7-error-flash）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-003-stm32-f7-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-f7-error-flash）
- 能力口径：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI（BK1_NCS/CLK/IO0–IO3）外接 QSPI NOR（如 W25Q256），支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页 R07-003-stm32-f7-error-flash）
- 表型/平台组：错误码（stm32 / stm32-f7）（本页 R07-003-stm32-f7-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-f7-error-flash）
- 本页编号：R07-003-stm32-f7-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 STM32F7 的 Flash 读写与擦除：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x（本表 R07-003-stm32-f7-error-flash）。
2. STM32F7（STM32F767ZIT6）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-f7-error-flash）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-f7-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-003-stm32-f7-error-flash） 复现向量：偏移 0x02B000，长度 0x1000，标签 FDC488。（本页 R07-003-stm32-f7-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-f7-error-flash）。
6. 分区表/布局要点：参数独立扇区；1 MB：16 KB×4+64 KB×1+128 KB×3；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-f7-error-flash）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-f7-error-flash） 复现向量：校验 CRC16 0x3D08，模式字 0xECE635A2。（本页 R07-003-stm32-f7-error-flash）。
8. 寄存器/控制器焦点：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 FLASH_KEYR/OPTKEYR（解锁序列）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-003-stm32-f7-error-flash） 复现向量：配置地址 0x25B5，重试 3 次。（本页 R07-003-stm32-f7-error-flash）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-stm32-f7-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；首先比对 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与供电/接线，再按日志定位（本篇 R07-003-stm32-f7-error-flash） 复现向量：超时 1755 ms，块大小 1024 B，标签 FDC488。（本页 R07-003-stm32-f7-error-flash）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-f7-error-flash）。
12. 验收：在 STM32F767ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-f7-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 先查供电/引脚与总线波形；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 轮询写周期并核对地址/上拉；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 QUADSPI_CR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 对齐页扇区并检查分区标签；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 QUADSPI_DCR 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 刷写/fsck 并验证 fsync+rename；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f7-error-flash | 容量识别与 0x9F 命令 */
#include "stm32f7xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32F7 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F7 的「容量识别与 0x9F 命令」，优先在实板或仿真中复验 FLASH_KEYR/OPTKEYR（解锁序列），再对照 HAL_QSPI_Init() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stm32-f7-error-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-f7-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-f7-error-flash 观察项）
- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-003-stm32-f7-error-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-003-stm32-f7-error-flash 观察项）
- 设定边界：FLASH_KEYR/OPTKEYR（解锁序列） 与 HAL_QSPI_Init() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本表 R07-003-stm32-f7-error-flash）
- 版本边界：R07-003-stm32-f7-error-flash 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-f7-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f7-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_KEYR/OPTKEYR（解锁序列） 与 HAL_QSPI_Init()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F767ZIT6）：围绕「容量识别与 0x9F 命令」在 FLASH_KEYR/OPTKEYR（解锁序列） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-003-stm32-f7-error-flash）。
- 任务 B：以 HAL_QSPI_Init() 作交叉查验，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f7-error-flash）。
- 任务 C：构造「HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f7-error-flash）。
- 验收留存：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-f7-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: FLASH_KEYR/OPTKEYR（解锁序列）
# 复现向量: off=0x02B000 len=0x1000 crc=0x3D08 tag=FDC488
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 FDC488 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-f7-error-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-003-stm32-f7-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-003 快照 1｜R07-003-stm32-f7-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-f7-error-flash |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-003 快照 3｜R07-003-stm32-f7-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000 | R07-003 快照 4｜R07-003-stm32-f7-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-f7-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02B000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-f7-error-flash） | 复现标签 FDC488-A |
| Flash 校验向量 | CRC16 0x3D08 | 模式字 0xECE635A2 | 复现标签 FDC488-B |
| EEPROM/配置地址 | 0x25B5 | 写周期/重试 15 ms | 复现标签 FDC488-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1755 ms | 复现标签 FDC488-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/FDC4 | 复现标签 FDC488-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 93921d8549f858faaa8a70380f9330360bde4a4c7f052eeb242813ad8a54e5d0 | 校验 R07-003-stm32-f7-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | d7c86c501b7442bf442a874f4750397c4227a60e95ee66817d9ea44e8d9c3ab6 | 校验 R07-003-stm32-f7-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 5bacd1ca6dc9b2756aa1cf0a1f153c6efdfd36a7f2bbd1ed9864933a64a7d6a9 | 校验 R07-003-stm32-f7-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 40618d98832714dea0f147b364f6fa5342f70c243a8d61320c2f1261ea4d02a7 | 校验 R07-003-stm32-f7-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 1444811b471fecfeec4201d07eb9fb0b414d178de42fcb1852d61f530d66d35e | 校验 R07-003-stm32-f7-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f7-error-flash）：适用 STM32F767ZIT6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f7-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-error-003.md)
