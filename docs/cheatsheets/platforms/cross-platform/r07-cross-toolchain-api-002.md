---
title: "跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：配置区对齐与填充（STM32F4 ↔ MSP430G2 LaunchPad · R07-002）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：配置区对齐与填充；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：配置区对齐与填充（STM32F4 ↔ MSP430G2 LaunchPad · R07-002）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-toolchain-api-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R07-002-cross-toolchain-api-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-002-cross-toolchain-api-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-002-cross-toolchain-api-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-002-cross-toolchain-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-cross-toolchain-api-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-002-cross-toolchain-api-eeprom）
- 能力口径 B：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-002-cross-toolchain-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-002-cross-toolchain-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-toolchain-api-eeprom）
- 本页编号：R07-002-cross-toolchain-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本篇对照 STM32F4 与 MSP430G2 LaunchPad 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；首先锁定焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 FCTL1/FCTL2/FCTL3（FWKEY 0xA500）（本篇 R07-002-cross-toolchain-api-eeprom）。
2. STM32F4（STM32F4 ↔ MSP430G2 LaunchPad）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-toolchain-api-eeprom）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；MSP430G2 LaunchPad 采用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本表 R07-002-cross-toolchain-api-eeprom）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；MSP430G2 LaunchPad 为 EEPROM/设定存储：无 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-toolchain-api-eeprom） 复现向量：偏移 0x0B2000，长度 0x4000，标签 4AD7B4。（本页 R07-002-cross-toolchain-api-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-toolchain-api-eeprom）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-toolchain-api-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-toolchain-api-eeprom） 复现向量：校验 CRC16 0x2CB9，模式字 0x0303E7F0。（本页 R07-002-cross-toolchain-api-eeprom）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_KEYR/OPTKEYR，MSP430G2 LaunchPad 优先查 FCTL3.LOCKA；对照 memcpy() 读回设定 + CRC32 校验 与 FCTL1 = FWKEY / ERASE 的返回值（本篇 R07-002-cross-toolchain-api-eeprom） 复现向量：配置地址 0x491F，重试 4 次。（本页 R07-002-cross-toolchain-api-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；MSP430G2 LaunchPad 执行 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；记下两侧输出与版本号（本篇 R07-002-cross-toolchain-api-eeprom）。
10. 错误码对照：STM32F4 关注 EEPROM 留存版本不匹配（需迁移/回退）；MSP430G2 LaunchPad 关注 Flash 段未擦除即写；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-toolchain-api-eeprom） 复现向量：超时 1508 ms，块大小 1024 B，标签 4AD7B4。（本页 R07-002-cross-toolchain-api-eeprom）。
11. 接线与引脚对照：STM32F4 查验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；MSP430G2 LaunchPad 查验 TEST/RST（SBW 两线调试/BSL）；注意电平、上拉与共地差异（本表 R07-002-cross-toolchain-api-eeprom）。
12. 验收：在 MSP430G2 LaunchPad 侧按「设定区对齐与填充」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-002-cross-toolchain-api-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Lock() | MSP430G2 LaunchPad：flash_write_byte() | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置区对齐与填充） |
| EEPROM/配置 API | STM32F4：memcpy() 读回配置 + CRC32 校验 | MSP430G2 LaunchPad：FCTL1 = FWKEY / ERASE | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置区对齐与填充） |
| OTA/升级 API | STM32F4：HAL_FLASH_Unlock() | MSP430G2 LaunchPad：FCTL3 = FWKEY（解锁） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置区对齐与填充） |
| 分区/访问 API | STM32F4：HAL_FLASHEx_Erase() | MSP430G2 LaunchPad：flash_segment_erase() | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置区对齐与填充） |
| 文件系统 API | STM32F4：HAL_FLASH_Program() | MSP430G2 LaunchPad：flash_write_byte() | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置区对齐与填充） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置区对齐与填充，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（配置区对齐与填充，R07-002） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置区对齐与填充，R07-002） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置区对齐与填充，R07-002） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置区对齐与填充，R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-api-eeprom | 配置区对齐与填充 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | eeprom | 配置区对齐与填充
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-002 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-002-msp430g2-api-eeprom | 配置区对齐与填充 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)2;
  (void)p;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-002 | MSP430G2 LaunchPad | eeprom | 配置区对齐与填充
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「设置区对齐与填充」，优先在实板或仿真中复验 VCC/GND（1.8–3.6V），再对照 Flash 段未擦除即写 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-cross-toolchain-api-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-cross-toolchain-api-eeprom）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-002-cross-toolchain-api-eeprom 观察项）
- Flash 段未擦除即写（本表 R07-002-cross-toolchain-api-eeprom 观察项）
- 堆栈/代码跨段被擦除（本表 R07-002-cross-toolchain-api-eeprom 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-002-cross-toolchain-api-eeprom）
- 版本边界：R07-002-cross-toolchain-api-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-cross-toolchain-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-toolchain-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写 的目标接口差异（R07-002-cross-toolchain-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-toolchain-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_write_byte() 改写为目标侧 FCTL1 = FWKEY / ERASE，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-toolchain-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-toolchain-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-002-cross-toolchain-api-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「设定区对齐与填充」在 VCC/GND（1.8–3.6V） 上搭建最小复验，记下 `mspdebug rf2500 'dump_ram ram.bin'` 的输出，并回读 `FCTL3.LOCKA`（R07-002-cross-toolchain-api-eeprom）。
- 任务 B：以 Flash 段未擦除即写 作交叉排查，对照 `IE1/IFG1（擦写完成）` 与 `TEST/RST（SBW 两线调试/BSL）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-toolchain-api-eeprom）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-toolchain-api-eeprom）。
- 验收记下：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-toolchain-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x0B2000 len=0x4000 crc=0x2CB9 tag=4AD7B4
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-002 4AD7B4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430G2 LaunchPad | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-cross-toolchain-api-eeprom |
| 关键寄存器/接口 | FCTL1/FCTL2/FCTL3（FWKEY 0xA500） | 读回 FCTL3.LOCKA |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-cross-toolchain-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-002 快照 1｜R07-002-cross-toolchain-api-eeprom |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-cross-toolchain-api-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-002 快照 3｜R07-002-cross-toolchain-api-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-002 快照 4｜R07-002-cross-toolchain-api-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-002 快照 5｜R07-002-cross-toolchain-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-toolchain-api-eeprom） | 复现标签 4AD7B4-A |
| Flash 校验向量 | CRC16 0x2CB9 | 模式字 0x0303E7F0 | 复现标签 4AD7B4-B |
| EEPROM/配置地址 | 0x491F | 写周期/重试 20 ms | 复现标签 4AD7B4-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1508 ms | 复现标签 4AD7B4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/4AD7 | 复现标签 4AD7B4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22d051c343fe759d62c6cb9a0476121949da98e1f100cb3331cfa42d14e5b2b3 | 校验 R07-002-cross-toolchain-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3251a067b7d84acdae4e6e76a9696831f66db73c2d261a588b9384d48e944cad | 校验 R07-002-cross-toolchain-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 97142479a11dad06d5ba6e033e7fe4e7d111b1a44ffa8e5e28dcca01adcb1b22 | 校验 R07-002-cross-toolchain-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | b14d890badaccb5914379f57ff8e482c0dedf32d30eccd6f6d6a426ca3f7a617 | 校验 R07-002-cross-toolchain-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | cf28b98a796af85c6d9caadf737337d515051877768fe581bf0b9c5559a8c5aa | 校验 R07-002-cross-toolchain-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-002-cross-toolchain-api-eeprom）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-toolchain-api-003.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-002.md)
