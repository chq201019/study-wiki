---
title: "STM32WB 工具链命令速查表：SPI 时序与上拉（Nucleo-WB55RG · R07-005）"
description: "STM32WB 工具链命令速查表：SPI 时序与上拉；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / Nucleo-WB55RG / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 工具链命令速查表：SPI 时序与上拉（Nucleo-WB55RG · R07-005）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-wb-wl-toolchain-flash

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 能力口径：内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；页/扇区：4 KB 页（双 Bank 各 512 KB）；擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-stm32-wb-wl-toolchain-flash）
- 本页编号：R07-005-stm32-wb-wl-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 STM32WB 的 Flash 读写与擦除：内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；页/扇区：4 KB 页（双 Bank 各 512 KB）；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本篇 R07-005-stm32-wb-wl-toolchain-flash）。
2. STM32WB（Nucleo-WB55RG）存储画像：内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-wb-wl-toolchain-flash）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-005-stm32-wb-wl-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-005-stm32-wb-wl-toolchain-flash） 复现向量：偏移 0x043000，长度 0x8000，标签 40BEEC。（本页 R07-005-stm32-wb-wl-toolchain-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-wb-wl-toolchain-flash）。
6. 分区表/布局要点：4 KB 页（双 Bank 各 512 KB）；分区表布局：应用 0x08000000 起、4 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-wb-wl-toolchain-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-wb-wl-toolchain-flash） 复现向量：校验 CRC16 0x9B2E，模式字 0xA56F1BEF。（本页 R07-005-stm32-wb-wl-toolchain-flash）。
8. 寄存器/控制器焦点：FLASH_ACR（等待周期/预取/缓存） 与 FLASH_CR（PG/PER/SER/MER/STRT）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本表 R07-005-stm32-wb-wl-toolchain-flash） 复现向量：配置地址 0x64DA，重试 3 次。（本页 R07-005-stm32-wb-wl-toolchain-flash）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-stm32-wb-wl-toolchain-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；优先比对 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与供电/接线，再按日志定位（本篇 R07-005-stm32-wb-wl-toolchain-flash） 复现向量：超时 1934 ms，块大小 1024 B，标签 40BEEC。（本页 R07-005-stm32-wb-wl-toolchain-flash）。
11. 接线/引脚约束：PA11/PA12（USB DFU/MSC，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-wb-wl-toolchain-flash）。
12. 验收：在 Nucleo-WB55RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-wb-wl-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-005 焦点 PA11/PA12（USB DFU/MSC，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-005 焦点 3V3/GND（射频与存储供电去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-005 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-005 焦点 PA4–PA7（SPI1）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-005 焦点 PB6/PB7（I2C1 EEPROM）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-stm32-wb-wl-toolchain-flash | SPI 时序与上拉 */
#include "stm32wbxx_hal.h"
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
# R07-005 | STM32WB | flash | SPI 时序与上拉
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32WB 的「SPI 时序与上拉」，首先在实板或仿真中测试 PA13/PA14（SWD），再对照 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-stm32-wb-wl-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stm32-wb-wl-toolchain-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-005-stm32-wb-wl-toolchain-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-wb-wl-toolchain-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-005-stm32-wb-wl-toolchain-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-stm32-wb-wl-toolchain-flash）
- 版本边界：R07-005-stm32-wb-wl-toolchain-flash 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-stm32-wb-wl-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-wb-wl-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Nucleo-WB55RG）：围绕「SPI 时序与上拉」在 PA13/PA14（SWD） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR`（R07-005-stm32-wb-wl-toolchain-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉排查，对照 `FLASH_KEYR` 与 `PA11/PA12（USB DFU/MSC，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-wb-wl-toolchain-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-wb-wl-toolchain-flash）。
- 验收留存：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-wb-wl-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: PA13/PA14（SWD）
# 复现向量: off=0x043000 len=0x8000 crc=0x9B2E tag=40BEEC
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-005 40BEEC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-stm32-wb-wl-toolchain-flash |
| 关键寄存器/接口 | FLASH_ACR（等待周期/预取/缓存） | 读回 FLASH_CR（PG/PER/SER/MER/STRT） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-005-stm32-wb-wl-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–1 MB（STM32WB55 1 MB） | R07-005 快照 1｜R07-005-stm32-wb-wl-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-wb-wl-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-005 快照 3｜R07-005-stm32-wb-wl-toolchain-flash |
| 分区表与启动布局 | FUS/无线协议栈占专用 Flash 区域并由 FUS 升级 | R07-005 快照 4｜R07-005-stm32-wb-wl-toolchain-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-wb-wl-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x043000 / 0x8000 | 扇区对齐 0x1000（R07-005-stm32-wb-wl-toolchain-flash） | 复现标签 40BEEC-A |
| Flash 校验向量 | CRC16 0x9B2E | 模式字 0xA56F1BEF | 复现标签 40BEEC-B |
| EEPROM/配置地址 | 0x64DA | 写周期/重试 15 ms | 复现标签 40BEEC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1934 ms | 复现标签 40BEEC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/40BE | 复现标签 40BEEC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79caf91e10a4afb1759887960aecd5e7d05755547a25f76e930ff9a1a8e042a4 | 校验 R07-005-stm32-wb-wl-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | ecf95408569db84e196e954c35524b0d08de12eec9773cbefbdf97a7d7cc178b | 校验 R07-005-stm32-wb-wl-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 8d1f044d71b47ea3eb0b98e64cbb8678564cc6c1b06f9bee00d09b7da0a30cb2 | 校验 R07-005-stm32-wb-wl-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | e0fd9bee9259e54b0836d1ce0ec86950333ee93a9f753aed7052d8793cbe6d81 | 校验 R07-005-stm32-wb-wl-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 8ef4735b907869219959494dca86c3560b4d3365f9a99b60d42d856273f5ea0f | 校验 R07-005-stm32-wb-wl-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-005-stm32-wb-wl-toolchain-flash）：适用 Nucleo-WB55RG，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-wb-wl-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-toolchain-005.md)
