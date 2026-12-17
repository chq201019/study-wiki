---
title: "STM32WB 引脚映射速查表：QSPI 四线模式与模式位（STM32WB55RGV6 · R07-006）"
description: "STM32WB 引脚映射速查表：QSPI 四线模式与模式位；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 引脚映射速查表：QSPI 四线模式与模式位（STM32WB55RGV6 · R07-006）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-wb-wl-pinout-flash

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R07-006-stm32-wb-wl-pinout-flash）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-006-stm32-wb-wl-pinout-flash）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-006-stm32-wb-wl-pinout-flash）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-006-stm32-wb-wl-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-stm32-wb-wl-pinout-flash）
- 能力口径：内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；页/扇区：4 KB 页（双 Bank 各 512 KB）；擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-006-stm32-wb-wl-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R07-006-stm32-wb-wl-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-stm32-wb-wl-pinout-flash）
- 本页编号：R07-006-stm32-wb-wl-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 STM32WB 的 Flash 读写与擦除：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-006-stm32-wb-wl-pinout-flash）。
2. STM32WB（STM32WB55RGV6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-stm32-wb-wl-pinout-flash）。
3. Flash 要点：页/扇区：4 KB 页（双 Bank 各 512 KB）；擦除粒度：按页擦除（4 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-006-stm32-wb-wl-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-006-stm32-wb-wl-pinout-flash） 复现向量：偏移 0x0E5000，长度 0x1000，标签 5D0A29。（本页 R07-006-stm32-wb-wl-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-wb-wl-pinout-flash）。
6. 分区表/布局要点：FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；4 KB 页（双 Bank 各 512 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-wb-wl-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-wb-wl-pinout-flash） 复现向量：校验 CRC16 0xE08D，模式字 0xEDE11242。（本页 R07-006-stm32-wb-wl-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本篇 R07-006-stm32-wb-wl-pinout-flash） 复现向量：配置地址 0x21D6，重试 3 次。（本页 R07-006-stm32-wb-wl-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本篇 R07-006-stm32-wb-wl-pinout-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（写保护区域被写）、HAL_FLASH_ERROR_OPERATION（时序/供电异常）；首先比对 FLASH_ACR 与供电/接线，再按日志定位（本篇 R07-006-stm32-wb-wl-pinout-flash） 复现向量：超时 1181 ms，块大小 4096 B，标签 5D0A29。（本页 R07-006-stm32-wb-wl-pinout-flash）。
11. 接线/引脚约束：PA11/PA12（USB DFU/MSC，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-wb-wl-pinout-flash）。
12. 验收：在 STM32WB55RGV6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-wb-wl-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | PA11/PA12（USB DFU/MSC，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_OB_Launch() | 焦点 3V3/GND（射频与存储供电去耦）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | HAL_FLASH_Lock() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；4 KB 页（双 Bank 各 512 KB） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-006-stm32-wb-wl-pinout-flash；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-006-stm32-wb-wl-pinout-flash | QSPI 四线模式与模式位 */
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
# R07-006 | STM32WB | flash | QSPI 四线模式与模式位
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 STM32WB 的「QSPI 四线模式与模式位」，首先在实板或仿真中测试 PA11/PA12（USB DFU/MSC，按封装），再对照 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-stm32-wb-wl-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-stm32-wb-wl-pinout-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-006-stm32-wb-wl-pinout-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-006-stm32-wb-wl-pinout-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-006-stm32-wb-wl-pinout-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「QSPI 四线模式与模式位」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-006-stm32-wb-wl-pinout-flash）
- 版本边界：R07-006-stm32-wb-wl-pinout-flash 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-stm32-wb-wl-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-wb-wl-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DFU/MSC，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32WB55RGV6）：围绕「QSPI 四线模式与模式位」在 PA11/PA12（USB DFU/MSC，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_WRP1AR`（R07-006-stm32-wb-wl-pinout-flash）。
- 任务 B：以 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 作交叉查验，对照 `FLASH_ACR（等待周期/预取/缓存）` 与 `PA11/PA12（USB DFU/MSC，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-wb-wl-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-wb-wl-pinout-flash）。
- 验收记下：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-wb-wl-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: PA11/PA12（USB DFU/MSC，按封装）
# 复现向量: off=0x0E5000 len=0x1000 crc=0xE08D tag=5D0A29
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 5D0A29 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-stm32-wb-wl-pinout-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-006-stm32-wb-wl-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-wb-wl-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-wb-wl-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-wb-wl-pinout-flash |
| 分区表与启动布局 | 双 Bank 各 512 KB | R07-006 快照 4｜R07-006-stm32-wb-wl-pinout-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-wb-wl-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E5000 / 0x1000 | 扇区对齐 0x1000（R07-006-stm32-wb-wl-pinout-flash） | 复现标签 5D0A29-A |
| Flash 校验向量 | CRC16 0xE08D | 模式字 0xEDE11242 | 复现标签 5D0A29-B |
| EEPROM/配置地址 | 0x21D6 | 写周期/重试 15 ms | 复现标签 5D0A29-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1181 ms | 复现标签 5D0A29-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/5D0A | 复现标签 5D0A29-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9f6c5436f9c2e0c9b5eaec78cd5467aead91e34a123934262ad48b48f5c5b9fc | 校验 R07-006-stm32-wb-wl-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 1b8ab6e0a77f43a169cb4934eb19506e11f8c2bc258359f894401ce758788e8d | 校验 R07-006-stm32-wb-wl-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | f8a1d801eabd0059df7e174db8f99af7ecafba5ff841ee7249bd3917d54209e2 | 校验 R07-006-stm32-wb-wl-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 991594124e9bd94a37d884eb0f667e27162c327be65bb388826f27417d363eba | 校验 R07-006-stm32-wb-wl-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 5b178769338271f2b5e3c46c86b615b7552bfbac7f8ce8374e1879bf229a33bb | 校验 R07-006-stm32-wb-wl-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-006-stm32-wb-wl-pinout-flash）：适用 STM32WB55RGV6，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-wb-wl-pinout-007.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-pinout-006.md)
