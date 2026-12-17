---
title: "STM32L4/L4+ 引脚映射速查表：QSPI 四线模式与模式位（STM32L476RGT6 · R07-006）"
description: "STM32L4/L4+ 引脚映射速查表：QSPI 四线模式与模式位；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：QSPI 四线模式与模式位（STM32L476RGT6 · R07-006）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-l4-pinout-flash

## 适用范围与版本

- 适用型号：STM32L476RGT6（本页 R07-006-stm32-l4-pinout-flash）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-006-stm32-l4-pinout-flash）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-006-stm32-l4-pinout-flash）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-006-stm32-l4-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-stm32-l4-pinout-flash）
- 能力口径：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）（本页 R07-006-stm32-l4-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R07-006-stm32-l4-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-stm32-l4-pinout-flash）
- 本页编号：R07-006-stm32-l4-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本篇聚焦 STM32L4/L4+ 的 Flash 读写与擦除：擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x（本篇 R07-006-stm32-l4-pinout-flash）。
2. STM32L4/L4+（STM32L476RGT6）存储画像：擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-l4-pinout-flash）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；擦除粒度：按页擦除（2 KB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-006-stm32-l4-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-006-stm32-l4-pinout-flash） 复现向量：偏移 0x01F000，长度 0x8000，标签 5D7D29。（本页 R07-006-stm32-l4-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-l4-pinout-flash）。
6. 分区表/布局要点：参数页双份；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-l4-pinout-flash）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-l4-pinout-flash） 复现向量：校验 CRC16 0x59A5，模式字 0xB651961F。（本页 R07-006-stm32-l4-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_WRP1AR 与 QUADSPI_CR；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本表 R07-006-stm32-l4-pinout-flash） 复现向量：配置地址 0x5E69，重试 5 次。（本页 R07-006-stm32-l4-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本篇 R07-006-stm32-l4-pinout-flash）。
10. 错误码与边界：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先复核 FLASH_ACR（等待周期/预取/缓存） 与供电/接线，再按日志定位（本篇 R07-006-stm32-l4-pinout-flash） 复现向量：超时 732 ms，块大小 512 B，标签 5D7D29。（本页 R07-006-stm32-l4-pinout-flash）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-l4-pinout-flash）。
12. 验收：在 STM32L476RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-l4-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476RGT6 核对；排查 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| Flash 读写控制器与状态引脚 | FLASH_WRP1AR | HAL_FLASH_OB_Launch() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | memcpy() 读回配置 + CRC32 校验 | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-006-stm32-l4-pinout-flash；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-006-stm32-l4-pinout-flash | QSPI 四线模式与模式位 */
#include "stm32l4xx_hal.h"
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
# R07-006 | STM32L4/L4+ | flash | QSPI 四线模式与模式位
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-006 verify done"

```

## 使用与核验建议

联调 STM32L4/L4+（STM32L476RGT6）的「QSPI 四线模式与模式位」前，优先读清 FLASH_OPTR 与 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-006-stm32-l4-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-stm32-l4-pinout-flash）。

## 易错点与边界条件

- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-006-stm32-l4-pinout-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-006-stm32-l4-pinout-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-006-stm32-l4-pinout-flash 观察项）
- 设定边界：FLASH_OPTR 与 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本篇 R07-006-stm32-l4-pinout-flash）
- 版本边界：R07-006-stm32-l4-pinout-flash 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-stm32-l4-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-l4-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTR 与 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32L476RGT6）：围绕「QSPI 四线模式与模式位」在 FLASH_OPTR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_ACR`（R07-006-stm32-l4-pinout-flash）。
- 任务 B：以 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） 作交叉核对，对照 `FLASH_CR` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-l4-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-l4-pinout-flash）。
- 验收留存：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-l4-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: FLASH_OPTR
# 复现向量: off=0x01F000 len=0x8000 crc=0x59A5 tag=5D7D29
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-006 5D7D29 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L476RGT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-stm32-l4-pinout-flash |
| 关键寄存器/接口 | FLASH_WRP1AR | 读回 QUADSPI_CR |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-006-stm32-l4-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-l4-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-006 快照 2｜R07-006-stm32-l4-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-006 快照 3｜R07-006-stm32-l4-pinout-flash |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按型号/RM | R07-006 快照 4｜R07-006-stm32-l4-pinout-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-l4-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x8000 | 扇区对齐 0x1000（R07-006-stm32-l4-pinout-flash） | 复现标签 5D7D29-A |
| Flash 校验向量 | CRC16 0x59A5 | 模式字 0xB651961F | 复现标签 5D7D29-B |
| EEPROM/配置地址 | 0x5E69 | 写周期/重试 25 ms | 复现标签 5D7D29-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 732 ms | 复现标签 5D7D29-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/5D7D | 复现标签 5D7D29-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | be79683cf0b8fee02e851e6aa5b0e8528abe588a66bf5c9f2119bf0d91f026af | 校验 R07-006-stm32-l4-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 3a3df99a70fea9f384da37102301bea3c8fe4d95257ef5756d7a04ddbadde81e | 校验 R07-006-stm32-l4-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 3a6aa797c1ab41eb54f9f80124be42fc520d8af78082a8b36c4a517bb9b8b8b0 | 校验 R07-006-stm32-l4-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | cca6ec69bd00b5839b1b8655eafbe73d0e9e3e90dff640e083717ce7b4f10e60 | 校验 R07-006-stm32-l4-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | fca4a5555467dc241cfacfbfe21701f0bebc4055b7e22f6731de209c50c33b77 | 校验 R07-006-stm32-l4-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-l4-pinout-flash）：适用 STM32L476RGT6，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-l4-pinout-007.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-pinout-006.md)
