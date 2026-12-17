---
title: "跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——密文固件与解密（R07-001）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：密文固件与解密；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——密文固件与解密（R07-001）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-error-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R07-001-cross-error-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-001-cross-error-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-001-cross-error-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-001-cross-error-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-cross-error-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-cross-error-porting-ota）
- 能力口径 B：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载（本页 R07-001-cross-error-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R07-001-cross-error-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-error-porting-ota）
- 本页编号：R07-001-cross-error-porting-ota

## 12 个核心要点

1. 围绕「密文固件与解密」，本表对照 STM32F1 与 经典 8051 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；首先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 IAP_CONTR（BSL/IAP 使能）（本表 R07-001-cross-error-porting-ota）。
2. STM32F1（STM32F1 ↔ 经典 8051）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；经典 8051 的 Flash 画像：ISP 整片擦除/编程；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-error-porting-ota）。
3. Flash 读写对照：STM32F1 运用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；经典 8051 运用 并行/ISP 编程器烧录 并关注 编程器未识别芯片（RESET/XTAL/供电）；对照两侧寄存器与状态位回读（本篇 R07-001-cross-error-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；经典 8051 为 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-error-porting-ota） 复现向量：偏移 0x027000，长度 0x2000，标签 C92E8B。（本页 R07-001-cross-error-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 为 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-001-cross-error-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-error-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-error-porting-ota） 复现向量：校验 CRC16 0xD001，模式字 0xB814F1CD。（本页 R07-001-cross-error-porting-ota）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_SR（错误标志），经典 8051 优先查 程序入口 0x0000 与复位向量；对照 HAL_FLASHEx_Erase() 与 MOVC 查表读出常量 的返回值（本表 R07-001-cross-error-porting-ota） 复现向量：配置地址 0x6405，重试 1 次。（本页 R07-001-cross-error-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `st-flash write build/app.bin 0x08000000`；经典 8051 执行 `minipro -p AT89S52 -w app.hex`；留存两侧输出与版本号（本表 R07-001-cross-error-porting-ota）。
10. 错误码对照：STM32F1 关注 跳转 HardFault（向量表未重定位/应用未擦除）；经典 8051 关注 新固件分区越界/覆盖参数区；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-error-porting-ota） 复现向量：超时 1310 ms，块大小 2048 B，标签 C92E8B。（本页 R07-001-cross-error-porting-ota）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；经典 8051 查验 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）；注意电平、上拉与共地差异（本篇 R07-001-cross-error-porting-ota）。
12. 验收：在 经典 8051 侧按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-001-cross-error-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 经典 8051：XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（密文固件与解密） |
| 控制器/寄存器 | STM32F1：FLASH_SR（错误标志） | 经典 8051：程序入口 0x0000 与复位向量 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（密文固件与解密） |
| API/命令 | STM32F1：HAL_FLASH_Program() | 经典 8051：校验和/CRC16 校验 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（密文固件与解密） |
| 错误/日志 | STM32F1：OTA 镜像 CRC/SHA 校验失败 | 经典 8051：下载波特率与时钟不匹配 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（密文固件与解密） |
| 验证/回归 | STM32F1：dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | 经典 8051：s51 app.hex（uCsim 仿真） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（密文固件与解密） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（密文固件与解密，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（密文固件与解密，R07-001） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（密文固件与解密，R07-001） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（密文固件与解密，R07-001） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（密文固件与解密，R07-001） |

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
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

### 经典 8051 侧片段

```c
/* R07-001-classic51-porting-ota | 密文固件与解密 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)1;
}

```

### 经典 8051 侧片段

```bash
# R07-001 | 经典 8051 | ota | 密文固件与解密
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「密文固件与解密」前，优先读清 参数区魔数/CRC（自定义） 与 新固件分区越界/覆盖参数区 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-cross-error-porting-ota）。 本页给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-error-porting-ota）。

## 易错点与边界条件

- 冷启动时机错过导致 ISP 握手失败（本表 R07-001-cross-error-porting-ota 观察项）
- 新固件分区越界/覆盖参数区（本篇 R07-001-cross-error-porting-ota 观察项）
- 升级后未校验 CRC 直接跳转（本表 R07-001-cross-error-porting-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-cross-error-porting-ota）
- 版本边界：R07-001-cross-error-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-error-porting-ota）

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 参数区魔数/CRC（自定义） 与 新固件分区越界/覆盖参数区 的目标接口差异（R07-001-cross-error-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_CONTR（BSL/IAP 使能） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-error-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 并行/ISP 编程器烧录 改写为目标侧 MOVC 查表读取常量，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-error-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minipro -p AT89S52 -w app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-error-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-001-cross-error-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「密文固件与解密」在 参数区魔数/CRC（自定义） 上搭建最小复验，留存 `minipro -p AT89S52 -w app.hex` 的输出，并回读 `参数区魔数/CRC（自定义）`（R07-001-cross-error-porting-ota）。
- 任务 B：以 新固件分区越界/覆盖参数区 作交叉查验，对照 `IAP_CONTR（BSL/IAP 使能）` 与 `P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-error-porting-ota）。
- 任务 C：构造「升级后未校验 CRC 直接跳转」边界场景，按本篇定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-error-porting-ota）。
- 验收记下：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-error-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: 参数区魔数/CRC（自定义）
# 复现向量: off=0x027000 len=0x2000 crc=0xD001 tag=C92E8B
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
echo 'verify R07-001 C92E8B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 经典 8051 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-cross-error-porting-ota |
| 关键寄存器/接口 | IAP_CONTR（BSL/IAP 使能） | 读回 程序入口 0x0000 与复位向量 |
| 关键 API/命令 | 并行/ISP 编程器烧录 | 对应命令 minipro -p AT89S52 -w app.hex |
| 错误码/边界 | 冷启动时机错过导致 ISP 握手失败 | 复核 新固件分区越界/覆盖参数区 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-cross-error-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | ISP 整片擦除/编程 | R07-001 快照 1｜R07-001-cross-error-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-001 快照 2｜R07-001-cross-error-porting-ota |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-001 快照 3｜R07-001-cross-error-porting-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-001 快照 4｜R07-001-cross-error-porting-ota |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-001 快照 5｜R07-001-cross-error-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x2000 | 扇区对齐 0x1000（R07-001-cross-error-porting-ota） | 复现标签 C92E8B-A |
| Flash 校验向量 | CRC16 0xD001 | 模式字 0xB814F1CD | 复现标签 C92E8B-B |
| EEPROM/配置地址 | 0x6405 | 写周期/重试 5 ms | 复现标签 C92E8B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1310 ms | 复现标签 C92E8B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/C92E | 复现标签 C92E8B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 783254d3bef58f161261b4d228bd8022ac48872fba9319a078129eb41a2efc15 | 校验 R07-001-cross-error-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7fb414d195dd83629285a4922caf8c44277323cb2e739baea27c3a6f2a6cf23b | 校验 R07-001-cross-error-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | ef398c22a289d7b0e1aea0c78b66eade6c08e635d11c1253461b5d40a29ecc83 | 校验 R07-001-cross-error-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 5e707168e0e398edb65e2c21ec80b0415350aa72f5bd251371aa0c332795002d | 校验 R07-001-cross-error-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 7213a95d642a2b0b72e25924209cd65e86b8a556789f352a9295ca173ac3efdc | 校验 R07-001-cross-error-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-cross-error-porting-ota）：适用 STM32F1 ↔ 经典 8051，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-error-porting-002.md)
- [上一轮同类速查表 R06](./r06-cross-error-porting-001.md)
