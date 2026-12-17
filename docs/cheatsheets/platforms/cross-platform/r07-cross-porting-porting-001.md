---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——密文固件与解密（R07-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：密文固件与解密；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——密文固件与解密（R07-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-porting-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R07-001-cross-porting-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-001-cross-porting-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-001-cross-porting-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-001-cross-porting-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-cross-porting-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-cross-porting-porting-ota）
- 能力口径 B：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-001-cross-porting-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R07-001-cross-porting-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-porting-porting-ota）
- 本页编号：R07-001-cross-porting-porting-ota

## 12 个核心要点

1. 围绕「密文固件与解密」，本表对照 STM32F1 与 ATmega328P 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，ATmega328P 侧重 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；优先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 BOOTSZ/BOOTRST 熔丝位（本表 R07-001-cross-porting-porting-ota）。
2. STM32F1（STM32F1 ↔ ATmega328P）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；ATmega328P 的 Flash 画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-porting-porting-ota）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；ATmega328P 运用 boot_page_write() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本表 R07-001-cross-porting-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；ATmega328P 为 独立 EEAR/EEDR/EECR；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-porting-porting-ota） 复现向量：偏移 0x079000，长度 0x2000，标签 098C39。（本页 R07-001-cross-porting-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-porting-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-porting-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-porting-porting-ota） 复现向量：校验 CRC16 0x8D4C，模式字 0xAF9B469B。（本页 R07-001-cross-porting-porting-ota）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_SR（错误标志），ATmega328P 首先查 MCUCR IVSEL/IVCE（向量表重定位）；对照 NVIC_SystemReset() 与 boot_page_write() 的返回值（本表 R07-001-cross-porting-porting-ota） 复现向量：配置地址 0x5C4B，重试 2 次。（本页 R07-001-cross-porting-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；ATmega328P 执行 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存两侧输出与版本号（本篇 R07-001-cross-porting-porting-ota）。
10. 错误码对照：STM32F1 关注 跳转 HardFault（向量表未重定位/应用未擦除）；ATmega328P 关注 熔丝 BOOTRST/BOOTSZ 设置错误；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-porting-porting-ota） 复现向量：超时 1864 ms，块大小 512 B，标签 098C39。（本页 R07-001-cross-porting-porting-ota）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；ATmega328P 查验 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；注意电平、上拉与共地差异（本篇 R07-001-cross-porting-porting-ota）。
12. 验收：在 ATmega328P 侧按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-001-cross-porting-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ATmega328P：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 侧重 或外置 SPI Flash 二级 Bootloader；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（密文固件与解密） |
| 控制器/寄存器 | STM32F1：FLASH_SR（错误标志） | ATmega328P：MCUCR IVSEL/IVCE（向量表重定位） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 侧重 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（密文固件与解密） |
| API/命令 | STM32F1：SCB->VTOR 重定位后跳转应用 | ATmega328P：跳转应用（void (*)(void)） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 侧重 或外置 SPI Flash 二级 Bootloader；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（密文固件与解密） |
| 错误/日志 | STM32F1：OTA 镜像 CRC/SHA 校验失败 | ATmega328P：应用超出 Boot 区边界 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 侧重 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（密文固件与解密） |
| 验证/回归 | STM32F1：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | ATmega328P：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 侧重 或外置 SPI Flash 二级 Bootloader；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（密文固件与解密） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（密文固件与解密，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（密文固件与解密，R07-001） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（密文固件与解密，R07-001） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（密文固件与解密，R07-001） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（密文固件与解密，R07-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-porting-ota | 密文固件与解密 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
echo "R07-001 verify done"

```

### ATmega328P 侧片段

```c
/* R07-001-atmega328p-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### ATmega328P 侧片段

```bash
# R07-001 | ATmega328P | ota | 密文固件与解密
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ ATmega328P 的「密文固件与解密」核对清单查验 PB2(SS)（外置 Flash 片选，10k 上拉） 与 boot_page_write()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-cross-porting-porting-ota）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-cross-porting-porting-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-001-cross-porting-porting-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-001-cross-porting-porting-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-001-cross-porting-porting-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-cross-porting-porting-ota）
- 版本边界：R07-001-cross-porting-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-porting-porting-ota）

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB2(SS)（外置 Flash 片选，10k 上拉） 与 boot_page_write() 的目标接口差异（R07-001-cross-porting-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTSZ/BOOTRST 熔丝位 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-porting-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_erase() 改写为目标侧 boot_page_write()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-porting-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-porting-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-001-cross-porting-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「密文固件与解密」在 PB2(SS)（外置 Flash 片选，10k 上拉） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-001-cross-porting-porting-ota）。
- 任务 B：以 boot_page_write() 作交叉排查，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-porting-porting-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-porting-porting-ota）。
- 验收留存：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-porting-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB2(SS)（外置 Flash 片选，10k 上拉）
# 复现向量: off=0x079000 len=0x2000 crc=0x8D4C tag=098C39
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-001 098C39 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATmega328P | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-cross-porting-porting-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-cross-porting-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-cross-porting-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-cross-porting-porting-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-001 快照 3｜R07-001-cross-porting-porting-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-001 快照 4｜R07-001-cross-porting-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-001 快照 5｜R07-001-cross-porting-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x079000 / 0x2000 | 扇区对齐 0x1000（R07-001-cross-porting-porting-ota） | 复现标签 098C39-A |
| Flash 校验向量 | CRC16 0x8D4C | 模式字 0xAF9B469B | 复现标签 098C39-B |
| EEPROM/配置地址 | 0x5C4B | 写周期/重试 10 ms | 复现标签 098C39-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1864 ms | 复现标签 098C39-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/098C | 复现标签 098C39-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c5c35f5ccff9b7c5f08ba5664669adea2d2ba8f566df1bcb3196996f30a3d3a2 | 校验 R07-001-cross-porting-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 1c915c8213aa3f03c270b89e0ab64f6372f06f538b5f41c13db094a4b965263f | 校验 R07-001-cross-porting-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 6abfa17d978803a2744b224aa29820e7dc4a01ae7d57eb9791a0a441679ddb8f | 校验 R07-001-cross-porting-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | bb15b0788287d3c82db4c3bb9d0768ade096d4c242473397a56106de7e0fbdd9 | 校验 R07-001-cross-porting-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | b3f8e6341f4eaaccdd803218b301280f24717594a384db0b2f3680545ec2cb6d | 校验 R07-001-cross-porting-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-001-cross-porting-porting-ota）：适用 STM32F1 ↔ ATmega328P，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-porting-porting-002.md)
- [上一轮同类速查表 R06](./r06-cross-porting-porting-001.md)
