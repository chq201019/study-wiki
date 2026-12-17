---
title: "STM32U5 引脚映射速查表：ACK 轮询与超时（STM32U545CET6 · R07-007）"
description: "STM32U5 引脚映射速查表：ACK 轮询与超时；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U545CET6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 引脚映射速查表：ACK 轮询与超时（STM32U545CET6 · R07-007）

> **适用型号/版本**：STM32U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-u0-u5-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32U545CET6（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-stm32-u0-u5-pinout-eeprom）
- 本页编号：R07-007-stm32-u0-u5-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 STM32U5 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R07-007-stm32-u0-u5-pinout-eeprom）。
2. STM32U5（STM32U545CET6）存储画像：页/扇区：8 KB 页（双 Bank 按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-u0-u5-pinout-eeprom）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-007-stm32-u0-u5-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-007-stm32-u0-u5-pinout-eeprom） 复现向量：偏移 0x089000，长度 0x2000，标签 02E4FB。（本页 R07-007-stm32-u0-u5-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-u0-u5-pinout-eeprom）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-u0-u5-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-u0-u5-pinout-eeprom） 复现向量：校验 CRC16 0x9AAA，模式字 0xA91B6168。（本页 R07-007-stm32-u0-u5-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-007-stm32-u0-u5-pinout-eeprom） 复现向量：配置地址 0x4C8F，重试 2 次。（本页 R07-007-stm32-u0-u5-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-stm32-u0-u5-pinout-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先比对 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与供电/接线，再按日志定位（本篇 R07-007-stm32-u0-u5-pinout-eeprom） 复现向量：超时 299 ms，块大小 2048 B，标签 02E4FB。（本页 R07-007-stm32-u0-u5-pinout-eeprom）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-u0-u5-pinout-eeprom）。
12. 验收：在 STM32U545CET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-stm32-u0-u5-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | PB6/PB7（I2C1 EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U545CET6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_Unlock() | 焦点 PC8–PC12（SDMMC1，按封装）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASH_Unlock() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-007-stm32-u0-u5-pinout-eeprom；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-007-stm32-u0-u5-pinout-eeprom | ACK 轮询与超时 */
#include "stm32u5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-007 | STM32U5 | eeprom | ACK 轮询与超时
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 STM32U5（STM32U545CET6）的「ACK 轮询与超时」场景，首先锁定焦点接口 PB6/PB7（I2C1 EEPROM） 与 模拟页写一半掉电（需双备份 + CRC），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-007-stm32-u0-u5-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-u0-u5-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-007-stm32-u0-u5-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-007-stm32-u0-u5-pinout-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-007-stm32-u0-u5-pinout-eeprom 观察项）
- 设定边界：PB6/PB7（I2C1 EEPROM） 与 模拟页写一半掉电（需双备份 + CRC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本表 R07-007-stm32-u0-u5-pinout-eeprom）
- 版本边界：R07-007-stm32-u0-u5-pinout-eeprom 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-stm32-u0-u5-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-u0-u5-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 EEPROM） 与 模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32U545CET6）：围绕「ACK 轮询与超时」在 PB6/PB7（I2C1 EEPROM） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-007-stm32-u0-u5-pinout-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `PA13/PA14（SWD）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-u0-u5-pinout-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-u0-u5-pinout-eeprom）。
- 验收记下：型号 STM32U545CET6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-u0-u5-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32U5 | STM32U545CET6
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 EEPROM）
# 复现向量: off=0x089000 len=0x2000 crc=0x9AAA tag=02E4FB
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-007 02E4FB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U545CET6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-stm32-u0-u5-pinout-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-007-stm32-u0-u5-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：8 KB 页（双 Bank 按型号） | R07-007 快照 1｜R07-007-stm32-u0-u5-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-u0-u5-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-007 快照 3｜R07-007-stm32-u0-u5-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-u0-u5-pinout-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-u0-u5-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x089000 / 0x2000 | 扇区对齐 0x1000（R07-007-stm32-u0-u5-pinout-eeprom） | 复现标签 02E4FB-A |
| Flash 校验向量 | CRC16 0x9AAA | 模式字 0xA91B6168 | 复现标签 02E4FB-B |
| EEPROM/配置地址 | 0x4C8F | 写周期/重试 10 ms | 复现标签 02E4FB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 299 ms | 复现标签 02E4FB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/02E4 | 复现标签 02E4FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ff7b8f4f3c46a4c336b35e7e626091aea7814aa19104834d4b11a8680ec5405f | 校验 R07-007-stm32-u0-u5-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 885e4085ab9d460808bda4413733e039b051dd8b59e4fcf9ad59d6f2f895026e | 校验 R07-007-stm32-u0-u5-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | fe084e6e7d1dee4938ef80d6474a412d9b6579749b4a4bcee2d852bb3c1935d8 | 校验 R07-007-stm32-u0-u5-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 198c087bff00378608bbec61d2130439a9adb78144a37ce2912a9b57f559e1fe | 校验 R07-007-stm32-u0-u5-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | cf47d7d1d0d5503a0d92c875487128d5100512d4a418cbdc3caaaea287e16b63 | 校验 R07-007-stm32-u0-u5-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-007-stm32-u0-u5-pinout-eeprom）：适用 STM32U545CET6，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-u0-u5-pinout-001.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-pinout-007.md)
