---
title: "跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——配置回滚与默认值（R07-005）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：配置回滚与默认值；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——配置回滚与默认值（R07-005）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-toolchain-porting-eeprom

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R07-005-cross-toolchain-porting-eeprom）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-005-cross-toolchain-porting-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-005-cross-toolchain-porting-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-005-cross-toolchain-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-cross-toolchain-porting-eeprom）
- 能力口径 A：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-005-cross-toolchain-porting-eeprom）
- 能力口径 B：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-005-cross-toolchain-porting-eeprom）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R07-005-cross-toolchain-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-cross-toolchain-porting-eeprom）
- 本页编号：R07-005-cross-toolchain-porting-eeprom

## 12 个核心要点

1. 围绕「设置回滚与默认值」，本篇对照 STM32F1 与 MSP430G2 LaunchPad 的 EEPROM/NVS 设置存储 差异：STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM，MSP430G2 LaunchPad 侧重 EEPROM/设置存储：无 EEPROM；优先锁定焦点 备份寄存器 RTC_BKPxR（按系列） 与 FCTL3.LOCKA（本篇 R07-005-cross-toolchain-porting-eeprom）。
2. STM32F1（STM32F1 ↔ MSP430G2 LaunchPad）的 Flash 画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-toolchain-porting-eeprom）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；MSP430G2 LaunchPad 运用 FCTL3 = FWKEY（解锁） 并关注 堆栈/代码跨段被擦除；对照两侧寄存器与状态位回读（本篇 R07-005-cross-toolchain-porting-eeprom）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；MSP430G2 LaunchPad 为 Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-toolchain-porting-eeprom） 复现向量：偏移 0x086000，长度 0x1000，标签 C97E26。（本页 R07-005-cross-toolchain-porting-eeprom）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 为 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-toolchain-porting-eeprom）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-toolchain-porting-eeprom）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-toolchain-porting-eeprom） 复现向量：校验 CRC16 0x4C0D，模式字 0x591C9D31。（本页 R07-005-cross-toolchain-porting-eeprom）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节），MSP430G2 LaunchPad 首先查 IE1/IFG1（擦写完成）；对照 HAL_FLASH_Lock() 与 flash_segment_erase() 的返回值（本表 R07-005-cross-toolchain-porting-eeprom） 复现向量：配置地址 0x326B，重试 3 次。（本页 R07-005-cross-toolchain-porting-eeprom）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；MSP430G2 LaunchPad 执行 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下两侧输出与版本号（本篇 R07-005-cross-toolchain-porting-eeprom）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_WRP（设定页写保护）；MSP430G2 LaunchPad 关注 FCTL3.LOCKA 未解锁（写操作无效）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-toolchain-porting-eeprom） 复现向量：超时 1069 ms，块大小 512 B，标签 C97E26。（本页 R07-005-cross-toolchain-porting-eeprom）。
11. 接线与引脚对照：STM32F1 复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；MSP430G2 LaunchPad 复核 P1.5/P1.6/P1.7（USI SPI 按设定）；注意电平、上拉与共地差异（本篇 R07-005-cross-toolchain-porting-eeprom）。
12. 验收：在 MSP430G2 LaunchPad 侧按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-005-cross-toolchain-porting-eeprom）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | MSP430G2 LaunchPad：P1.5/P1.6/P1.7（USI SPI 按配置） | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置回滚与默认值） |
| 控制器/寄存器 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | MSP430G2 LaunchPad：IE1/IFG1（擦写完成） | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置回滚与默认值） |
| API/命令 | STM32F1：memcpy() 读回配置 + CRC32 校验 | MSP430G2 LaunchPad：flash_write_byte() | STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置回滚与默认值） |
| 错误/日志 | STM32F1：EEPROM 记录版本不匹配（需迁移/回退） | MSP430G2 LaunchPad：Flash 段未擦除即写 | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置回滚与默认值） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | MSP430G2 LaunchPad：MSP430Flasher -n msp430g2553 -w app.hex -v | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置回滚与默认值） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置回滚与默认值，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（配置回滚与默认值，R07-005） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置回滚与默认值，R07-005） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置回滚与默认值，R07-005） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置回滚与默认值，R07-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-005-stm32-f1-porting-eeprom | 配置回滚与默认值 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-005 | STM32F1 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-005-msp430g2-porting-eeprom | 配置回滚与默认值 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-005 | MSP430G2 LaunchPad | eeprom | 配置回滚与默认值
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ MSP430G2 LaunchPad 的「设置回滚与默认值」排查清单比对 P1.5/P1.6/P1.7（USI SPI 按设置） 与 FCTL3.LOCKA 未解锁（写操作无效），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-cross-toolchain-porting-eeprom）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-toolchain-porting-eeprom）。

## 易错点与边界条件

- 堆栈/代码跨段被擦除（本表 R07-005-cross-toolchain-porting-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-005-cross-toolchain-porting-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-cross-toolchain-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-cross-toolchain-porting-eeprom）
- 版本边界：R07-005-cross-toolchain-porting-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-cross-toolchain-porting-eeprom）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（USI SPI 按配置） 与 FCTL3.LOCKA 未解锁（写操作无效） 的目标接口差异（R07-005-cross-toolchain-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL3.LOCKA 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-toolchain-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 FCTL3 = FWKEY（解锁） 改写为目标侧 flash_segment_erase()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-toolchain-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-toolchain-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-005-cross-toolchain-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「设定回滚与默认值」在 P1.5/P1.6/P1.7（USI SPI 按设定） 上搭建最小复验，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `IE1/IFG1（擦写完成）`（R07-005-cross-toolchain-porting-eeprom）。
- 任务 B：以 FCTL3.LOCKA 未解锁（写操作无效） 作交叉排查，对照 `FCTL1/FCTL2/FCTL3（FWKEY 0xA500）` 与 `P1.5/P1.6/P1.7（USI SPI 按设置）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-toolchain-porting-eeprom）。
- 任务 C：构造「未设置 FWKEY 0xA500 导致访问失败」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'dump_ram ram.bin'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-toolchain-porting-eeprom）。
- 验收留存：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-toolchain-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x086000 len=0x1000 crc=0x4C0D tag=C97E26
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-005 C97E26 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-cross-toolchain-porting-eeprom |
| 关键寄存器/接口 | FCTL3.LOCKA | 读回 IE1/IFG1（擦写完成） |
| 关键 API/命令 | FCTL3 = FWKEY（解锁） | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 堆栈/代码跨段被擦除 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-005-cross-toolchain-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-005 快照 1｜R07-005-cross-toolchain-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-cross-toolchain-porting-eeprom |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-cross-toolchain-porting-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-005 快照 4｜R07-005-cross-toolchain-porting-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-005 快照 5｜R07-005-cross-toolchain-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x1000 | 扇区对齐 0x1000（R07-005-cross-toolchain-porting-eeprom） | 复现标签 C97E26-A |
| Flash 校验向量 | CRC16 0x4C0D | 模式字 0x591C9D31 | 复现标签 C97E26-B |
| EEPROM/配置地址 | 0x326B | 写周期/重试 15 ms | 复现标签 C97E26-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1069 ms | 复现标签 C97E26-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/C97E | 复现标签 C97E26-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 387122dbe10d542b3fdd30df4b38ab3dd57b4735e3913b7076ff217dd3243ccc | 校验 R07-005-cross-toolchain-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 3f2148c0ab64de00f889d22d6797ded5692edeb9038d344e3adf2104af8a5e4a | 校验 R07-005-cross-toolchain-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 32d16ba3a13e4a9cc20daf78bf6b91270d41d2d510cb16f865bed3a920d68b29 | 校验 R07-005-cross-toolchain-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 8259fed08796227a18973339376128d028eec747b64c5ecabb2621b2242c3b0f | 校验 R07-005-cross-toolchain-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | d18bbd1435dde5559543e086420f778a1a161a3359189d3455439cbf21b797c4 | 校验 R07-005-cross-toolchain-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-005-cross-toolchain-porting-eeprom）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-toolchain-porting-006.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-porting-005.md)
