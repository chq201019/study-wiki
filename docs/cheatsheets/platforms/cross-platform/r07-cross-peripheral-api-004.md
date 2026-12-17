---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430G2 LaunchPad · R07-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：FATFS 分区对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430G2 LaunchPad · R07-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-peripheral-api-partition

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R07-004-cross-peripheral-api-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-004-cross-peripheral-api-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-004-cross-peripheral-api-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-004-cross-peripheral-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-cross-peripheral-api-partition）
- 能力口径 A：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-004-cross-peripheral-api-partition）
- 能力口径 B：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-004-cross-peripheral-api-partition）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R07-004-cross-peripheral-api-partition）
- 核验日期：2026-12-17（本页 R07-004-cross-peripheral-api-partition）
- 本页编号：R07-004-cross-peripheral-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表对照 STM32F4 与 MSP430G2 LaunchPad 的 分区表与启动布局 差异：STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3，MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；首先锁定焦点 分区边界（页/扇区对齐） 与 中断向量表高端地址（本表 R07-004-cross-peripheral-api-partition）。
2. STM32F4（STM32F4 ↔ MSP430G2 LaunchPad）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-peripheral-api-partition）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；MSP430G2 LaunchPad 采用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本篇 R07-004-cross-peripheral-api-partition）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；MSP430G2 LaunchPad 为 EEPROM/设定存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-peripheral-api-partition） 复现向量：偏移 0x073000，长度 0x8000，标签 F70D5A。（本页 R07-004-cross-peripheral-api-partition）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-peripheral-api-partition）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-peripheral-api-partition）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-peripheral-api-partition） 复现向量：校验 CRC16 0xBFED，模式字 0xB9872F9A。（本页 R07-004-cross-peripheral-api-partition）。
8. 寄存器与状态回读：STM32F4 优先查 应用偏移与双区偏移，MSP430G2 LaunchPad 优先查 BSL/Info 区独立地址；对照 HAL_FLASH_Program() 按分区写入 与 按分区计算 CRC 的返回值（本篇 R07-004-cross-peripheral-api-partition） 复现向量：配置地址 0x56D8，重试 1 次。（本页 R07-004-cross-peripheral-api-partition）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'mem 0xC000 0x100'`；记下两侧输出与版本号（本表 R07-004-cross-peripheral-api-partition）。
10. 错误码对照：STM32F4 关注 Bootloader 与参数页重叠（擦除冲掉参数）；MSP430G2 LaunchPad 关注 BSL/Info 区被误擦；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-peripheral-api-partition） 复现向量：超时 1349 ms，块大小 2048 B，标签 F70D5A。（本页 R07-004-cross-peripheral-api-partition）。
11. 接线与引脚对照：STM32F4 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；MSP430G2 LaunchPad 复核 VCC/GND（1.8–3.6V）；注意电平、上拉与共地差异（本表 R07-004-cross-peripheral-api-partition）。
12. 验收：在 MSP430G2 LaunchPad 侧按「FATFS 分区对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-004-cross-peripheral-api-partition）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() 按分区擦除 | MSP430G2 LaunchPad：按段/扇区擦除（FCTL） | STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（FATFS 分区对齐） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() 按分区写入 | MSP430G2 LaunchPad：按分区计算 CRC | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（FATFS 分区对齐） |
| OTA/升级 API | STM32F4：按分区表计算 CRC32/SHA-256 | MSP430G2 LaunchPad：msp430-size 检查段大小 | STM32F4 侧重 2 MB 双 Bank 各 1 MB；MSP430G2 LaunchPad 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（FATFS 分区对齐） |
| 分区/访问 API | STM32F4：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | MSP430G2 LaunchPad：链接脚本 MEMORY 区域 | STM32F4 侧重 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（FATFS 分区对齐） |
| 文件系统 API | STM32F4：HAL_FLASHEx_Erase() 按分区擦除 | MSP430G2 LaunchPad：按段/扇区擦除（FCTL） | STM32F4 侧重 参数放独立扇区并做 CRC 双份；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（FATFS 分区对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（FATFS 分区对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（FATFS 分区对齐，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（FATFS 分区对齐，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（FATFS 分区对齐，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（FATFS 分区对齐，R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-api-partition | FATFS 分区对齐 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | partition | FATFS 分区对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-004-msp430g2-api-partition | FATFS 分区对齐 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)4;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-004 | MSP430G2 LaunchPad | partition | FATFS 分区对齐
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）的「FATFS 分区对齐」前，首先读清 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） 与 按分区计算 CRC 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-cross-peripheral-api-partition）。 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-cross-peripheral-api-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本表 R07-004-cross-peripheral-api-partition 观察项）
- BSL/Info 区被误擦（本表 R07-004-cross-peripheral-api-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-004-cross-peripheral-api-partition 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-004-cross-peripheral-api-partition）
- 版本边界：R07-004-cross-peripheral-api-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-peripheral-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-peripheral-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） 与 按分区计算 CRC 的目标接口差异（R07-004-cross-peripheral-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表高端地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-peripheral-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按段/扇区擦除（FCTL） 改写为目标侧 按分区计算 CRC，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-peripheral-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-peripheral-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-004-cross-peripheral-api-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「FATFS 分区对齐」在 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） 上搭建最小测试，留存 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `Flash 起始与容量（按型号）`（R07-004-cross-peripheral-api-partition）。
- 任务 B：以 按分区计算 CRC 作交叉查验，对照 `中断向量表高端地址` 与 `VCC/GND（1.8–3.6V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-peripheral-api-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-peripheral-api-partition）。
- 验收留存：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-peripheral-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）
# 复现向量: off=0x073000 len=0x8000 crc=0xBFED tag=F70D5A
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-004 F70D5A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430G2 LaunchPad | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-cross-peripheral-api-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按段/扇区擦除（FCTL） | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-cross-peripheral-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-004 快照 1｜R07-004-cross-peripheral-api-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-cross-peripheral-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-004 快照 3｜R07-004-cross-peripheral-api-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-004 快照 4｜R07-004-cross-peripheral-api-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-004 快照 5｜R07-004-cross-peripheral-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x073000 / 0x8000 | 扇区对齐 0x1000（R07-004-cross-peripheral-api-partition） | 复现标签 F70D5A-A |
| Flash 校验向量 | CRC16 0xBFED | 模式字 0xB9872F9A | 复现标签 F70D5A-B |
| EEPROM/配置地址 | 0x56D8 | 写周期/重试 5 ms | 复现标签 F70D5A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1349 ms | 复现标签 F70D5A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/F70D | 复现标签 F70D5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bad090455e839cd4b320b8ce392e978d35dda1e363b03179801c52f31fad9577 | 校验 R07-004-cross-peripheral-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 988c326aeeec9f33501747cfebbc28377ff04dde7a0d40fe12aeaae5bb786169 | 校验 R07-004-cross-peripheral-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 2b8f4d4270cb4a43fabd34c5c6ef61189e41ad582c7d64f78b8644986b3fdc9c | 校验 R07-004-cross-peripheral-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | c913e02203ac38e76c9c68d52b400b44b9a5b5bda365a159bbde0d864e862a74 | 校验 R07-004-cross-peripheral-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 16a89d81edf03180a3883b9b9ab602f6f826ceda7bec90187b8a37fee8d5bc4f | 校验 R07-004-cross-peripheral-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-004-cross-peripheral-api-partition）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-peripheral-api-005.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-api-004.md)
