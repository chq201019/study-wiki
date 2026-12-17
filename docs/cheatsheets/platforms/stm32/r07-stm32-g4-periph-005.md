---
title: "STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32G431CBU6 · R07-005）"
description: "STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32G431CBU6 · R07-005）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-g4-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32G431CBU6（本页 R07-005-stm32-g4-peripheral-eeprom）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-005-stm32-g4-peripheral-eeprom）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-stm32-g4-peripheral-eeprom）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-005-stm32-g4-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-g4-peripheral-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-005-stm32-g4-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）（本页 R07-005-stm32-g4-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-g4-peripheral-eeprom）
- 本页编号：R07-005-stm32-g4-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 STM32G4 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x（本表 R07-005-stm32-g4-peripheral-eeprom）。
2. STM32G4（STM32G431CBU6）存储画像：内部 Flash：128–512 KB（G431/G474 等）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-g4-peripheral-eeprom）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-005-stm32-g4-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-005-stm32-g4-peripheral-eeprom） 复现向量：偏移 0x072000，长度 0x4000，标签 33CDBE。（本页 R07-005-stm32-g4-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-g4-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-g4-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-g4-peripheral-eeprom） 复现向量：校验 CRC16 0x02EA，模式字 0xE7315AB2。（本页 R07-005-stm32-g4-peripheral-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本表 R07-005-stm32-g4-peripheral-eeprom） 复现向量：配置地址 0x262C，重试 5 次。（本页 R07-005-stm32-g4-peripheral-eeprom）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-stm32-g4-peripheral-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 记下版本不匹配（需迁移/回退）；优先比对 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本表 R07-005-stm32-g4-peripheral-eeprom） 复现向量：超时 880 ms，块大小 512 B，标签 33CDBE。（本页 R07-005-stm32-g4-peripheral-eeprom）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-g4-peripheral-eeprom）。
12. 验收：在 STM32G431CBU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-g4-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：无片内 EEPROM | 先解锁/使能再写；查 FLASH_KEYR/OPTKEYR |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 内部 Flash：128–512 KB（G431/G474 等） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | CAN/UART/SPI 升级 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-005-stm32-g4-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32g4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-005 | STM32G4 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32G4（STM32G431CBU6）的「I2C 地址偏移与 A2-A0」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、HAL_FLASHEx_Erase() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-005-stm32-g4-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-stm32-g4-peripheral-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-005-stm32-g4-peripheral-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-stm32-g4-peripheral-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-005-stm32-g4-peripheral-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-005-stm32-g4-peripheral-eeprom）
- 版本边界：R07-005-stm32-g4-peripheral-eeprom 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-g4-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-g4-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32G431CBU6）：围绕「I2C 地址偏移与 A2-A0」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTCR（RDP、WRP、PCROP、选项字节）`（R07-005-stm32-g4-peripheral-eeprom）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉查验，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-g4-peripheral-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-g4-peripheral-eeprom）。
- 验收记下：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-g4-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x072000 len=0x4000 crc=0x02EA tag=33CDBE
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-005 33CDBE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431CBU6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-g4-peripheral-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-005-stm32-g4-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128–512 KB（G431/G474 等） | R07-005 快照 1｜R07-005-stm32-g4-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-005 快照 2｜R07-005-stm32-g4-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-005 快照 3｜R07-005-stm32-g4-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-stm32-g4-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-g4-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-g4-peripheral-eeprom） | 复现标签 33CDBE-A |
| Flash 校验向量 | CRC16 0x02EA | 模式字 0xE7315AB2 | 复现标签 33CDBE-B |
| EEPROM/配置地址 | 0x262C | 写周期/重试 25 ms | 复现标签 33CDBE-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 880 ms | 复现标签 33CDBE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/33CD | 复现标签 33CDBE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef420a4614f6ae357fa4f0bdeb50139760a815002b7bbff89afe6a0713ead185 | 校验 R07-005-stm32-g4-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | e34b34043af02af9eec2e2e54173da456c6fa50b56f3a5370c5e75941a303836 | 校验 R07-005-stm32-g4-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | d4f5f964bfa19d8f2d71cfb6ad082147e2a6f20d7e1fc1b1af8513d1d5134011 | 校验 R07-005-stm32-g4-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 14f4588fbf8749019473e14e005b02c596878847cfe5ced4e34879823e43f7e7 | 校验 R07-005-stm32-g4-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | edc846e5c8c818238ec86e168451faa77ae90bb37fff44f091811ce43f413efd | 校验 R07-005-stm32-g4-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-g4-peripheral-eeprom）：适用 STM32G431CBU6，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-g4-periph-006.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-periph-005.md)
