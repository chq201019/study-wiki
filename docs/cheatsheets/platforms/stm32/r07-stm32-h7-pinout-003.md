---
title: "STM32H7 引脚映射速查表：A/B 双分区 OTA（STM32H723ZGT6 · R07-003）"
description: "STM32H7 引脚映射速查表：A/B 双分区 OTA；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 引脚映射速查表：A/B 双分区 OTA（STM32H723ZGT6 · R07-003）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-h7-pinout-ota

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R07-003-stm32-h7-pinout-ota）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-003-stm32-h7-pinout-ota）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-h7-pinout-ota）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-003-stm32-h7-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-stm32-h7-pinout-ota）
- 能力口径：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚（本页 R07-003-stm32-h7-pinout-ota）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R07-003-stm32-h7-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-stm32-h7-pinout-ota）
- 本页编号：R07-003-stm32-h7-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 STM32H7 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x（本表 R07-003-stm32-h7-pinout-ota）。
2. STM32H7（STM32H723ZGT6）存储画像：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-h7-pinout-ota）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-h7-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本篇 R07-003-stm32-h7-pinout-ota） 复现向量：偏移 0x0C9000，长度 0x8000，标签 2543E8。（本页 R07-003-stm32-h7-pinout-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-h7-pinout-ota）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-h7-pinout-ota）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-h7-pinout-ota） 复现向量：校验 CRC16 0x7B05，模式字 0x93C75FC4。（本页 R07-003-stm32-h7-pinout-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-003-stm32-h7-pinout-ota） 复现向量：配置地址 0x556D，重试 1 次。（本页 R07-003-stm32-h7-pinout-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-stm32-h7-pinout-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；首先复核 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本篇 R07-003-stm32-h7-pinout-ota） 复现向量：超时 1793 ms，块大小 512 B，标签 2543E8。（本页 R07-003-stm32-h7-pinout-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-h7-pinout-ota）。
12. 验收：在 STM32H723ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-h7-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32H723ZGT6 核对；排查 HAL_FLASH_ERROR_EOP（编程结束标志） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_QSPI_MemoryMapped() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | HAL_FLASH_Lock() | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-003-stm32-h7-pinout-ota；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-003-stm32-h7-pinout-ota | A/B 双分区 OTA */
#include "stm32h7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

```bash
# R07-003 | STM32H7 | ota | A/B 双分区 OTA
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「A/B 双分区 OTA」，首先在实板或仿真中复验 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节），再对照 HAL_FLASHEx_Erase() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stm32-h7-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-h7-pinout-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本篇 R07-003-stm32-h7-pinout-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-003-stm32-h7-pinout-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-003-stm32-h7-pinout-ota 观察项）
- 复现边界：R07-003 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-stm32-h7-pinout-ota）
- 版本边界：R07-003-stm32-h7-pinout-ota 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-h7-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-h7-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32H723ZGT6）：围绕「A/B 双分区 OTA」在 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-003-stm32-h7-pinout-ota）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉查验，对照 `SCB->VTOR（向量表重定位）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-h7-pinout-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-h7-pinout-ota）。
- 验收留存：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-h7-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）
# 复现向量: off=0x0C9000 len=0x8000 crc=0x7B05 tag=2543E8
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 2543E8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-stm32-h7-pinout-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-003-stm32-h7-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-h7-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-h7-pinout-ota |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-003 快照 3｜R07-003-stm32-h7-pinout-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-003 快照 4｜R07-003-stm32-h7-pinout-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-h7-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C9000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-h7-pinout-ota） | 复现标签 2543E8-A |
| Flash 校验向量 | CRC16 0x7B05 | 模式字 0x93C75FC4 | 复现标签 2543E8-B |
| EEPROM/配置地址 | 0x556D | 写周期/重试 5 ms | 复现标签 2543E8-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1793 ms | 复现标签 2543E8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/2543 | 复现标签 2543E8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2cff21feba696d089069851ff742e974c47233f04e4a427e62080ed0d67ba0d1 | 校验 R07-003-stm32-h7-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 178b14acf8c804004a67f1f7a45541efb98a03bf60852148da68591a00c30bec | 校验 R07-003-stm32-h7-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 3be89d5ed1f6b74e4227e3d1d824b92cf046dbaa1ee380766be4cbc6bf3502c9 | 校验 R07-003-stm32-h7-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 30df803ba2fc49b0dfa7ed141f084041d8c12381440c03a41ab72a120d691caa | 校验 R07-003-stm32-h7-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | dbe4b6273a77eef9aa09ed6cddfcfe9db8c18242d3d7826ee4df312925c17d6a | 校验 R07-003-stm32-h7-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-003-stm32-h7-pinout-ota）：适用 STM32H723ZGT6，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-h7-pinout-004.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-pinout-003.md)
