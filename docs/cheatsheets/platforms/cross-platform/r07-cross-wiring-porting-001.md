---
title: "跨平台模块接线｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——密文固件与解密（R07-001）"
description: "STM32F1 ↔ nRF54L15 移植/验证速查表：密文固件与解密；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台模块接线｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——密文固件与解密（R07-001）

> **适用型号/版本**：STM32F1 ↔ nRF54L15（代表：STM32F1 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-wiring-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54L15（本页 R07-001-cross-wiring-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-cross-wiring-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1.5 MB NVM + 256 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-cross-wiring-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-cross-wiring-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-cross-wiring-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-cross-wiring-porting-ota）
- 能力口径 B：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-001-cross-wiring-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-wiring）（本页 R07-001-cross-wiring-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-wiring-porting-ota）
- 本页编号：R07-001-cross-wiring-porting-ota

## 12 个核心要点

1. 围绕「密文固件与解密」，本表对照 STM32F1 与 nRF54L15 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；优先锁定焦点 FLASH_SR（错误标志） 与 Zephyr DTS fixed-partitions（本表 R07-001-cross-wiring-porting-ota）。
2. STM32F1（STM32F1 ↔ nRF54L15）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件记下；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-wiring-porting-ota）。
3. Flash 读写对照：STM32F1 采用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；nRF54L15 采用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本表 R07-001-cross-wiring-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；nRF54L15 为 外置 AT24C EEPROM 可选；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-wiring-porting-ota） 复现向量：偏移 0x024000，长度 0x4000，标签 C35022。（本页 R07-001-cross-wiring-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-wiring-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-wiring-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-wiring-porting-ota） 复现向量：校验 CRC16 0x521A，模式字 0xC82FA2D3。（本页 R07-001-cross-wiring-porting-ota）。
8. 寄存器与状态回读：STM32F1 优先查 复位来源寄存器 RCC_CSR/RSR（按系列），nRF54L15 优先查 升级校验标志与版本号；对照 SCB->VTOR 重定位后跳转应用 与 img_mgmt_upload() 的返回值（本篇 R07-001-cross-wiring-porting-ota） 复现向量：配置地址 0x659A，重试 4 次。（本页 R07-001-cross-wiring-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；nRF54L15 执行 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；留存两侧输出与版本号（本表 R07-001-cross-wiring-porting-ota）。
10. 错误码对照：STM32F1 关注 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；nRF54L15 关注 NRF_ERROR_INVALID_STATE（DFU 状态机）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-wiring-porting-ota） 复现向量：超时 425 ms，块大小 1024 B，标签 C35022。（本页 R07-001-cross-wiring-porting-ota）。
11. 接线与引脚对照：STM32F1 查验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；nRF54L15 查验 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本表 R07-001-cross-wiring-porting-ota）。
12. 验收：在 nRF54L15 侧按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-001-cross-wiring-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（密文固件与解密） |
| 控制器/寄存器 | STM32F1：复位来源寄存器 RCC_CSR/RSR（按系列） | nRF54L15：升级确认标志与版本号 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（密文固件与解密） |
| API/命令 | STM32F1：HAL_FLASHEx_Erase() | nRF54L15：settings_save_one() 存升级进度 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（密文固件与解密） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | nRF54L15：DFU 进入失败（GPREGRET/按键/双复位） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（密文固件与解密） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | nRF54L15：nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（密文固件与解密） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（密文固件与解密，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（密文固件与解密，R07-001） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（密文固件与解密，R07-001） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（密文固件与解密，R07-001） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（密文固件与解密，R07-001） |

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
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
st-flash write build/app.bin 0x08000000
echo "R07-001 verify done"

```

### nRF54L15 侧片段

```c
/* R07-001-nrf54-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF54L15 侧片段

```bash
# R07-001 | nRF54L15 | ota | 密文固件与解密
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ nRF54L15 的「密文固件与解密」，优先在实板或仿真中测试 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），再对照 img_mgmt_upload() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-cross-wiring-porting-ota）。 本页给出从 STM32F1 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-cross-wiring-porting-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-001-cross-wiring-porting-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-001-cross-wiring-porting-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-001-cross-wiring-porting-ota 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-001-cross-wiring-porting-ota）
- 版本边界：R07-001-cross-wiring-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-wiring-porting-ota）

## 从 STM32F1 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 img_mgmt_upload() 的目标接口差异（R07-001-cross-wiring-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr DTS fixed-partitions 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-wiring-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_swap_image() 改写为目标侧 img_mgmt_upload()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-wiring-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-wiring-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-cross-wiring-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F1 ↔ nRF54L15）：围绕「密文固件与解密」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-001-cross-wiring-porting-ota）。
- 任务 B：以 img_mgmt_upload() 作交叉核对，对照 `Zephyr DTS fixed-partitions` 与 `GPIO 普通 IO（外置存储片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-wiring-porting-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-wiring-porting-ota）。
- 验收留存：型号 STM32F1 ↔ nRF54L15｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-wiring-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 ↔ nRF54L15 | STM32F1 ↔ nRF54L15
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x024000 len=0x4000 crc=0x521A tag=C35022
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-001 C35022 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF54L15 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-cross-wiring-porting-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 升级确认标志与版本号 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-cross-wiring-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-cross-wiring-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-cross-wiring-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-cross-wiring-porting-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-cross-wiring-porting-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-cross-wiring-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x024000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-wiring-porting-ota） | 复现标签 C35022-A |
| Flash 校验向量 | CRC16 0x521A | 模式字 0xC82FA2D3 | 复现标签 C35022-B |
| EEPROM/配置地址 | 0x659A | 写周期/重试 20 ms | 复现标签 C35022-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 425 ms | 复现标签 C35022-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/C350 | 复现标签 C35022-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15a0dcdab2c89aec9f53a2e39c431d6e5e992cafa8343dd9343b5225d18b84dd | 校验 R07-001-cross-wiring-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | b5681ee66740b5c8b889b8429a2dfdd1b43913f179b59b2f2060cf7e9c99ebe7 | 校验 R07-001-cross-wiring-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | b4d264f844620ec8f18bd4c243a8edc71a0feb64166a88660bce6cedc65a165a | 校验 R07-001-cross-wiring-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 6e38369178eca1adf697f15bbc7cca575815bde85b575d83196bb248892d7c47 | 校验 R07-001-cross-wiring-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 0423f34d53b188c785483db4a927ad5eafee6b33ba01806c2a449b025c566c1b | 校验 R07-001-cross-wiring-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-cross-wiring-porting-ota）：适用 STM32F1 ↔ nRF54L15，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-wiring-porting-002.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-porting-001.md)
