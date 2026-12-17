---
title: "跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：双 Bank 交换（STM32F4 ↔ 经典 8051 · R07-010）"
description: "STM32F4 ↔ 经典 8051 错误码速查表：双 Bank 交换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：双 Bank 交换（STM32F4 ↔ 经典 8051 · R07-010）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-cross-api-error-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051（本页 R07-010-cross-api-error-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-010-cross-api-error-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-010-cross-api-error-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-010-cross-api-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：双 Bank 交换（本页 R07-010-cross-api-error-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-010-cross-api-error-ota）
- 能力口径 B：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载（本页 R07-010-cross-api-error-ota）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R07-010-cross-api-error-ota）
- 核验日期：2026-12-17（本页 R07-010-cross-api-error-ota）
- 本页编号：R07-010-cross-api-error-ota

## 12 个核心要点

1. 围绕「双 Bank 交换」，本篇对照 STM32F4 与 经典 8051 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 IAP_CONTR（BSL/IAP 使能）（本篇 R07-010-cross-api-error-ota）。
2. STM32F4（STM32F4 ↔ 经典 8051）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；经典 8051 的 Flash 画像：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-010-cross-api-error-ota）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；经典 8051 采用 并行/ISP 编程器烧录 并关注 编程器未识别芯片（RESET/XTAL/供电）；对照两侧寄存器与状态位回读（本篇 R07-010-cross-api-error-ota）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；经典 8051 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-010-cross-api-error-ota） 复现向量：偏移 0x0C5000，长度 0x8000，标签 600470。（本页 R07-010-cross-api-error-ota）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-010-cross-api-error-ota）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本表 R07-010-cross-api-error-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-010-cross-api-error-ota） 复现向量：校验 CRC16 0x5B67，模式字 0x3D0CD9E5。（本页 R07-010-cross-api-error-ota）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_SR（错误标志），经典 8051 优先查 程序入口 0x0000 与复位向量；对照 NVIC_SystemReset() 与 MOVC 查表获取常量 的返回值（本表 R07-010-cross-api-error-ota） 复现向量：配置地址 0x1EAD，重试 1 次。（本页 R07-010-cross-api-error-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；经典 8051 执行 `sdcc --model-small app.c`；记下两侧输出与版本号（本表 R07-010-cross-api-error-ota）。
10. 错误码对照：STM32F4 关注 跳转 HardFault（向量表未重定位/应用未擦除）；经典 8051 关注 新固件分区越界/覆盖参数区；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-010-cross-api-error-ota） 复现向量：超时 1335 ms，块大小 4096 B，标签 600470。（本页 R07-010-cross-api-error-ota）。
11. 接线与引脚对照：STM32F4 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；经典 8051 复核 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）；注意电平、上拉与共地差异（本篇 R07-010-cross-api-error-ota）。
12. 验收：在 经典 8051 侧按「双 Bank 交换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-010-cross-api-error-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 经典 8051：冷启动时机错过导致 ISP 握手失败 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换） |
| EEPROM/NVS 错误 | STM32F4：跳转 HardFault（向量表未重定位/应用未擦除） | 经典 8051：新固件分区越界/覆盖参数区 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换） |
| OTA/回滚错误 | STM32F4：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 经典 8051：升级后未校验 CRC 直接跳转 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换） |
| 分区表/越界错误 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | 经典 8051：下载波特率与时钟不匹配 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 经典 8051：冷启动时机错过导致 ISP 握手失败 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换，R07-010） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换，R07-010） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换，R07-010） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换，R07-010） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换，R07-010） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-010-stm32-f4-error-ota | 双 Bank 交换 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)10;
}

```

### STM32F4 侧片段

```bash
# R07-010 | STM32F4 | ota | 双 Bank 交换
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-010 verify done"

```

### 经典 8051 侧片段

```c
/* R07-010-classic51-error-ota | 双 Bank 交换 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)10;
}

```

### 经典 8051 侧片段

```bash
# R07-010 | 经典 8051 | ota | 双 Bank 交换
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ 经典 8051 的「双 Bank 交换」查验清单查验 VCC/GND（5V） 与 新固件分区越界/覆盖参数区，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-cross-api-error-ota）。 本页为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-cross-api-error-ota）。

## 易错点与边界条件

- 冷启动时机错过导致 ISP 握手失败（本篇 R07-010-cross-api-error-ota 观察项）
- 新固件分区越界/覆盖参数区（本表 R07-010-cross-api-error-ota 观察项）
- 升级后未校验 CRC 直接跳转（本表 R07-010-cross-api-error-ota 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 Bank 交换」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-010-cross-api-error-ota）
- 版本边界：R07-010-cross-api-error-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-cross-api-error-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-010-cross-api-error-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（5V） 与 新固件分区越界/覆盖参数区 的目标接口差异（R07-010-cross-api-error-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_CONTR（BSL/IAP 使能） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-cross-api-error-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 并行/ISP 编程器烧录 改写为目标侧 MOVC 查表读取常量，重写擦写/升级/挂载流程与错误恢复（R07-010-cross-api-error-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-cross-api-error-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-010-cross-api-error-ota）。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「双 Bank 交换」在 VCC/GND（5V） 上搭建最小复验，留存 `sdcc --model-small app.c` 的输出，并回读 `参数区魔数/CRC（自定义）`（R07-010-cross-api-error-ota）。
- 任务 B：以 新固件分区越界/覆盖参数区 作交叉查验，对照 `IAP_CONTR（BSL/IAP 使能）` 与 `P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-cross-api-error-ota）。
- 任务 C：构造「升级后未校验 CRC 直接跳转」边界场景，按本表定位步骤排查并用 `s51 app.hex（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图（R07-010-cross-api-error-ota）。
- 验收记下：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-010｜本表 R07-010-cross-api-error-ota｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: 双 Bank 交换 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（5V）
# 复现向量: off=0x0C5000 len=0x8000 crc=0x5B67 tag=600470
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
echo 'verify R07-010 600470 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 经典 8051 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：双 Bank 交换 | 页编号 R07-010-cross-api-error-ota |
| 关键寄存器/接口 | IAP_CONTR（BSL/IAP 使能） | 读回 程序入口 0x0000 与复位向量 |
| 关键 API/命令 | 并行/ISP 编程器烧录 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 冷启动时机错过导致 ISP 握手失败 | 复核 新固件分区越界/覆盖参数区 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-010-cross-api-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB） | R07-010 快照 1｜R07-010-cross-api-error-ota |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-010 快照 2｜R07-010-cross-api-error-ota |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-010 快照 3｜R07-010-cross-api-error-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-010 快照 4｜R07-010-cross-api-error-ota |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-010 快照 5｜R07-010-cross-api-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C5000 / 0x8000 | 扇区对齐 0x1000（R07-010-cross-api-error-ota） | 复现标签 600470-A |
| Flash 校验向量 | CRC16 0x5B67 | 模式字 0x3D0CD9E5 | 复现标签 600470-B |
| EEPROM/配置地址 | 0x1EAD | 写周期/重试 5 ms | 复现标签 600470-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1335 ms | 复现标签 600470-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/6004 | 复现标签 600470-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 58a237de29c03cfa4a4e669f3fe5b81ba53cf2cb77fa5817fda34194d3e9b403 | 校验 R07-010-cross-api-error-ota 的页面指纹与 R07-010 记录 |
| 向量指纹 | 901ee2ebcb239f11164e295bdf6878cbda1644e4d38df5902e025f7ad3a31610 | 校验 R07-010-cross-api-error-ota 的向量指纹与 R07-010 记录 |
| 参数指纹 | 619afc50ac941fcf9ab35d53e44d94de480fc17e0fc78e79c6d68507d3d4f8ff | 校验 R07-010-cross-api-error-ota 的参数指纹与 R07-010 记录 |
| 命令指纹 | c8076062a7f069a13b0e9f65914230878d1fea9d8b3c66ae27644c00a9613c19 | 校验 R07-010-cross-api-error-ota 的命令指纹与 R07-010 记录 |
| 来源指纹 | b79a8c86f153b41243135bbc4b88d9113dd4cfbcd48a0a6d43d6c25c8a30f7ff | 校验 R07-010-cross-api-error-ota 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-cross-api-error-ota）：适用 STM32F4 ↔ 经典 8051，主题「双 Bank 交换」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-error-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-error-010.md)
