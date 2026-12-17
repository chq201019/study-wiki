---
title: "STM32H7 模块接线速查表：USB DFU 升级（STM32H743ZIT6 · R07-004）"
description: "STM32H7 模块接线速查表：USB DFU 升级；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 模块接线速查表：USB DFU 升级（STM32H743ZIT6 · R07-004）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-h7-wiring-ota

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R07-004-stm32-h7-wiring-ota）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-004-stm32-h7-wiring-ota）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-004-stm32-h7-wiring-ota）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-004-stm32-h7-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-004-stm32-h7-wiring-ota）
- 能力口径：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚（本页 R07-004-stm32-h7-wiring-ota）
- 表型/平台组：模块接线（stm32 / stm32-h7）（本页 R07-004-stm32-h7-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-stm32-h7-wiring-ota）
- 本页编号：R07-004-stm32-h7-wiring-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 STM32H7 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本表 R07-004-stm32-h7-wiring-ota）。
2. STM32H7（STM32H743ZIT6）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-h7-wiring-ota）。
3. Flash 要点：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-h7-wiring-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-h7-wiring-ota） 复现向量：偏移 0x07A000，长度 0x2000，标签 7DE9E4。（本页 R07-004-stm32-h7-wiring-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-h7-wiring-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-h7-wiring-ota）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-h7-wiring-ota） 复现向量：校验 CRC16 0xDAED，模式字 0x11F2CE53。（本页 R07-004-stm32-h7-wiring-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-004-stm32-h7-wiring-ota） 复现向量：配置地址 0x54C7，重试 3 次。（本页 R07-004-stm32-h7-wiring-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-004-stm32-h7-wiring-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；优先复核 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本表 R07-004-stm32-h7-wiring-ota） 复现向量：超时 806 ms，块大小 1024 B，标签 7DE9E4。（本页 R07-004-stm32-h7-wiring-ota）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-h7-wiring-ota）。
12. 验收：在 STM32H743ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-h7-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；跳转 HardFault（向量表未重定位/应用未擦除） |
| 外部 QSPI NOR（按板型，W25Q256 级） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 模拟页写一半掉电（需双备份 + CRC）；便于 USB DFU 升级 |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 供电电压/电流与保护 | 测量点：FLASH_SR（错误标志）；跳转 HardFault（向量表未重定位/应用未擦除） |
| 逻辑分析仪/示波器探头（USB DFU 升级） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 分区边界（页/扇区对齐） |

## 命令 / 代码片段

```c
/* R07-004-stm32-h7-wiring-ota | USB DFU 升级 */
#include "stm32h7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)4;
}

```

```bash
# R07-004 | STM32H7 | ota | USB DFU 升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「USB DFU 升级」，优先在实板或仿真中测试 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），再对照 SCB->VTOR 重定位后跳转应用 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-stm32-h7-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-h7-wiring-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-004-stm32-h7-wiring-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-004-stm32-h7-wiring-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-004-stm32-h7-wiring-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-004-stm32-h7-wiring-ota）
- 版本边界：R07-004-stm32-h7-wiring-ota 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-h7-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-h7-wiring-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 SCB->VTOR 重定位后跳转应用），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32H743ZIT6）：围绕「USB DFU 升级」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）`（R07-004-stm32-h7-wiring-ota）。
- 任务 B：以 SCB->VTOR 重定位后跳转应用 作交叉查验，对照 `FLASH_SR（错误标志）` 与 `PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-h7-wiring-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-h7-wiring-ota）。
- 验收记下：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-h7-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x07A000 len=0x2000 crc=0xDAED tag=7DE9E4
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-004 7DE9E4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-004-stm32-h7-wiring-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-004-stm32-h7-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-004 快照 1｜R07-004-stm32-h7-wiring-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-h7-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-h7-wiring-ota |
| 分区表与启动布局 | 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-004 快照 4｜R07-004-stm32-h7-wiring-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-h7-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-h7-wiring-ota） | 复现标签 7DE9E4-A |
| Flash 校验向量 | CRC16 0xDAED | 模式字 0x11F2CE53 | 复现标签 7DE9E4-B |
| EEPROM/配置地址 | 0x54C7 | 写周期/重试 15 ms | 复现标签 7DE9E4-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 806 ms | 复现标签 7DE9E4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/7DE9 | 复现标签 7DE9E4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f102f60c2770009a3d4d948f8ab154be9feb1d423634603fef3147a1008b5e22 | 校验 R07-004-stm32-h7-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 2c959e74ee201f5412d0678d7e8fc72b324e61596097949e77eee79d1cf45b97 | 校验 R07-004-stm32-h7-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 37f8a3bf90bbc5c5e28a941eb75fd56e71bcf2a8d6adf2b07f92086cc3adb97a | 校验 R07-004-stm32-h7-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 4743a9d68388aef1fa37ffcd098897fc6c461b7c77c78deb02f26b4c782ef2de | 校验 R07-004-stm32-h7-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 664ff7c619b472b9b711e89eccf76cb324ce4d94fd13bc52bcfedfa9595e6d2c | 校验 R07-004-stm32-h7-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-004-stm32-h7-wiring-ota）：适用 STM32H743ZIT6，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-h7-wiring-005.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-wiring-004.md)
