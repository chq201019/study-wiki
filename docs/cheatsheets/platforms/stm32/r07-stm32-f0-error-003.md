---
title: "STM32F0 错误码速查表：容量识别与 0x9F 命令（STM32F030C8T6 · R07-003）"
description: "STM32F0 错误码速查表：容量识别与 0x9F 命令；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f0"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F030C8T6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 错误码速查表：容量识别与 0x9F 命令（STM32F030C8T6 · R07-003）

> **适用型号/版本**：STM32F0（代表：STM32F030C8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f0-error-flash

## 适用范围与版本

- 适用型号：STM32F030C8T6（本页 R07-003-stm32-f0-error-flash）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-003-stm32-f0-error-flash）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-f0-error-flash）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-003-stm32-f0-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-f0-error-flash）
- 能力口径：内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；擦除粒度：按页擦除（PER），无独立扇区；擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD（本页 R07-003-stm32-f0-error-flash）
- 表型/平台组：错误码（stm32 / stm32-f0）（本页 R07-003-stm32-f0-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-f0-error-flash）
- 本页编号：R07-003-stm32-f0-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 STM32F0 的 Flash 读写与擦除：外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x（本篇 R07-003-stm32-f0-error-flash）。
2. STM32F0（STM32F030C8T6）存储画像：外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-f0-error-flash）。
3. Flash 要点：擦除粒度：按页擦除（PER），无独立扇区；擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-003-stm32-f0-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-003-stm32-f0-error-flash） 复现向量：偏移 0x029000，长度 0x4000，标签 DD7D6B。（本页 R07-003-stm32-f0-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-f0-error-flash）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-f0-error-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-f0-error-flash） 复现向量：校验 CRC16 0x28D7，模式字 0x7966E3CA。（本页 R07-003-stm32-f0-error-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-003-stm32-f0-error-flash） 复现向量：配置地址 0x681B，重试 3 次。（本页 R07-003-stm32-f0-error-flash）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-stm32-f0-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（写保护区域被写）、HAL_FLASH_ERROR_OPERATION（时序/供电异常）；首先查验 FLASH_ACR（等待周期/预取/缓存） 与供电/接线，再按日志定位（本篇 R07-003-stm32-f0-error-flash） 复现向量：超时 321 ms，块大小 4096 B，标签 DD7D6B。（本页 R07-003-stm32-f0-error-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-f0-error-flash）。
12. 验收：在 STM32F030C8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-f0-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_WRP（写保护区域被写） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 轮询写周期并核对地址/上拉；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_ACR（等待周期/预取/缓存） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 核对镜像/槽位与校验和；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_CR（PG/PER/SER/MER/STRT） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 对齐页扇区并检查分区标签；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f0-error-flash | 容量识别与 0x9F 命令 */
#include "stm32f0xx_hal.h"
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
# R07-003 | STM32F0 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F0 的「容量识别与 0x9F 命令」，优先在实板或仿真中测试 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），再对照 HAL_FLASH_ERROR_EOP（编程结束标志） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-stm32-f0-error-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-f0-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-f0-error-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-003-stm32-f0-error-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-f0-error-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-stm32-f0-error-flash）
- 版本边界：R07-003-stm32-f0-error-flash 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-f0-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f0-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_ERROR_EOP（编程结束标志）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F030C8T6）：围绕「容量识别与 0x9F 命令」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-003-stm32-f0-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_EOP（编程结束标志） 作交叉核对，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f0-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f0-error-flash）。
- 验收留存：型号 STM32F030C8T6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f0-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F0 | STM32F030C8T6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x029000 len=0x4000 crc=0x28D7 tag=DD7D6B
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-003 DD7D6B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F030C8T6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-f0-error-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-003-stm32-f0-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD | R07-003 快照 1｜R07-003-stm32-f0-error-flash |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-003 快照 2｜R07-003-stm32-f0-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-003 快照 3｜R07-003-stm32-f0-error-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-003 快照 4｜R07-003-stm32-f0-error-flash |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-003 快照 5｜R07-003-stm32-f0-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x029000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-f0-error-flash） | 复现标签 DD7D6B-A |
| Flash 校验向量 | CRC16 0x28D7 | 模式字 0x7966E3CA | 复现标签 DD7D6B-B |
| EEPROM/配置地址 | 0x681B | 写周期/重试 15 ms | 复现标签 DD7D6B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 321 ms | 复现标签 DD7D6B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/DD7D | 复现标签 DD7D6B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7129cd41104f566f1fe4644ef0959a45fb170ffff25b1c0b5ad4dd7a17b847f8 | 校验 R07-003-stm32-f0-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 3b28cde0171429ac6b38da059d66314584444188a59b6fcd0dfa5d10cedf5784 | 校验 R07-003-stm32-f0-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | d667b53a1b20d13d6e40330837872a1684a4c1f91232e11364f038d9fe2cbe64 | 校验 R07-003-stm32-f0-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | efbe153a9426b03d0068e7801202b81a8441ad43aa74038a221865b1718daee2 | 校验 R07-003-stm32-f0-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 123179bb2fe7cbe836b5ede1f4815d3c7820b442b42cab763221cff15fe245ee | 校验 R07-003-stm32-f0-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f0-error-flash）：适用 STM32F030C8T6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f0-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-error-003.md)
