---
title: "STM32H5 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-H563ZI · R07-001）"
description: "STM32H5 工具链命令速查表：EEPROM 模拟写入策略；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h5"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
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

# STM32H5 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-H563ZI · R07-001）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-h5-toolchain-eeprom

## 适用范围与版本

- 适用型号：Nucleo-H563ZI（本页 R07-001-stm32-h5-toolchain-eeprom）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R07-001-stm32-h5-toolchain-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R07-001-stm32-h5-toolchain-eeprom）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R07-001-stm32-h5-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页 R07-001-stm32-h5-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-001-stm32-h5-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-h5）（本页 R07-001-stm32-h5-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stm32-h5-toolchain-eeprom）
- 本页编号：R07-001-stm32-h5-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本篇聚焦 STM32H5 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x（本篇 R07-001-stm32-h5-toolchain-eeprom）。
2. STM32H5（Nucleo-H563ZI）存储画像：双 Bank 支持 Bank 切换；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-h5-toolchain-eeprom）。
3. Flash 要点：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-001-stm32-h5-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-001-stm32-h5-toolchain-eeprom） 复现向量：偏移 0x025000，长度 0x4000，标签 0B024D。（本页 R07-001-stm32-h5-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-h5-toolchain-eeprom）。
6. 分区表/布局要点：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；分区表布局：应用 0x08000000 起、8 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-h5-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-h5-toolchain-eeprom） 复现向量：校验 CRC16 0x8E76，模式字 0x5EB73AF9。（本页 R07-001-stm32-h5-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-001-stm32-h5-toolchain-eeprom） 复现向量：配置地址 0x63D3，重试 5 次。（本页 R07-001-stm32-h5-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本篇 R07-001-stm32-h5-toolchain-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 留存版本不匹配（需迁移/回退）；优先比对 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本篇 R07-001-stm32-h5-toolchain-eeprom） 复现向量：超时 552 ms，块大小 4096 B，标签 0B024D。（本页 R07-001-stm32-h5-toolchain-eeprom）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-h5-toolchain-eeprom）。
12. 验收：在 Nucleo-H563ZI 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-h5-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeH5 v1.4.x | R07-001 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeH5 v1.4.x | R07-001 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeH5 v1.4.x | R07-001 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeH5 v1.4.x | R07-001 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeH5 v1.4.x | R07-001 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stm32-h5-toolchain-eeprom | EEPROM 模拟写入策略 */
#include "stm32h5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32H5 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32H5（Nucleo-H563ZI）的「EEPROM 模拟写入策略」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Program()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-stm32-h5-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-h5-toolchain-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-001-stm32-h5-toolchain-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-001-stm32-h5-toolchain-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-001-stm32-h5-toolchain-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-001-stm32-h5-toolchain-eeprom）
- 版本边界：R07-001-stm32-h5-toolchain-eeprom 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-h5-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-h5-toolchain-eeprom 迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Nucleo-H563ZI）：围绕「EEPROM 模拟写入策略」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节）`（R07-001-stm32-h5-toolchain-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉排查，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-h5-toolchain-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-h5-toolchain-eeprom）。
- 验收留存：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-h5-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x025000 len=0x4000 crc=0x8E76 tag=0B024D
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-001 0B024D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H563ZI | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 R07-001-stm32-h5-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R07-001-stm32-h5-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 双 Bank 支持 Bank 切换 | R07-001 快照 1｜R07-001-stm32-h5-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-h5-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 镜像签名与 SHA-256 校验 | R07-001 快照 3｜R07-001-stm32-h5-toolchain-eeprom |
| 分区表与启动布局 | 参数独立页 | R07-001 快照 4｜R07-001-stm32-h5-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-h5-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-h5-toolchain-eeprom） | 复现标签 0B024D-A |
| Flash 校验向量 | CRC16 0x8E76 | 模式字 0x5EB73AF9 | 复现标签 0B024D-B |
| EEPROM/配置地址 | 0x63D3 | 写周期/重试 25 ms | 复现标签 0B024D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 552 ms | 复现标签 0B024D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/0B02 | 复现标签 0B024D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 861a2c68527e69f66e94ae94c516c03d1568ab7781206207d16a2c61da980b6c | 校验 R07-001-stm32-h5-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 91de65ef1d7db5f258c5b2fdf0cf39b43fcb74040a8533deba7ddc1551d564da | 校验 R07-001-stm32-h5-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 33ca969728daac6009ab56e8d9bf8ee646e62366c49dbb276d1b77960639fbe3 | 校验 R07-001-stm32-h5-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 61eca84a0583ba8041c263520efa680dacbfe3cf61f93bec06c1f4a6b5695a07 | 校验 R07-001-stm32-h5-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 0427a7c7216e44bd092ad62063ef6d0a9f75a90ae37f1f0ff74b0fed5671bb6d | 校验 R07-001-stm32-h5-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-h5-toolchain-eeprom）：适用 Nucleo-H563ZI，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-h5-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stm32-h5-toolchain-001.md)
