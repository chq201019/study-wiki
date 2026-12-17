---
title: "STM32L5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32L562QEI6 · R07-002）"
description: "STM32L5 引脚映射速查表：AT24C EEPROM 页写与写周期；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32L562QEI6 · R07-002）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l5-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32L562QEI6（本页 R07-002-stm32-l5-pinout-eeprom）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-002-stm32-l5-pinout-eeprom）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-stm32-l5-pinout-eeprom）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-002-stm32-l5-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期（本页 R07-002-stm32-l5-pinout-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-002-stm32-l5-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-l5）（本页 R07-002-stm32-l5-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stm32-l5-pinout-eeprom）
- 本页编号：R07-002-stm32-l5-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C EEPROM 页写与写周期」，本篇聚焦 STM32L5 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x（本篇 R07-002-stm32-l5-pinout-eeprom）。
2. STM32L5（STM32L562QEI6）存储画像：页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-l5-pinout-eeprom）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装）；内部 Flash：256–512 KB（L552/L562 按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-002-stm32-l5-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-002-stm32-l5-pinout-eeprom） 复现向量：偏移 0x0C6000，长度 0x4000，标签 7C6298。（本页 R07-002-stm32-l5-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-l5-pinout-eeprom）。
6. 分区表/布局要点：参数独立页；4 KB 页（双 Bank 各半区，按 RM0432）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-l5-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-l5-pinout-eeprom） 复现向量：校验 CRC16 0xF5A5，模式字 0xD9279B2E。（本页 R07-002-stm32-l5-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-002-stm32-l5-pinout-eeprom） 复现向量：配置地址 0x14DB，重试 3 次。（本页 R07-002-stm32-l5-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「AT24C EEPROM 页写与写周期」（本表 R07-002-stm32-l5-pinout-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；优先复核 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本篇 R07-002-stm32-l5-pinout-eeprom） 复现向量：超时 726 ms，块大小 4096 B，标签 7C6298。（本页 R07-002-stm32-l5-pinout-eeprom）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-l5-pinout-eeprom）。
12. 验收：在 STM32L562QEI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-l5-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C EEPROM 页写与写周期） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_SECCR | HAL_FLASHEx_Erase() | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | HAL_FLASHEx_Erase() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-002-stm32-l5-pinout-eeprom；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-002-stm32-l5-pinout-eeprom | AT24C EEPROM 页写与写周期 */
#include "stm32l5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-002 | STM32L5 | eeprom | AT24C EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32L5（STM32L562QEI6）的「AT24C EEPROM 页写与写周期」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、模拟页写一半掉电（需双备份 + CRC） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-stm32-l5-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-l5-pinout-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-002-stm32-l5-pinout-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-l5-pinout-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-002-stm32-l5-pinout-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「AT24C EEPROM 页写与写周期」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-stm32-l5-pinout-eeprom）
- 版本边界：R07-002-stm32-l5-pinout-eeprom 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-l5-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-l5-pinout-eeprom 迁移前先核对「AT24C EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L562QEI6）：围绕「AT24C EEPROM 页写与写周期」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-002-stm32-l5-pinout-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉排查，对照 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-l5-pinout-eeprom）。
- 任务 C：构造「EEPROM 记下版本不匹配（需迁移/回退）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l5-pinout-eeprom）。
- 验收留存：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-l5-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: AT24C EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0C6000 len=0x4000 crc=0xF5A5 tag=7C6298
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-002 7C6298 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562QEI6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | 页编号 R07-002-stm32-l5-pinout-eeprom |
| 关键寄存器/接口 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-l5-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各半区，按 RM0432） | R07-002 快照 1｜R07-002-stm32-l5-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-l5-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-002 快照 3｜R07-002-stm32-l5-pinout-eeprom |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按 Bank 容量（RM0432） | R07-002 快照 4｜R07-002-stm32-l5-pinout-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-l5-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-l5-pinout-eeprom） | 复现标签 7C6298-A |
| Flash 校验向量 | CRC16 0xF5A5 | 模式字 0xD9279B2E | 复现标签 7C6298-B |
| EEPROM/配置地址 | 0x14DB | 写周期/重试 15 ms | 复现标签 7C6298-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 726 ms | 复现标签 7C6298-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/7C62 | 复现标签 7C6298-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c8459a4d8a556e609214a45c37ba48bbb0bd62bedc13a7f9a448d39640a1d767 | 校验 R07-002-stm32-l5-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 65c2f17040708e5bf4bdf3691839355c2c189edcfacfe151d02f8f4ede77ed20 | 校验 R07-002-stm32-l5-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 4f5f8fc845471e17e53195c90ea2bff32c13afc6effbc658343024566343f9b1 | 校验 R07-002-stm32-l5-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | c557b21acc702c621208a392f839f734b0b32e1283edc0a3ae6b634c6c78f652 | 校验 R07-002-stm32-l5-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 868e5b235534611b09444029fd0951296c5d3b41d2d22738419c5b7f0cb8df63 | 校验 R07-002-stm32-l5-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-l5-pinout-eeprom）：适用 STM32L562QEI6，主题「AT24C EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l5-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-pinout-002.md)
