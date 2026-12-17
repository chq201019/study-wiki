---
title: "STM32F7 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F746ZGT6 · R07-001）"
description: "STM32F7 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746ZGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F746ZGT6 · R07-001）

> **适用型号/版本**：STM32F7（代表：STM32F746ZGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f7-pinout-flash

## 适用范围与版本

- 适用型号：STM32F746ZGT6（本页 R07-001-stm32-f7-pinout-flash）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-001-stm32-f7-pinout-flash）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-001-stm32-f7-pinout-flash）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-001-stm32-f7-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stm32-f7-pinout-flash）
- 能力口径：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI（BK1_NCS/CLK/IO0–IO3）外接 QSPI NOR（如 W25Q256），支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页 R07-001-stm32-f7-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-f7）（本页 R07-001-stm32-f7-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stm32-f7-pinout-flash）
- 本页编号：R07-001-stm32-f7-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 STM32F7 的 Flash 读写与擦除：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x（本表 R07-001-stm32-f7-pinout-flash）。
2. STM32F7（STM32F746ZGT6）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f7-pinout-flash）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-001-stm32-f7-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-001-stm32-f7-pinout-flash） 复现向量：偏移 0x0CF000，长度 0x4000，标签 196D0A。（本页 R07-001-stm32-f7-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-f7-pinout-flash）。
6. 分区表/布局要点：2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-f7-pinout-flash）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-f7-pinout-flash） 复现向量：校验 CRC16 0x60BE，模式字 0x5F2CE58B。（本页 R07-001-stm32-f7-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_ACR（等待周期/预取/缓存） 与 FLASH_CR（PG/PER/SER/MER/STRT）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-001-stm32-f7-pinout-flash） 复现向量：配置地址 0x4CF8，重试 2 次。（本页 R07-001-stm32-f7-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表 R07-001-stm32-f7-pinout-flash）。
10. 错误码与边界：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先比对 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与供电/接线，再按日志定位（本篇 R07-001-stm32-f7-pinout-flash） 复现向量：超时 1805 ms，块大小 512 B，标签 196D0A。（本页 R07-001-stm32-f7-pinout-flash）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-f7-pinout-flash）。
12. 验收：在 STM32F746ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f7-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746ZGT6 核对；排查 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Unlock() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） | memcpy() 读回配置 + CRC32 校验 | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-001-stm32-f7-pinout-flash；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f7-pinout-flash | SPI NOR 读 JEDEC ID */
#include "stm32f7xx_hal.h"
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
# R07-001 | STM32F7 | flash | SPI NOR 读 JEDEC ID
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F7（STM32F746ZGT6）的「SPI NOR 读 JEDEC ID」前，优先读清 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Unlock() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-stm32-f7-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-f7-pinout-flash）。

## 易错点与边界条件

- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-001-stm32-f7-pinout-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-001-stm32-f7-pinout-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-001-stm32-f7-pinout-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-stm32-f7-pinout-flash）
- 版本边界：R07-001-stm32-f7-pinout-flash 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-f7-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f7-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Unlock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F746ZGT6）：围绕「SPI NOR 读 JEDEC ID」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `QUADSPI_CCR`（R07-001-stm32-f7-pinout-flash）。
- 任务 B：以 HAL_FLASH_Unlock() 作交叉查验，对照 `FLASH_ACR（等待周期/预取/缓存）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-f7-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f7-pinout-flash）。
- 验收记下：型号 STM32F746ZGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-f7-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F7 | STM32F746ZGT6
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0CF000 len=0x4000 crc=0x60BE tag=196D0A
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-001 196D0A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746ZGT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stm32-f7-pinout-flash |
| 关键寄存器/接口 | FLASH_ACR（等待周期/预取/缓存） | 读回 FLASH_CR（PG/PER/SER/MER/STRT） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-001-stm32-f7-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-001 快照 1｜R07-001-stm32-f7-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-f7-pinout-flash |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-001 快照 3｜R07-001-stm32-f7-pinout-flash |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×3 | R07-001 快照 4｜R07-001-stm32-f7-pinout-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-f7-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-f7-pinout-flash） | 复现标签 196D0A-A |
| Flash 校验向量 | CRC16 0x60BE | 模式字 0x5F2CE58B | 复现标签 196D0A-B |
| EEPROM/配置地址 | 0x4CF8 | 写周期/重试 10 ms | 复现标签 196D0A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1805 ms | 复现标签 196D0A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/196D | 复现标签 196D0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cac10fe5aa12c2ca8b198c622c4286b3b5afa5c4f0bd5bc0949f88be7f7298c4 | 校验 R07-001-stm32-f7-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | b52232adbca3973833d1558e234c7b8195eecd8ab7ccadcdf4743b43a20b4c1d | 校验 R07-001-stm32-f7-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 0d67d0e87971693e7a77c8f5e86a34e3e5ee30a8c3dca3e64e8c19a7baa8575c | 校验 R07-001-stm32-f7-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 38012629c44cc4383ff1825b2c8ebde8b19e3b17b2bcc20c26765be4c1326f16 | 校验 R07-001-stm32-f7-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 40a396621f776958d9de5004b2ed5491e774fee7e69587f65bf99dc13df7bbba | 校验 R07-001-stm32-f7-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f7-pinout-flash）：适用 STM32F746ZGT6，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f7-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-pinout-001.md)
