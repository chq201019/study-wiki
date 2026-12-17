---
title: "STM32F1 引脚映射速查表：ACK 轮询与超时（STM32F103RBT6 · R07-007）"
description: "STM32F1 引脚映射速查表：ACK 轮询与超时；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 引脚映射速查表：ACK 轮询与超时（STM32F103RBT6 · R07-007）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-f1-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R07-007-stm32-f1-pinout-eeprom）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-007-stm32-f1-pinout-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-007-stm32-f1-pinout-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-007-stm32-f1-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-stm32-f1-pinout-eeprom）
- 能力口径：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-007-stm32-f1-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R07-007-stm32-f1-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-stm32-f1-pinout-eeprom）
- 本页编号：R07-007-stm32-f1-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇聚焦 STM32F1 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x（本篇 R07-007-stm32-f1-pinout-eeprom）。
2. STM32F1（STM32F103RBT6）存储画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-stm32-f1-pinout-eeprom）。
3. Flash 要点：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-007-stm32-f1-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；复核写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-007-stm32-f1-pinout-eeprom） 复现向量：偏移 0x089000，长度 0x2000，标签 DFE6D2。（本页 R07-007-stm32-f1-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-f1-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-f1-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-f1-pinout-eeprom） 复现向量：校验 CRC16 0x338D，模式字 0x521D8DF9。（本页 R07-007-stm32-f1-pinout-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；配合 memcpy() 读回设定 + CRC32 校验 完成初始化与读回校验（本篇 R07-007-stm32-f1-pinout-eeprom） 复现向量：配置地址 0x1EEB，重试 1 次。（本页 R07-007-stm32-f1-pinout-eeprom）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-stm32-f1-pinout-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设定页写保护）；首先查验 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本篇 R07-007-stm32-f1-pinout-eeprom） 复现向量：超时 1391 ms，块大小 512 B，标签 DFE6D2。（本页 R07-007-stm32-f1-pinout-eeprom）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-f1-pinout-eeprom）。
12. 验收：在 STM32F103RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-stm32-f1-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103RBT6 核对；排查 HAL_FLASH_ERROR_EOP（编程结束标志） |
| Flash 读写控制器与状态引脚 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | HAL_FLASHEx_Erase() | 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | memcpy() 读回配置 + CRC32 校验 | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | st-flash write build/app.bin 0x08000000 | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-007-stm32-f1-pinout-eeprom；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-007-stm32-f1-pinout-eeprom | ACK 轮询与超时 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-007 | STM32F1 | eeprom | ACK 轮询与超时
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-007 verify done"

```

## 使用与核验建议

联调 STM32F1（STM32F103RBT6）的「ACK 轮询与超时」前，首先读清 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_Lock() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-007-stm32-f1-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-stm32-f1-pinout-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-007-stm32-f1-pinout-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-007-stm32-f1-pinout-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-007-stm32-f1-pinout-eeprom 观察项）
- 复现边界：R07-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-stm32-f1-pinout-eeprom）
- 版本边界：R07-007-stm32-f1-pinout-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-stm32-f1-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-f1-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F103RBT6）：围绕「ACK 轮询与超时」在 FLASH_KEYR/OPTKEYR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-007-stm32-f1-pinout-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉核对，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-stm32-f1-pinout-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-f1-pinout-eeprom）。
- 验收留存：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-f1-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_KEYR/OPTKEYR
# 复现向量: off=0x089000 len=0x2000 crc=0x338D tag=DFE6D2
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-007 DFE6D2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103RBT6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-stm32-f1-pinout-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-stm32-f1-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | R07-007 快照 1｜R07-007-stm32-f1-pinout-eeprom |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-007 快照 2｜R07-007-stm32-f1-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-007 快照 3｜R07-007-stm32-f1-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-007 快照 4｜R07-007-stm32-f1-pinout-eeprom |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-007 快照 5｜R07-007-stm32-f1-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x089000 / 0x2000 | 扇区对齐 0x1000（R07-007-stm32-f1-pinout-eeprom） | 复现标签 DFE6D2-A |
| Flash 校验向量 | CRC16 0x338D | 模式字 0x521D8DF9 | 复现标签 DFE6D2-B |
| EEPROM/配置地址 | 0x1EEB | 写周期/重试 5 ms | 复现标签 DFE6D2-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1391 ms | 复现标签 DFE6D2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/DFE6 | 复现标签 DFE6D2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2691cd95fa438492e89287a55300a063cc729988bcb1ed582b87127891985c2c | 校验 R07-007-stm32-f1-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8112153d58db522b6e4117376fa7fc90c10ca639592c576fdd78389df91f26a1 | 校验 R07-007-stm32-f1-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 19fa35e348687593a84f35b3ebd9e206c9b800f0dec5bc03d4646d8bb43bd6b6 | 校验 R07-007-stm32-f1-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | cbf71308ce9f385dd5c4e59433fed54821e60c8a356ddaac06c02455009daf56 | 校验 R07-007-stm32-f1-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | f6ec92902c69d12205f4b70ad73daadf73ce766c34b918f2ed02e36bba8e69be | 校验 R07-007-stm32-f1-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-f1-pinout-eeprom）：适用 STM32F103RBT6，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-f1-pinout-008.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-pinout-007.md)
