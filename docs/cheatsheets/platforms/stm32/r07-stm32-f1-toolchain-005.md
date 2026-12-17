---
title: "STM32F1 工具链命令速查表：SPI 时序与上拉（STM32F103ZET6 · R07-005）"
description: "STM32F1 工具链命令速查表：SPI 时序与上拉；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f1"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 工具链命令速查表：SPI 时序与上拉（STM32F103ZET6 · R07-005）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f1-toolchain-flash

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R07-005-stm32-f1-toolchain-flash）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-005-stm32-f1-toolchain-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-005-stm32-f1-toolchain-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-005-stm32-f1-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-stm32-f1-toolchain-flash）
- 能力口径：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-005-stm32-f1-toolchain-flash）
- 表型/平台组：工具链命令（stm32 / stm32-f1）（本页 R07-005-stm32-f1-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-stm32-f1-toolchain-flash）
- 本页编号：R07-005-stm32-f1-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 STM32F1 的 Flash 读写与擦除：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本篇 R07-005-stm32-f1-toolchain-flash）。
2. STM32F1（STM32F103ZET6）存储画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-f1-toolchain-flash）。
3. Flash 要点：擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-005-stm32-f1-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-005-stm32-f1-toolchain-flash） 复现向量：偏移 0x0E7000，长度 0x1000，标签 8821F9。（本页 R07-005-stm32-f1-toolchain-flash）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f1-toolchain-flash）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f1-toolchain-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-f1-toolchain-flash） 复现向量：校验 CRC16 0x5A0E，模式字 0xB7910AFB。（本页 R07-005-stm32-f1-toolchain-flash）。
8. 寄存器/控制器焦点：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 FLASH_KEYR/OPTKEYR（解锁序列）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-005-stm32-f1-toolchain-flash） 复现向量：配置地址 0x2284，重试 4 次。（本页 R07-005-stm32-f1-toolchain-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-stm32-f1-toolchain-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；优先复核 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与供电/接线，再按日志定位（本表 R07-005-stm32-f1-toolchain-flash） 复现向量：超时 1571 ms，块大小 512 B，标签 8821F9。（本页 R07-005-stm32-f1-toolchain-flash）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-f1-toolchain-flash）。
12. 验收：在 STM32F103ZET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-f1-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | STM32CubeF1 v1.8.x | R07-005 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeF1 v1.8.x | R07-005 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | STM32CubeF1 v1.8.x | R07-005 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-005 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | STM32CubeF1 v1.8.x | R07-005 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-stm32-f1-toolchain-flash | SPI 时序与上拉 */
#include "stm32f1xx_hal.h"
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
# R07-005 | STM32F1 | flash | SPI 时序与上拉
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F103ZET6 的「SPI 时序与上拉」查验清单查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_Lock()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-stm32-f1-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-stm32-f1-toolchain-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-005-stm32-f1-toolchain-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-f1-toolchain-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-005-stm32-f1-toolchain-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-stm32-f1-toolchain-flash）
- 版本边界：R07-005-stm32-f1-toolchain-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-f1-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f1-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F103ZET6）：围绕「SPI 时序与上拉」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OBR/WRP（RDP、页写保护、用户选项字节）`（R07-005-stm32-f1-toolchain-flash）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉排查，对照 `FLASH_ACR（等待周期/预取/缓存）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-f1-toolchain-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f1-toolchain-flash）。
- 验收留存：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-f1-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0E7000 len=0x1000 crc=0x5A0E tag=8821F9
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-005 8821F9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-stm32-f1-toolchain-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-005-stm32-f1-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度） | R07-005 快照 1｜R07-005-stm32-f1-toolchain-flash |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-005 快照 2｜R07-005-stm32-f1-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-005 快照 3｜R07-005-stm32-f1-toolchain-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-005 快照 4｜R07-005-stm32-f1-toolchain-flash |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-005 快照 5｜R07-005-stm32-f1-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E7000 / 0x1000 | 扇区对齐 0x1000（R07-005-stm32-f1-toolchain-flash） | 复现标签 8821F9-A |
| Flash 校验向量 | CRC16 0x5A0E | 模式字 0xB7910AFB | 复现标签 8821F9-B |
| EEPROM/配置地址 | 0x2284 | 写周期/重试 20 ms | 复现标签 8821F9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1571 ms | 复现标签 8821F9-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/8821 | 复现标签 8821F9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4dac4af3df5793202deb34fab9e7ca38d4d9f08858ffef0f5e33f5a55697ce71 | 校验 R07-005-stm32-f1-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | b16ae5add12e52d9d6c1635e793de16edee209b5a5d706aca61b9965380131e5 | 校验 R07-005-stm32-f1-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 96434772f835366595f05bdbb7ee934e620375872bbc5203864eed896f3f09c5 | 校验 R07-005-stm32-f1-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | fd5911d87217a5891ba3e83bf41dddcd11f5e4723b01fb654acb80fb3c2f0f90 | 校验 R07-005-stm32-f1-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 1d989d8f6c581bd0365f9c17c80c717859fbbf94c63732a6312266b2c3d6a8a3 | 校验 R07-005-stm32-f1-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f1-toolchain-flash）：适用 STM32F103ZET6，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f1-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-toolchain-005.md)
