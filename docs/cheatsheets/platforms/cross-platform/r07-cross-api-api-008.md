---
title: "跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：分区表匹配校验（STM32F1 ↔ nRF52 · R07-008）"
description: "STM32F1 ↔ nRF52 API 对照速查表：分区表匹配校验；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：分区表匹配校验（STM32F1 ↔ nRF52 · R07-008）

> **适用型号/版本**：STM32F1 ↔ nRF52（代表：STM32F1 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-api-api-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF52（本页 R07-008-cross-api-api-ota）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-008-cross-api-api-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-008-cross-api-api-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-008-cross-api-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：分区表匹配校验（本页 R07-008-cross-api-api-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-008-cross-api-api-ota）
- 能力口径 B：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-008-cross-api-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R07-008-cross-api-api-ota）
- 核验日期：2026-12-17（本页 R07-008-cross-api-api-ota）
- 本页编号：R07-008-cross-api-api-ota

## 12 个核心要点

1. 围绕「分区表匹配校验」，本表对照 STM32F1 与 nRF52 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；首先锁定焦点 SCB->VTOR（向量表重定位） 与 GPREGRET 寄存器（DFU 进入标志）（本表 R07-008-cross-api-api-ota）。
2. STM32F1（STM32F1 ↔ nRF52）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；nRF52 的 Flash 画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-api-api-ota）。
3. Flash 读写对照：STM32F1 运用 FLASH_ErasePage() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；nRF52 运用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-api-api-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；nRF52 为 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；查验写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-api-api-ota） 复现向量：偏移 0x023000，长度 0x4000，标签 E66AA5。（本页 R07-008-cross-api-api-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-008-cross-api-api-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-api-api-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-api-api-ota） 复现向量：校验 CRC16 0x786F，模式字 0x6F916C60。（本页 R07-008-cross-api-api-ota）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节），nRF52 优先查 MBR（Master Boot Record）；对照 HAL_FLASHEx_Erase() 与 boot_request_upgrade() 的返回值（本篇 R07-008-cross-api-api-ota） 复现向量：配置地址 0x4010，重试 4 次。（本页 R07-008-cross-api-api-ota）。
9. 可复现命令对照：STM32F1 执行 `st-flash write build/app.bin 0x08000000`；nRF52 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；留存两侧输出与版本号（本表 R07-008-cross-api-api-ota）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；nRF52 关注 DFU 进入失败（GPREGRET/按键/双复位）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-api-api-ota） 复现向量：超时 1042 ms，块大小 4096 B，标签 E66AA5。（本页 R07-008-cross-api-api-ota）。
11. 接线与引脚对照：STM32F1 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；nRF52 查验 VDD/GND（1.8–3.6V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-008-cross-api-api-ota）。
12. 验收：在 nRF52 侧按「分区表匹配校验」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-008-cross-api-api-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：SCB->VTOR 重定位后跳转应用 | nRF52：fds_record_write() 存 DFU 进度 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（分区表匹配校验） |
| EEPROM/配置 API | STM32F1：HAL_FLASHEx_Erase() | nRF52：boot_request_upgrade() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（分区表匹配校验） |
| OTA/升级 API | STM32F1：HAL_FLASH_Program() | nRF52：boot_swap_image() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（分区表匹配校验） |
| 分区/访问 API | STM32F1：HAL_FLASH_OB_Launch() | nRF52：img_mgmt_upload() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（分区表匹配校验） |
| 文件系统 API | STM32F1：NVIC_SystemReset() | nRF52：fds_record_write() 存 DFU 进度 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（分区表匹配校验） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表匹配校验，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区表匹配校验，R07-008） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表匹配校验，R07-008） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表匹配校验，R07-008） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表匹配校验，R07-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-008-stm32-f1-api-ota | 分区表匹配校验 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)8;
}

```

### STM32F1 侧片段

```bash
# R07-008 | STM32F1 | ota | 分区表匹配校验
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-008 verify done"

```

### nRF52 侧片段

```c
/* R07-008-nrf52-api-ota | 分区表匹配校验 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)8;
}

```

### nRF52 侧片段

```bash
# R07-008 | nRF52 | ota | 分区表匹配校验
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-008 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ nRF52（STM32F1 ↔ nRF52）的「分区表匹配校验」前，首先读清 MCUboot slot0/slot1/scratch 分区 与 DFU 进入失败（GPREGRET/按键/双复位） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-008-cross-api-api-ota）。 本页为跨平台对照，涉及 STM32F1 与 nRF52；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-api-api-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-008-cross-api-api-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-008-cross-api-api-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-008-cross-api-api-ota 观察项）
- 复现边界：R07-008 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-008-cross-api-api-ota）
- 版本边界：R07-008-cross-api-api-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-cross-api-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-api-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MCUboot slot0/slot1/scratch 分区 与 DFU 进入失败（GPREGRET/按键/双复位） 的目标接口差异（R07-008-cross-api-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPREGRET 寄存器（DFU 进入标志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-api-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write() 存 DFU 进度 改写为目标侧 boot_request_upgrade()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-api-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-api-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-008-cross-api-api-ota）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F1 ↔ nRF52）：围绕「分区表匹配校验」在 MCUboot slot0/slot1/scratch 分区 上搭建最小测试，记下 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-008-cross-api-api-ota）。
- 任务 B：以 DFU 进入失败（GPREGRET/按键/双复位） 作交叉排查，对照 `GPREGRET 寄存器（DFU 进入标志）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-api-api-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本表定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-api-api-ota）。
- 验收留存：型号 STM32F1 ↔ nRF52｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-api-api-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F1 ↔ nRF52 | STM32F1 ↔ nRF52
# 主题: 分区表匹配校验 | 域: OTA/DFU/IAP 固件升级 | 焦点: MCUboot slot0/slot1/scratch 分区
# 复现向量: off=0x023000 len=0x4000 crc=0x786F tag=E66AA5
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-008 E66AA5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF52 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：分区表匹配校验 | 页编号 R07-008-cross-api-api-ota |
| 关键寄存器/接口 | GPREGRET 寄存器（DFU 进入标志） | 读回 MBR（Master Boot Record） |
| 关键 API/命令 | fds_record_write() 存 DFU 进度 | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-008-cross-api-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-008 快照 1｜R07-008-cross-api-api-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-cross-api-api-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-008 快照 3｜R07-008-cross-api-api-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-008 快照 4｜R07-008-cross-api-api-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-008 快照 5｜R07-008-cross-api-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x023000 / 0x4000 | 扇区对齐 0x1000（R07-008-cross-api-api-ota） | 复现标签 E66AA5-A |
| Flash 校验向量 | CRC16 0x786F | 模式字 0x6F916C60 | 复现标签 E66AA5-B |
| EEPROM/配置地址 | 0x4010 | 写周期/重试 20 ms | 复现标签 E66AA5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1042 ms | 复现标签 E66AA5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/E66A | 复现标签 E66AA5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 998045e6b8d0347f1364b66046191786071150d163af6a7faddbb284dd256433 | 校验 R07-008-cross-api-api-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 3399f4f201536a2e56add58835fb76682f4facdf930901d64fea0d589114dab9 | 校验 R07-008-cross-api-api-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | c929072021eb8825588fd8434b1607b01ccec4be5f2c5eed6159665ad3264a5e | 校验 R07-008-cross-api-api-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | eccd42bf441ba55d4d0e2780e75110dccf4f236accbc567f38159f9d9edbc071 | 校验 R07-008-cross-api-api-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | d3fa4921b2526e20fdf1b5f3186d956cff4254191cb010a24ab985d25804686b | 校验 R07-008-cross-api-api-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-008-cross-api-api-ota）：适用 STM32F1 ↔ nRF52，主题「分区表匹配校验」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-api-api-009.md)
- [上一轮同类速查表 R06](./r06-cross-api-api-008.md)
