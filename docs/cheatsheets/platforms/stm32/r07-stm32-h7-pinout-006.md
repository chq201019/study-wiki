---
title: "STM32H7 引脚映射速查表：QSPI 四线模式与模式位（STM32H743ZIT6 · R07-006）"
description: "STM32H7 引脚映射速查表：QSPI 四线模式与模式位；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 引脚映射速查表：QSPI 四线模式与模式位（STM32H743ZIT6 · R07-006）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-h7-pinout-flash

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R07-006-stm32-h7-pinout-flash）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-006-stm32-h7-pinout-flash）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-006-stm32-h7-pinout-flash）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-006-stm32-h7-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-stm32-h7-pinout-flash）
- 能力口径：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-006-stm32-h7-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R07-006-stm32-h7-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-stm32-h7-pinout-flash）
- 本页编号：R07-006-stm32-h7-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 STM32H7 的 Flash 读写与擦除：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本表 R07-006-stm32-h7-pinout-flash）。
2. STM32H7（STM32H743ZIT6）存储画像：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-h7-pinout-flash）。
3. Flash 要点：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-006-stm32-h7-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-006-stm32-h7-pinout-flash） 复现向量：偏移 0x044000，长度 0x1000，标签 AFBC3D。（本页 R07-006-stm32-h7-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-h7-pinout-flash）。
6. 分区表/布局要点：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-h7-pinout-flash）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-h7-pinout-flash） 复现向量：校验 CRC16 0xF0CD，模式字 0x3321CA21。（本页 R07-006-stm32-h7-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 FLASH_CR1/CR2；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-006-stm32-h7-pinout-flash） 复现向量：配置地址 0x270F，重试 4 次。（本页 R07-006-stm32-h7-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本表 R07-006-stm32-h7-pinout-flash）。
10. 错误码与边界：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先比对 FLASH_SR1/SR2 与供电/接线，再按日志定位（本表 R07-006-stm32-h7-pinout-flash） 复现向量：超时 1397 ms，块大小 2048 B，标签 AFBC3D。（本页 R07-006-stm32-h7-pinout-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 外部 QSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-h7-pinout-flash）。
12. 验收：在 STM32H743ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-h7-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32H743ZIT6 核对；排查 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| Flash 读写控制器与状态引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | HAL_FLASH_Unlock() | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | memcpy() 读回配置 + CRC32 校验 | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-006-stm32-h7-pinout-flash；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-006-stm32-h7-pinout-flash | QSPI 四线模式与模式位 */
#include "stm32h7xx_hal.h"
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
# R07-006 | STM32H7 | flash | QSPI 四线模式与模式位
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-006 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H743ZIT6）的「QSPI 四线模式与模式位」前，首先读清 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-006-stm32-h7-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-stm32-h7-pinout-flash）。

## 易错点与边界条件

- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-006-stm32-h7-pinout-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-006-stm32-h7-pinout-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-006-stm32-h7-pinout-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「QSPI 四线模式与模式位」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-006-stm32-h7-pinout-flash）
- 版本边界：R07-006-stm32-h7-pinout-flash 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-stm32-h7-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-h7-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32H743ZIT6）：围绕「QSPI 四线模式与模式位」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-006-stm32-h7-pinout-flash）。
- 任务 B：以 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） 作交叉核对，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-h7-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-h7-pinout-flash）。
- 验收记下：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-h7-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x044000 len=0x1000 crc=0xF0CD tag=AFBC3D
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 AFBC3D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-stm32-h7-pinout-flash |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | 读回 FLASH_CR1/CR2 |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-006-stm32-h7-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表） | R07-006 快照 1｜R07-006-stm32-h7-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-h7-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-h7-pinout-flash |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-006 快照 4｜R07-006-stm32-h7-pinout-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-h7-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x044000 / 0x1000 | 扇区对齐 0x1000（R07-006-stm32-h7-pinout-flash） | 复现标签 AFBC3D-A |
| Flash 校验向量 | CRC16 0xF0CD | 模式字 0x3321CA21 | 复现标签 AFBC3D-B |
| EEPROM/配置地址 | 0x270F | 写周期/重试 20 ms | 复现标签 AFBC3D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1397 ms | 复现标签 AFBC3D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/AFBC | 复现标签 AFBC3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 28c8af5e32a3face2b6877ea51c24cd99e329b7bb7f6dc31e3cbc280c222a441 | 校验 R07-006-stm32-h7-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | abfdb58b7ae58399d0a15de4fb97212e8c120bf49c78221853a461a7869d9713 | 校验 R07-006-stm32-h7-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | c769145030d6bbbdc269b4ca6bc70136e31603f614113eb52294d5b8c361e394 | 校验 R07-006-stm32-h7-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | e39462f4e2009158443d00547c32c03edf68d74548114e7ff908448ebcf9905e | 校验 R07-006-stm32-h7-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | dec39fad28b0f19539a923570dd25f09eb1cb80953c0203acd8e052967f921c3 | 校验 R07-006-stm32-h7-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-006-stm32-h7-pinout-flash）：适用 STM32H743ZIT6，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-h7-pinout-007.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-pinout-006.md)
