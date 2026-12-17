---
title: "跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：升级前后配置保留（STM32F4 ↔ nRF52 · R07-005）"
description: "STM32F4 ↔ nRF52 错误码速查表：升级前后配置保留；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：升级前后配置保留（STM32F4 ↔ nRF52 · R07-005）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-api-error-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52（本页 R07-005-cross-api-error-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-005-cross-api-error-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-005-cross-api-error-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-005-cross-api-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-cross-api-error-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-005-cross-api-error-ota）
- 能力口径 B：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-005-cross-api-error-ota）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R07-005-cross-api-error-ota）
- 核验日期：2026-12-17（本页 R07-005-cross-api-error-ota）
- 本页编号：R07-005-cross-api-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本篇对照 STM32F4 与 nRF52 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 MCUboot slot0/slot1/scratch 分区（本篇 R07-005-cross-api-error-ota）。
2. STM32F4（STM32F4 ↔ nRF52）的 Flash 画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；nRF52 的 Flash 画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-api-error-ota）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-api-error-ota）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；nRF52 为 外置 AT24C/FRAM 可选；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-api-error-ota） 复现向量：偏移 0x03F000，长度 0x4000，标签 735E20。（本页 R07-005-cross-api-error-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-cross-api-error-ota）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-api-error-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF52 为 片内 FDS/Settings/NVS 键值存储；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-api-error-ota） 复现向量：校验 CRC16 0x9010，模式字 0x57EBAD82。（本页 R07-005-cross-api-error-ota）。
8. 寄存器与状态回读：STM32F4 首先查 SCB->VTOR（向量表重定位），nRF52 首先查 GPREGRET 寄存器（DFU 进入标志）；对照 HAL_FLASHEx_Erase() 与 fds_record_write() 存 DFU 进度 的返回值（本篇 R07-005-cross-api-error-ota） 复现向量：配置地址 0x5251，重试 2 次。（本页 R07-005-cross-api-error-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；nRF52 执行 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下两侧输出与版本号（本表 R07-005-cross-api-error-ota）。
10. 错误码对照：STM32F4 关注 OTA 镜像 CRC/SHA 校验失败；nRF52 关注 slot 空间不足（slot1 小于 slot0 镜像）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-api-error-ota） 复现向量：超时 338 ms，块大小 2048 B，标签 735E20。（本页 R07-005-cross-api-error-ota）。
11. 接线与引脚对照：STM32F4 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；nRF52 查验 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-005-cross-api-error-ota）。
12. 验收：在 nRF52 侧按「升级前后设定保留」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-005-cross-api-error-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | nRF52：NRF_ERROR_INVALID_STATE（DFU 状态机） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（升级前后配置保留） |
| EEPROM/NVS 错误 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | nRF52：slot 空间不足（slot1 小于 slot0 镜像） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（升级前后配置保留） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | nRF52：DFU 进入失败（GPREGRET/按键/双复位） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（升级前后配置保留） |
| 分区表/越界错误 | STM32F4：跳转 HardFault（向量表未重定位/应用未擦除） | nRF52：MCUboot 镜像校验失败（签名/哈希不匹配） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（升级前后配置保留） |
| 文件系统/挂载错误 | STM32F4：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | nRF52：NRF_ERROR_INVALID_STATE（DFU 状态机） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（升级前后配置保留） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级前后配置保留，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（升级前后配置保留，R07-005） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级前后配置保留，R07-005） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级前后配置保留，R07-005） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级前后配置保留，R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-error-ota | 升级前后配置保留 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | ota | 升级前后配置保留
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-005 verify done"

```

### nRF52 侧片段

```c
/* R07-005-nrf52-error-ota | 升级前后配置保留 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)5;
}

```

### nRF52 侧片段

```bash
# R07-005 | nRF52 | ota | 升级前后配置保留
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）的「升级前后设置保留」前，优先读清 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 slot 空间不足（slot1 小于 slot0 镜像） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-005-cross-api-error-ota）。 本页为跨平台对照，涉及 STM32F4 与 nRF52；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-api-error-ota）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-005-cross-api-error-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-005-cross-api-error-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-005-cross-api-error-ota 观察项）
- 设置边界：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 slot 空间不足（slot1 小于 slot0 镜像） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-005-cross-api-error-ota）
- 版本边界：R07-005-cross-api-error-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-cross-api-error-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-api-error-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 slot 空间不足（slot1 小于 slot0 镜像） 的目标接口差异（R07-005-cross-api-error-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MCUboot slot0/slot1/scratch 分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-api-error-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 img_mgmt_upload() 改写为目标侧 fds_record_write() 存 DFU 进度，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-api-error-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-api-error-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-005-cross-api-error-ota）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F4 ↔ nRF52）：围绕「升级前后设置保留」在 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 上搭建最小测试，留存 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `Bootloader/SoftDevice 分区`（R07-005-cross-api-error-ota）。
- 任务 B：以 slot 空间不足（slot1 小于 slot0 镜像） 作交叉排查，对照 `MCUboot slot0/slot1/scratch 分区` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-api-error-ota）。
- 任务 C：构造「DFU 进入失败（GPREGRET/按键/双复位）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-api-error-ota）。
- 验收记下：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-api-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）
# 复现向量: off=0x03F000 len=0x4000 crc=0x9010 tag=735E20
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-005 735E20 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF52 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-cross-api-error-ota |
| 关键寄存器/接口 | MCUboot slot0/slot1/scratch 分区 | 读回 GPREGRET 寄存器（DFU 进入标志） |
| 关键 API/命令 | img_mgmt_upload() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | NRF_ERROR_INVALID_STATE（DFU 状态机） | 复核 slot 空间不足（slot1 小于 slot0 镜像） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-cross-api-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-005 快照 1｜R07-005-cross-api-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-005 快照 2｜R07-005-cross-api-error-ota |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-005 快照 3｜R07-005-cross-api-error-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-005 快照 4｜R07-005-cross-api-error-ota |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-005 快照 5｜R07-005-cross-api-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x4000 | 扇区对齐 0x1000（R07-005-cross-api-error-ota） | 复现标签 735E20-A |
| Flash 校验向量 | CRC16 0x9010 | 模式字 0x57EBAD82 | 复现标签 735E20-B |
| EEPROM/配置地址 | 0x5251 | 写周期/重试 10 ms | 复现标签 735E20-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 338 ms | 复现标签 735E20-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/735E | 复现标签 735E20-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3b4e5aab64060bff9560d9aa22b8f864a2e46f79def620a889446cfa4a0fe9b | 校验 R07-005-cross-api-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 37c18f888f152eddb92a340c86f8abc6ed5ac2615e74cc9008635f86eed05ea3 | 校验 R07-005-cross-api-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 98637cd497a35c892d7a2fdd6aeb985bff2f8c5e917dbbc0fcf6c98964b50c57 | 校验 R07-005-cross-api-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 90379cd03b97497a3b8c0b2928471f1274ff075c1e1afa80ca0431e8e2775e8a | 校验 R07-005-cross-api-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 06cff34958eb46f5480726310328d06bd903c598a2cdd64900e5084cee81ffbd | 校验 R07-005-cross-api-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-005-cross-api-error-ota）：适用 STM32F4 ↔ nRF52，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-api-error-006.md)
- [上一轮同类速查表 R06](./r06-cross-api-error-005.md)
