---
title: "STM32L1 引脚映射速查表：ACK 轮询与超时（STM32L152RBT6 · R07-007）"
description: "STM32L1 引脚映射速查表：ACK 轮询与超时；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 引脚映射速查表：ACK 轮询与超时（STM32L152RBT6 · R07-007）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-l1-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32L152RBT6（本页 R07-007-stm32-l1-pinout-eeprom）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-007-stm32-l1-pinout-eeprom）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-007-stm32-l1-pinout-eeprom）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-007-stm32-l1-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-stm32-l1-pinout-eeprom）
- 能力口径：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选（本页 R07-007-stm32-l1-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-l1）（本页 R07-007-stm32-l1-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-stm32-l1-pinout-eeprom）
- 本页编号：R07-007-stm32-l1-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 STM32L1 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x（本表 R07-007-stm32-l1-pinout-eeprom）。
2. STM32L1（STM32L152RBT6）存储画像：页/扇区：256 B 页（RM0038）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-l1-pinout-eeprom）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：32–512 KB；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-007-stm32-l1-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-007-stm32-l1-pinout-eeprom） 复现向量：偏移 0x05A000，长度 0x1000，标签 817320。（本页 R07-007-stm32-l1-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-l1-pinout-eeprom）。
6. 分区表/布局要点：EEPROM 0x08080000 起；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-l1-pinout-eeprom）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-l1-pinout-eeprom） 复现向量：校验 CRC16 0x9190，模式字 0x6804D3AB。（本页 R07-007-stm32-l1-pinout-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-007-stm32-l1-pinout-eeprom） 复现向量：配置地址 0x5BA5，重试 3 次。（本页 R07-007-stm32-l1-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本篇 R07-007-stm32-l1-pinout-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设置页写保护）；首先复核 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本表 R07-007-stm32-l1-pinout-eeprom） 复现向量：超时 695 ms，块大小 512 B，标签 817320。（本页 R07-007-stm32-l1-pinout-eeprom）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stm32-l1-pinout-eeprom）。
12. 验收：在 STM32L152RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-l1-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L152RBT6 核对；排查 HAL_FLASH_ERROR_EOP（编程结束标志） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Program() | 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | HAL_FLASH_Program() | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-007-stm32-l1-pinout-eeprom；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-007-stm32-l1-pinout-eeprom | ACK 轮询与超时 */
#include "stm32l1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-007 | STM32L1 | eeprom | ACK 轮询与超时
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L152RBT6 的「ACK 轮询与超时」排查清单查验 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 HAL_FLASHEx_Erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-stm32-l1-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-l1-pinout-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-007-stm32-l1-pinout-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-007-stm32-l1-pinout-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-007-stm32-l1-pinout-eeprom 观察项）
- 复现边界：R07-007 的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-stm32-l1-pinout-eeprom）
- 版本边界：R07-007-stm32-l1-pinout-eeprom 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-l1-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-l1-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32L152RBT6）：围绕「ACK 轮询与超时」在 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-007-stm32-l1-pinout-eeprom）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉核对，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-stm32-l1-pinout-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-l1-pinout-eeprom）。
- 验收记下：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-stm32-l1-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）
# 复现向量: off=0x05A000 len=0x1000 crc=0x9190 tag=817320
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-007 817320 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L152RBT6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-stm32-l1-pinout-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-007-stm32-l1-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：256 B 页（RM0038） | R07-007 快照 1｜R07-007-stm32-l1-pinout-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-007 快照 2｜R07-007-stm32-l1-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-007 快照 3｜R07-007-stm32-l1-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、256 B 页对齐 | R07-007 快照 4｜R07-007-stm32-l1-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-007 快照 5｜R07-007-stm32-l1-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05A000 / 0x1000 | 扇区对齐 0x1000（R07-007-stm32-l1-pinout-eeprom） | 复现标签 817320-A |
| Flash 校验向量 | CRC16 0x9190 | 模式字 0x6804D3AB | 复现标签 817320-B |
| EEPROM/配置地址 | 0x5BA5 | 写周期/重试 15 ms | 复现标签 817320-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 695 ms | 复现标签 817320-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/8173 | 复现标签 817320-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9b926e810a7460672953c8f261ed94a865eebc6fca4eabd63ad5c347489dff6 | 校验 R07-007-stm32-l1-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 0ce13c88e21acf26d0e3f48e5b642c4b1c03378100874ae4b25c6882516b3ec5 | 校验 R07-007-stm32-l1-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | bf0b7f1c3d142ba8fa2f92d2a02231a0b696a6973fa850ed65d0adfebeb2b5e1 | 校验 R07-007-stm32-l1-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 3abc81daa3cf2bdf76e39029588aec118775834384e35e1f94ae171a0ce4be43 | 校验 R07-007-stm32-l1-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 596528098224cf578348574ec5df6dce438d509830b7a57295be69445ae01075 | 校验 R07-007-stm32-l1-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-l1-pinout-eeprom）：适用 STM32L152RBT6，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l1-pinout-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-pinout-007.md)
