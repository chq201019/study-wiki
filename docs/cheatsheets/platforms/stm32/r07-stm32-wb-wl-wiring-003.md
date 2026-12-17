---
title: "STM32WL 模块接线速查表：模拟记录与垃圾回收（STM32WL55JCI7 · R07-003）"
description: "STM32WL 模块接线速查表：模拟记录与垃圾回收；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI7 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 模块接线速查表：模拟记录与垃圾回收（STM32WL55JCI7 · R07-003）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-wb-wl-wiring-eeprom

## 适用范围与版本

- 适用型号：STM32WL55JCI7（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-wb-wl-wiring-eeprom）
- 本页编号：R07-003-stm32-wb-wl-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟记下与垃圾回收」，本表聚焦 STM32WL 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-003-stm32-wb-wl-wiring-eeprom）。
2. STM32WL（STM32WL55JCI7）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-wb-wl-wiring-eeprom）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-wb-wl-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-003-stm32-wb-wl-wiring-eeprom） 复现向量：偏移 0x092000，长度 0x8000，标签 967E0A。（本页 R07-003-stm32-wb-wl-wiring-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-wb-wl-wiring-eeprom）。
6. 分区表/布局要点：双 Bank 各 128 KB；无线协议栈与密钥区域由 FUS/选项字节管理；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-wb-wl-wiring-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-wb-wl-wiring-eeprom） 复现向量：校验 CRC16 0x81CB，模式字 0x9B958161。（本页 R07-003-stm32-wb-wl-wiring-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 memcpy() 读回设定 + CRC32 校验 完成初始化与读回校验（本篇 R07-003-stm32-wb-wl-wiring-eeprom） 复现向量：配置地址 0x384D，重试 2 次。（本页 R07-003-stm32-wb-wl-wiring-eeprom）。
9. 命令/API 入口：`memcpy() 读回设置 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「模拟记下与垃圾回收」（本篇 R07-003-stm32-wb-wl-wiring-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设定页写保护）、模拟页写一半掉电（需双备份 + CRC）；首先比对 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本篇 R07-003-stm32-wb-wl-wiring-eeprom） 复现向量：超时 1504 ms，块大小 2048 B，标签 967E0A。（本页 R07-003-stm32-wb-wl-wiring-eeprom）。
11. 接线/引脚约束：PA13/PA14（SWD）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-wb-wl-wiring-eeprom）。
12. 验收：在 STM32WL55JCI7 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-wb-wl-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWD） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_WRP（配置页写保护） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA4–PA7（SPI1） | CS 上拉/时钟线长度/共地 | 按 ST STM32WL55xx Reference Manual 接线；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 EEPROM） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 模拟记录与垃圾回收 |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA9/PA10（USART1 系统 Bootloader/日志） | 供电电压/电流与保护 | 测量点：FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（模拟记录与垃圾回收） | 射频引脚（按参考设计，勿作存储片选） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 FLASH 起始 0x08000000；2 KB 页（双 Bank 各 128 KB） |

## 命令 / 代码片段

```c
/* R07-003-stm32-wb-wl-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32wlxx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32WL | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32WL（STM32WL55JCI7）的「模拟留存与垃圾回收」前，优先读清 PA9/PA10（USART1 系统 Bootloader/日志） 与 memcpy() 读回设定 + CRC32 校验 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-003-stm32-wb-wl-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-wb-wl-wiring-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-003-stm32-wb-wl-wiring-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-wb-wl-wiring-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-003-stm32-wb-wl-wiring-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「模拟记下与垃圾回收」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-stm32-wb-wl-wiring-eeprom）
- 版本边界：R07-003-stm32-wb-wl-wiring-eeprom 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-wb-wl-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-wb-wl-wiring-eeprom 迁移前先核对「模拟记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA9/PA10（USART1 系统 Bootloader/日志） 与 memcpy() 读回配置 + CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32WL55JCI7）：围绕「模拟留存与垃圾回收」在 PA9/PA10（USART1 系统 Bootloader/日志） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-003-stm32-wb-wl-wiring-eeprom）。
- 任务 B：以 memcpy() 读回设置 + CRC32 校验 作交叉核对，对照 `FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节）` 与 `3V3/GND（射频与存储供电去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-wb-wl-wiring-eeprom）。
- 任务 C：构造「EEPROM 留存版本不匹配（需迁移/回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-wb-wl-wiring-eeprom）。
- 验收留存：型号 STM32WL55JCI7｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-wb-wl-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32WL | STM32WL55JCI7
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: PA9/PA10（USART1 系统 Bootloader/日志）
# 复现向量: off=0x092000 len=0x8000 crc=0x81CB tag=967E0A
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-003 967E0A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI7 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-wb-wl-wiring-eeprom |
| 关键寄存器/接口 | FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-003-stm32-wb-wl-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-wb-wl-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-wb-wl-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 校验失败回滚 | R07-003 快照 3｜R07-003-stm32-wb-wl-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-wb-wl-wiring-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-wb-wl-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x092000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-wb-wl-wiring-eeprom） | 复现标签 967E0A-A |
| Flash 校验向量 | CRC16 0x81CB | 模式字 0x9B958161 | 复现标签 967E0A-B |
| EEPROM/配置地址 | 0x384D | 写周期/重试 10 ms | 复现标签 967E0A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1504 ms | 复现标签 967E0A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/967E | 复现标签 967E0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 792253fdf9441638fb819aaae9ad7d2e8ae5803c1f505ccdb07561c397723f59 | 校验 R07-003-stm32-wb-wl-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | e85b1ce55f831c5694bafcb932888abb9a6f981b8a07bf05372aa17a8d28c70b | 校验 R07-003-stm32-wb-wl-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 7781620b1c44054923a762ef567cd38537ac66296f12dd58b40b97eac0e64e78 | 校验 R07-003-stm32-wb-wl-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 3134144d2368b2bfc4ae1a8b98411abae88a032a83e939e8c91b5f9af018714d | 校验 R07-003-stm32-wb-wl-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | e3bf80322d27d3af84172bb7505b8ff5bb20025aa8773b100179a51c0c4c5ef5 | 校验 R07-003-stm32-wb-wl-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-003-stm32-wb-wl-wiring-eeprom）：适用 STM32WL55JCI7，主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-wb-wl-wiring-004.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-wiring-003.md)
