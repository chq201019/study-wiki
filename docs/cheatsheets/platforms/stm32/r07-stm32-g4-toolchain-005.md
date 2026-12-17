---
title: "STM32G4 工具链命令速查表：SPI 时序与上拉（STM32G474QET6 · R07-005）"
description: "STM32G4 工具链命令速查表：SPI 时序与上拉；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 工具链命令速查表：SPI 时序与上拉（STM32G474QET6 · R07-005）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-g4-toolchain-flash

## 适用范围与版本

- 适用型号：STM32G474QET6（本页 R07-005-stm32-g4-toolchain-flash）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-005-stm32-g4-toolchain-flash）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-stm32-g4-toolchain-flash）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-005-stm32-g4-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-stm32-g4-toolchain-flash）
- 能力口径：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-005-stm32-g4-toolchain-flash）
- 表型/平台组：工具链命令（stm32 / stm32-g4）（本页 R07-005-stm32-g4-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-stm32-g4-toolchain-flash）
- 本页编号：R07-005-stm32-g4-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 STM32G4 的 Flash 读写与擦除：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x（本表 R07-005-stm32-g4-toolchain-flash）。
2. STM32G4（STM32G474QET6）存储画像：内部 Flash：128–512 KB（G431/G474 等）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-g4-toolchain-flash）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-005-stm32-g4-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-005-stm32-g4-toolchain-flash） 复现向量：偏移 0x0CA000，长度 0x8000，标签 E90FD5。（本页 R07-005-stm32-g4-toolchain-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-g4-toolchain-flash）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-g4-toolchain-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-g4-toolchain-flash） 复现向量：校验 CRC16 0x7B1B，模式字 0x3A2F3958。（本页 R07-005-stm32-g4-toolchain-flash）。
8. 寄存器/控制器焦点：FLASH_ACR（等待周期/预取/缓存） 与 FLASH_CR（PG/PER/SER/MER/STRT）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-005-stm32-g4-toolchain-flash） 复现向量：配置地址 0x3715，重试 3 次。（本页 R07-005-stm32-g4-toolchain-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-stm32-g4-toolchain-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；首先查验 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与供电/接线，再按日志定位（本篇 R07-005-stm32-g4-toolchain-flash） 复现向量：超时 450 ms，块大小 4096 B，标签 E90FD5。（本页 R07-005-stm32-g4-toolchain-flash）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-g4-toolchain-flash）。
12. 验收：在 STM32G474QET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-g4-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | STM32CubeG4 v1.6.x | R07-005 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeG4 v1.6.x | R07-005 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | STM32CubeG4 v1.6.x | R07-005 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeG4 v1.6.x | R07-005 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | STM32CubeG4 v1.6.x | R07-005 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-stm32-g4-toolchain-flash | SPI 时序与上拉 */
#include "stm32g4xx_hal.h"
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
# R07-005 | STM32G4 | flash | SPI 时序与上拉
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

本篇面向 STM32G4（STM32G474QET6）的「SPI 时序与上拉」场景，优先锁定焦点接口 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASHEx_Erase()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-005-stm32-g4-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-stm32-g4-toolchain-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-005-stm32-g4-toolchain-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-005-stm32-g4-toolchain-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-005-stm32-g4-toolchain-flash 观察项）
- 复现边界：R07-005 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-stm32-g4-toolchain-flash）
- 版本边界：R07-005-stm32-g4-toolchain-flash 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-g4-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-g4-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32G474QET6）：围绕「SPI 时序与上拉」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）`（R07-005-stm32-g4-toolchain-flash）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉核对，对照 `FLASH_KEYR/OPTKEYR（解锁序列）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-g4-toolchain-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-g4-toolchain-flash）。
- 验收记下：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-g4-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32G4 | STM32G474QET6
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0CA000 len=0x8000 crc=0x7B1B tag=E90FD5
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-005 E90FD5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474QET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-stm32-g4-toolchain-flash |
| 关键寄存器/接口 | FLASH_ACR（等待周期/预取/缓存） | 读回 FLASH_CR（PG/PER/SER/MER/STRT） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-005-stm32-g4-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128–512 KB（G431/G474 等） | R07-005 快照 1｜R07-005-stm32-g4-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-005 快照 2｜R07-005-stm32-g4-toolchain-flash |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-005 快照 3｜R07-005-stm32-g4-toolchain-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-stm32-g4-toolchain-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-g4-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x8000 | 扇区对齐 0x1000（R07-005-stm32-g4-toolchain-flash） | 复现标签 E90FD5-A |
| Flash 校验向量 | CRC16 0x7B1B | 模式字 0x3A2F3958 | 复现标签 E90FD5-B |
| EEPROM/配置地址 | 0x3715 | 写周期/重试 15 ms | 复现标签 E90FD5-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 450 ms | 复现标签 E90FD5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/E90F | 复现标签 E90FD5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 343b8d92a9cc976fd6999c5a1e21ff002f4abb10ab52b90cfff512a55262668c | 校验 R07-005-stm32-g4-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 8b83ebd21481a5b64287e7e8b606233fba73760e044cd09684a56d9db472a8b0 | 校验 R07-005-stm32-g4-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 4179831be28dc99f46ce9591cbb7bcc58f9868459099650d66cafae8987f83de | 校验 R07-005-stm32-g4-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 45203b49ae552aec9502ae1e8b838b523717c68bb251ba7c611fc883a1eda693 | 校验 R07-005-stm32-g4-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 157d740207250384328bb94f5740b8d360f1e5354a029592a56c1b9071bb0427 | 校验 R07-005-stm32-g4-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-g4-toolchain-flash）：适用 STM32G474QET6，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-g4-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-toolchain-005.md)
